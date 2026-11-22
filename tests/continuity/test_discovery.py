"""Discovery integration tests against a real pinned temporary Git repository."""
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest
import http.client
import threading
from urllib.parse import urlencode
from pathweave_runtime.discovery_api import query_index, APIError, make_server

from pathweave_runtime.canon import GitSnapshot
from pathweave_runtime.discovery import build, search, message_spans, connect
from pathweave_runtime.structured_discovery import entities, events
from pathweave_runtime.fact_discovery import relationships, knowledge, compare_knowledge
from pathweave_runtime.temporal_discovery import temporal_nodes, chronology
from pathweave_runtime.bitemporal_discovery import revisions, fact_at, compare_assertions
from pathweave_runtime.knowledge_history import knowledge_history, knowledge_at
from pathweave_runtime.branch_history import branch_history, branch_matches, compare_branches
from pathweave_runtime.annotation_review import scan, make_review, stage, write_stage, digest
from pathweave_runtime.semantic_review import (prepare, dispatch_requests, import_proposals,
    prepare_critics, import_critics, review_suggestions)


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Test")
        self.db = self.root / "index.sqlite"
        self.write("control/branch_registry.yaml",
                   "primary: ASCENDANT\nbranches:\n  ASCENDANT:\n    path: canons/ASCENDANT\n  ROOT:\n    path: canons/ROOT\n")
        for canon in ("ROOT", "ASCENDANT"):
            self.write(f"canons/{canon}/00_CURRENT_STATE.md", f"## Current\n{canon} state\n")
            self.write(f"canons/{canon}/transcripts/packages.yaml", "packages:\n")
        self.package = "TX-ASC-20261025-003"
        self.folder = f"canons/ASCENDANT/transcripts/sessions/2026-10-25/{self.package}"
        self.payload = ("**You**:\n\nShadownet prototype\n\n---\n\n"
                        "**ChatGPT**:\n\nOri: Shadownet works.\n")
        self.shard = self.folder + "/shard.md"
        self.manifest = self.folder + "/manifest.yaml"
        self.write(self.shard, self.payload)
        self.write(self.manifest, self.manifest_text())
        self.write("canons/ASCENDANT/transcripts/packages.yaml",
                   f"packages:\n  - order: 001\n    id: {self.package}\n"
                   f"    manifest: {self.manifest.removeprefix('canons/ASCENDANT/')}\n")
        self.write("chapters/Chapter_01.md", "## Earlier\nShadownet shared mention\n")
        self.write("canons/ROOT/01_Character_Bible.md", "## ROOT\nShadownet root only\n")
        self.write("canons/ASCENDANT/transcript_archive/duplicate.md", self.payload)
        self.commit()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo).decode().strip()

    def write(self, name, data):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data.encode("utf-8"))

    def manifest_text(self):
        h = hashlib.sha256(self.payload.encode()).hexdigest()
        return (f"transcript_id: {self.package}\ncanon: ASCENDANT\n"
                "date: 2026-10-25\nstatus: immutable\nclassification: exact\nparts:\n"
                "  - sequence: 001\n    file: shard.md\n"
                f"    sha256: {h}\n    messages_start: 0001\n    messages_end: 0002\n")

    def commit(self):
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return GitSnapshot.from_ref(self.repo)

    def test_index_locators_and_scope(self):
        report = build(GitSnapshot.from_ref(self.repo), self.db)
        hits = search(self.db, "Shadownet", role="assistant")["results"]
        self.assertEqual(len(hits), 1)
        hit = hits[0]
        self.assertEqual(hit["locator"], self.package+"#0002")
        self.assertEqual(hit["hash_verified"], 1)
        self.assertEqual(hit["classification"], "exact")
        self.assertEqual(hit["line_start"], 7)
        self.assertTrue(self.payload.encode()[hit["byte_start"]:hit["byte_end"]].startswith(b"**ChatGPT**:"))
        self.assertEqual(len(search(self.db, "Shadownet")["results"]), 2)
        self.assertEqual(len(search(self.db, "Shadownet", include_shared=True)["results"]), 3)
        self.assertEqual(len(search(self.db, "Shadownet", canon="ROOT")["results"]), 1)
        self.assertEqual(report["shard_only"], 0)

    def test_incremental_changes_deletions_and_pin(self):
        old = GitSnapshot.from_ref(self.repo)
        first = build(old, self.db)
        self.assertEqual(build(old, self.db)["updated"], 0)
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md", "## Current\nNew searchable phrase\n")
        self.assertFalse(search(self.db, "searchable")["results"])
        (self.repo / "chapters/Chapter_01.md").unlink()
        new = self.commit()
        report = build(new, self.db)
        self.assertEqual(report["updated"], 1)
        self.assertEqual(report["removed"], 1)
        self.assertEqual(search(self.db, "searchable")["commit"], new.sha)
        self.assertEqual(len(search(self.db, "searchable phrase", phrase=True)["results"]), 1)
        self.assertEqual(len(search(self.db, "Shadownet", include_shared=True)["results"]), 2)

    def test_hash_mismatch_preserves_previous_snapshot(self):
        old = GitSnapshot.from_ref(self.repo)
        build(old, self.db)
        self.write(self.shard, self.payload + "changed\n")
        wrong = self.commit()
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            build(wrong, self.db)
        self.assertEqual(search(self.db, "Shadownet")["commit"], old.sha)
        self.assertEqual(len(search(self.db, "Shadownet")["results"]), 2)

    def test_no_invented_message_ordinals(self):
        self.assertEqual(message_spans(b"unstructured evidence\n", 7, 7), [])
        self.assertEqual(message_spans(self.payload.encode(), 1, 3), [])
        self.assertEqual([x[0] for x in message_spans(self.payload.encode(), 4, 5)], [4, 5])

    def test_structured_queries_and_provenance(self):
        self.write("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
                   "[Phill](current/Phill_Character_Sheet.md)\n[Jake](current/Jake_Thayne_Character_Sheet.md)\n")
        self.write("canons/ASCENDANT/character_sheets/covers/00_COVER_IDENTITIES.md",
                   "| Cover | Wearer |\n|---|---|\n| Jake | Phill |\n| Charlie | Jake Thayne |\n")
        path="reference/EXPERIMENT_INDEX.md"
        self.write(path, f"## EXP-ASC-0001 — Translator demonstration\n"
                   f"Start: {self.package} {self.shard} msg 0001\n"
                   f"End: {self.package} {self.shard} msg 0002\n"
                   "Kind: demonstration · Status: completed · Who: Phill, Jake, Ori (recounted to Mira)\n"
                   "Tags: #translation #test\nRelated: FIGHT-ASC-0001\n")
        self.write("reference/FIGHT_INDEX.md","## FIGHT-ROOT-0001 — Root event\nKind: spar · Who: Phill\n")
        snap=self.commit()
        report=build(snap,self.db)
        self.assertEqual(report["events"],2)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(entities(db,name="Charlie",scope="academy")["results"][0]["entity_id"],"JAKE_THAYNE")
            self.assertFalse(entities(db,name="Charlie")["results"])
            ev=events(db,family="experiment",entity_id="PHILL",tag="translation")["results"][0]
            self.assertEqual(ev["event_id"],"EXP-ASC-0001")
            self.assertEqual(ev["indexed_who_labels"][1]["resolution"],"scope_ambiguous")
            self.assertEqual(ev["source_spans"][0]["resolution"],"indexed_message_locator")
            self.assertEqual(ev["related"],["FIGHT-ASC-0001"])
            self.assertEqual(len(events(db,canon="ROOT")["results"]),1)
        (self.repo/path).unlink()
        build(self.commit(),self.db)
        with connect(self.db,readonly=True) as db:
            self.assertFalse(events(db)["results"])

    def test_fact_projection_and_revision_comparison(self):
        self.write("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
                   "[Phill](current/Phill_Character_Sheet.md)\n[Umbra](current/Umbra_Character_Sheet.md)\n")
        self.write("canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md",
                   "## Knowledge\n- Does not know the sample fact.\n")
        self.write("canons/ASCENDANT/03_Relationship_Map.md",
                   "## Phill and Umbra\nExample relationship evidence.\n")
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md",
                   "## Resume instruction\n**Location:** Private study\n**Present:** Phill\n")
        old=self.commit()
        olddb=self.root/"old.sqlite"
        build(old,olddb)
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md",
                   "## Resume instruction\n**Location:** Private study\n**Present:** Phill\n- Phill knows the sample fact.\n")
        new=self.commit()
        report=build(new,self.db)
        self.assertGreater(report["knowledge_assertions"],0)
        with connect(olddb,readonly=True) as before, connect(self.db,readonly=True) as after:
            result=knowledge(after,entity_id="PHILL",query="sample fact")
            assert result["results"]
            item=result["results"][0]
            self.assertEqual(item["state"],"KNOWN")
            self.assertEqual(item["precedence"],50)
            self.assertEqual(len(item["assertions"]),2)
            self.assertEqual(knowledge(after,entity_id="PHILL",query="absent")["default"],"UNRESOLVED")
            self.assertFalse(knowledge(after,entity_id="PHILL",query="absent")["results"])
            pair=relationships(after,entity_id="PHILL",other_id="UMBRA")["results"][0]
            self.assertIn("Example relationship evidence.",pair["excerpts"][0])
            self.assertEqual(pair["source_path"],"canons/ASCENDANT/03_Relationship_Map.md")
            diff=compare_knowledge(before,after,entity_id="PHILL")
            self.assertEqual(diff["before_commit"],old.sha)
            self.assertEqual(diff["after_commit"],new.sha)
            self.assertEqual(diff["changes"][0]["before_state"],"UNKNOWN")
            self.assertEqual(diff["changes"][0]["after_state"],"KNOWN")

    def temporal_fixture(self):
        path="canons/ASCENDANT/04_Timeline.md"
        quote="The prototype preceded the demonstration."
        self.write(path,"# Timeline\nEvents are grouped by chapter, in story order.\n"
                   "## Chapter 1 — Prototype\n"+quote+"\n"
                   "## Chapter 2 — Demonstration\nLater material.\n"
                   "## Chapter 3 — Further work\nMore material.\n")
        def event(i,msg,title):
            locator=f"{self.package} {self.shard} msg {msg:04d}"
            return (f"## EXP-ASC-{i:04d} — {title}\nStart: {locator}\nEnd: {locator}\n"
                    "Kind: demonstration · Status: completed\n")
        self.write("reference/EXPERIMENT_INDEX.md",event(1,1,"Prototype")+
                   event(2,2,"Demonstration")+event(3,2,"Unordered observation"))
        return path,quote

    def test_temporal_bases_and_scope(self):
        self.temporal_fixture()
        report=build(self.commit(),self.db)
        self.assertEqual(report["temporal_nodes"],6)
        self.assertEqual(report["temporal_edges"],2)
        with connect(self.db,readonly=True) as db:
            nodes=temporal_nodes(db,kind="chapter")["results"]
            self.assertEqual([n["node_id"] for n in nodes],["CHAPTER:1","CHAPTER:2","CHAPTER:3"])
            chapter=chronology(db,"CHAPTER:1","CHAPTER:3","chapter")
            self.assertEqual(chapter["relation"],"BEFORE")
            self.assertEqual(len(chapter["proof"]),2)
            a,b,c="EXP-ASC-0001","EXP-ASC-0002","EXP-ASC-0003"
            self.assertEqual(chronology(db,a,b,"transcript")["relation"],"BEFORE")
            self.assertEqual(chronology(db,b,a,"transcript")["relation"],"AFTER")
            self.assertEqual(chronology(db,b,c,"transcript")["relation"],"OVERLAPPING_MESSAGE_RANGES")
            self.assertEqual(chronology(db,a,b,"story")["relation"],"UNKNOWN")
            with self.assertRaisesRegex(ValueError,"unknown temporal node"):
                chronology(db,a,b,"story","ROOT")
        # Hash verification and ordinal parsing do not make a reconstructed
        # source exact, nor do they establish the order of fictional events.
        self.write(self.manifest,self.manifest_text().replace("classification: exact","classification: reconstructed"))
        build(self.commit(),self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(chronology(db,a,b,"transcript")["relation"],"UNKNOWN")

    def test_temporal_annotations_rollback(self):
        path,quote=self.temporal_fixture()
        a,b="EXP-ASC-0001","EXP-ASC-0002"
        edge={"canon":"ASCENDANT","earlier_id":a,"later_id":b,
              "source_path":path,"evidence":quote}
        filename="runtime/discovery/temporal_order.json"
        self.write(filename,json.dumps({"schema":1,"edges":[edge]}))
        valid=self.commit()
        build(valid,self.db)
        with connect(self.db,readonly=True) as db:
            result=chronology(db,a,b,"story")
            self.assertEqual(result["relation"],"BEFORE")
            self.assertEqual(result["proof"][0]["source_path"],path)
        self.write(filename,json.dumps({"schema":1,"edges":[edge,
            dict(edge,earlier_id=b,later_id=a)]}))
        with self.assertRaisesRegex(ValueError,"cycle"):
            build(self.commit(),self.db)
        self.write(filename,json.dumps({"schema":1,"edges":[dict(edge,evidence="Missing quote")]}))
        with self.assertRaisesRegex(ValueError,"absent or ambiguous"):
            build(self.commit(),self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(chronology(db,a,b,"story")["commit"],valid.sha)
            self.assertEqual(chronology(db,a,b,"story")["relation"],"BEFORE")

    def bitemporal_fixture(self):
        path,quote=self.temporal_fixture()
        self.write("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
                   "[Phill](current/Phill_Character_Sheet.md)\n")
        a,b,c="EXP-ASC-0001","EXP-ASC-0002","EXP-ASC-0003"
        self.write("runtime/discovery/temporal_order.json",json.dumps({"schema":1,"edges":[
            {"canon":"ASCENDANT","earlier_id":a,"later_id":b,"source_path":path,"evidence":quote}]}))
        row={"canon":"ASCENDANT","assertion_id":"sample-status-v1","subject":"PHILL",
             "predicate":"sample_status","value":"prototype","valid_from":a,
             "valid_until":b,"end_kind":"event","source_path":path,"evidence":quote}
        return row,a,b,c

    def test_bitemporal_revision_history_and_half_open_interval(self):
        row,a,b,c=self.bitemporal_fixture()
        path="runtime/discovery/temporal_assertions.json"
        second=dict(row,assertion_id="sample-status-v2",value="demonstrated",
                    valid_from=b,valid_until=None,end_kind="open")
        self.write(path,json.dumps({"schema":1,"assertions":[row,second]}))
        old=self.commit()
        report=build(old,self.db)
        self.assertEqual(report["temporal_assertions"],2)
        self.assertEqual(build(old,self.db)["archived_temporal_revisions"],1)
        with connect(self.db,readonly=True) as db:
            def get(event):
                return fact_at(db,"PHILL","sample_status",event)
            self.assertEqual(get(a)["value"],"prototype")
            self.assertEqual(get(b)["value"],"demonstrated")
            self.assertEqual(get(c)["state"],"UNRESOLVED")
            self.assertEqual(get(b)["excluded"][0]["assertion_id"],row["assertion_id"])
        self.write(path,json.dumps({"schema":1,"assertions":[row,dict(second,value="corrected")]}))
        new=self.commit()
        build(new,self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(len(revisions(db)["results"]),2)
            self.assertEqual(fact_at(db,"PHILL","sample_status",b,recorded_at=old.sha)["value"],"demonstrated")
            self.assertEqual(fact_at(db,"PHILL","sample_status",b)["value"],"corrected")
            diff=compare_assertions(db,old.sha,new.sha)["changes"]
            self.assertEqual(len(diff),1)
            self.assertEqual(diff[0]["change"],"REVISED")
        # Rebuilding an older ref does not erase the newer archived revision.
        build(old,self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(fact_at(db,"PHILL","sample_status",b,recorded_at=new.sha)["value"],"corrected")

    def test_bitemporal_conflicts_and_failed_refresh(self):
        row,a,b,c=self.bitemporal_fixture()
        path="runtime/discovery/temporal_assertions.json"
        conflicting=dict(row,assertion_id="conflict",value="different")
        self.write(path,json.dumps({"schema":1,"assertions":[row,conflicting]}))
        good=self.commit()
        build(good,self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(fact_at(db,"PHILL","sample_status",a)["state"],"CONFLICT")
        self.write(path,json.dumps({"schema":1,"assertions":[dict(row,valid_until=c)]}))
        with self.assertRaisesRegex(ValueError,"strict story order"):
            build(self.commit(),self.db)
        self.write(path,json.dumps({"schema":1,"assertions":[dict(row,evidence="not in evidence")]}))
        with self.assertRaisesRegex(ValueError,"quote absent"):
            build(self.commit(),self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(len(revisions(db)["results"]),1)
            self.assertEqual(fact_at(db,"PHILL","sample_status",a)["commit"],good.sha)

    def test_bitemporal_missing_end_not_open(self):
        row,a,b,c=self.bitemporal_fixture()
        self.write("runtime/discovery/temporal_assertions.json",json.dumps({
            "schema":1,"assertions":[dict(row,valid_until=None,end_kind="unknown")]}))
        build(self.commit(),self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(fact_at(db,"PHILL","sample_status",b)["state"],"UNRESOLVED")

    def historical_knowledge_fixture(self):
        path,quote=self.temporal_fixture()
        self.write("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
                   "[Phill](current/Phill_Character_Sheet.md)\n[Umbra](current/Umbra_Character_Sheet.md)\n")
        a,b,c="EVT-PROTOTYPE","EVT-DISCLOSURE","EVT-OTHER"
        self.write("runtime/discovery/temporal_order.json",json.dumps({"schema":1,
            "nodes":[{"canon":"ASCENDANT","node_id":i,"title":i,"source_path":path,"evidence":quote}
                     for i in (a,b,c)],
            "edges":[{"canon":"ASCENDANT","earlier_id":a,"later_id":b,"source_path":path,"evidence":quote}]}))
        row={"canon":"ASCENDANT","transition_id":"belief","holder_id":"UMBRA",
             "fact_key":"prototype-status","proposition":"Prototype status",
             "event_id":a,"mode":"baseline","state":"BELIEVED","belief":"unfinished",
             "source_path":path,"evidence":quote}
        after=dict(row,transition_id="disclosure",event_id=b,mode="disclosure",
                   state="KNOWN",belief=None,communicator_id="PHILL")
        return row,after,a,b,c

    def test_knowledge_history_and_partial_order(self):
        row,after,a,b,c=self.historical_knowledge_fixture()
        path="runtime/discovery/knowledge_transitions.json"
        self.write(path,json.dumps({"schema":1,"transitions":[row,after]}))
        old=self.commit()
        report=build(old,self.db)
        self.assertEqual(report["knowledge_transitions"],2)
        with connect(self.db,readonly=True) as db:
            def get(event):
                return knowledge_at(db,"UMBRA","prototype-status",event)
            self.assertEqual(get(a)["state"],"BELIEVED")
            self.assertEqual(get(a)["belief"],"unfinished")
            self.assertEqual(get(b)["state"],"KNOWN")
            self.assertEqual(len(get(b)["superseded"]),1)
            self.assertEqual(get(c)["state"],"UNRESOLVED")
            self.assertEqual(knowledge_at(db,"PHILL","prototype-status",b)["state"],"UNRESOLVED")
            self.assertEqual(len(knowledge_history(db,"UMBRA")["results"]),2)
        self.write(path,json.dumps({"schema":1,"transitions":[row,dict(after,state="UNRESOLVED")]}))
        new=self.commit()
        build(new,self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(knowledge_at(db,"UMBRA","prototype-status",b)["state"],"UNRESOLVED")
            self.assertEqual(knowledge_at(db,"UMBRA","prototype-status",b,recorded_at=old.sha)["state"],"KNOWN")

    def test_knowledge_conflict_and_bad_evidence_rollback(self):
        row,after,a,b,c=self.historical_knowledge_fixture()
        path="runtime/discovery/knowledge_transitions.json"
        rival=dict(after,transition_id="rival",mode="correction",state="BELIEVED",belief="wrong")
        self.write(path,json.dumps({"schema":1,"transitions":[row,after,rival]}))
        good=self.commit()
        build(good,self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(knowledge_at(db,"UMBRA","prototype-status",b)["state"],"CONFLICT")
        self.write(path,json.dumps({"schema":1,"transitions":[dict(after,mode="inference")]}))
        with self.assertRaisesRegex(ValueError,"state for mode"):
            build(self.commit(),self.db)
        self.write(path,json.dumps({"schema":1,"transitions":[dict(after,evidence="not present")]}))
        with self.assertRaisesRegex(ValueError,"quote absent"):
            build(self.commit(),self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(knowledge_at(db,"UMBRA","prototype-status",b)["commit"],good.sha)

    def test_branch_history_and_independent_comparison(self):
        row,a,b,c=self.bitemporal_fixture()
        root="canons/ROOT/04_Timeline.md"
        asc="canons/ASCENDANT/04_Timeline.md"
        quote=row["evidence"]
        self.write(root,(self.repo/asc).read_text())
        self.write("control/branch_registry.yaml",
                   "primary: ASCENDANT\nbranches:\n  ROOT:\n    path: canons/ROOT\n    legacy_id: MAIN\n  ASCENDANT:\n    path: canons/ASCENDANT\n    legacy_id: ALT\n")
        self.write("control/archive/pre_phase0_2026-10-12/00_CANON_BRANCHES.md",
                   "**Fork point:** MAIN CP-20261002-004 / SYNC-20261002-003, Floor 95\n"
                   "**Fork date:** 2026-10-03.\n")
        self.write("reference/FIGHT_INDEX.md","## FIGHT-ROOT-0001 — Root prototype\nKind: test · Status: completed\n")
        root_event="FIGHT-ROOT-0001"
        self.write("runtime/discovery/temporal_assertions.json",json.dumps({"schema":1,
            "assertions":[dict(row,valid_until=None,end_kind="open")]}))
        path="runtime/discovery/branch_history.json"
        mapping={"left":{"canon":"ASCENDANT","node_id":a,"source_path":asc,"evidence":quote},
                 "right":{"canon":"ROOT","node_id":root_event,"source_path":root,"evidence":quote}}
        self.write(path,json.dumps({"schema":1,"matches":[mapping]}))
        old=self.commit()
        report=build(old,self.db)
        self.assertEqual(report["branch_lineage_records"],1)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(branch_history(db)["lineage"][0]["checkpoint"],"CP-20261002-004")
            self.assertEqual(branch_matches(db,node_id="CHAPTER:1")["results"][0]["basis"],"identical_chapter_candidate")
            result=compare_branches(db,"ASCENDANT",a,"ROOT",root_event,"PHILL","sample_status")
            self.assertEqual(result["alignment"],"reviewed_common_event")
            self.assertEqual(result["left"]["value"],"prototype")
            self.assertEqual(result["right"]["state"],"UNRESOLVED")
        self.write(path,json.dumps({"schema":1,"matches":[]}))
        new=self.commit()
        build(new,self.db)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(compare_branches(db,"ASCENDANT",a,"ROOT",root_event,"PHILL","sample_status")["alignment"],"unverified_alignment")
            self.assertEqual(compare_branches(db,"ASCENDANT",a,"ROOT",root_event,"PHILL","sample_status",old.sha)["alignment"],"reviewed_common_event")
        self.write(path,json.dumps({"schema":1,"matches":[mapping,mapping]}))
        with self.assertRaisesRegex(ValueError,"ambiguous branch event"):
            build(self.commit(),self.db)

    def test_branch_evidence_is_local(self):
        row,a,b,c=self.bitemporal_fixture()
        quote=row["evidence"]
        self.write("reference/FIGHT_INDEX.md","## FIGHT-ROOT-0001 — Root prototype\nKind: test · Status: completed\n")
        side={"canon":"ASCENDANT","node_id":a,"source_path":row["source_path"],"evidence":quote}
        self.write("runtime/discovery/branch_history.json",json.dumps({"schema":1,"matches":[
            {"left":side,"right":dict(side,canon="ROOT",node_id="FIGHT-ROOT-0001")}]}))
        with self.assertRaisesRegex(ValueError,"canon-local"):
            build(self.commit(),self.db)

    def review_fixture(self):
        path="canons/ASCENDANT/04_Timeline.md"
        self.write(path,"# Timeline\n\nPhill reached level 350; evolution complete.\n")
        self.write("canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md",
                   "[Phill](current/Phill_Character_Sheet.md)\n")
        snap=self.commit()
        build(snap,self.db)
        return snap,path

    def test_annotation_review_stage_isolated(self):
        snap,path=self.review_fixture()
        with connect(self.db,readonly=True) as db:
            queue=scan(db,snap.sha,limit=2000)
            c=next(x for x in queue["candidates"] if x["source_path"]==path)
            self.assertEqual(c["evidence"],"Phill reached level 350; evolution complete.")
            self.assertEqual(queue,scan(db,snap.sha,limit=2000))
            review=make_review(queue)
            decision=next(d for d in review["decisions"] if d["candidate_id"]==c["candidate_id"])
            decision.update(decision="approved",reviewer="fixture reviewer",rationale="Exact fixture evidence checked",
                            annotations=[{"kind":"node","record":{"node_id":"EVT-REVIEW-TEST","title":"Evolution complete"}},
                            {"kind":"assertion","record":{"assertion_id":"TEST-LEVEL","subject":"PHILL","predicate":"level","value":350,"valid_from":"EVT-REVIEW-TEST","valid_until":None,"end_kind":"open"}}])
            packet=stage(db,snap,queue,review)
            self.assertEqual(len(packet["files"]),2)
            self.assertEqual(packet["validation"],"structural_and_point_conflict_checks_passed")
            self.assertEqual(db.execute("SELECT count(*) FROM temporal_assertion").fetchone()[0],0)
            self.assertFalse((self.repo/"runtime/discovery/temporal_order.json").exists())
        output=self.root/"staged"
        write_stage(output,packet)
        self.assertTrue((output/"review_receipt.json").exists())
        self.assertTrue((output/"runtime/discovery/temporal_order.json").exists())
        with self.assertRaises(FileExistsError):
            write_stage(output,packet)

    def test_annotation_review_rejects_stale_tampered_and_conflicting(self):
        snap,path=self.review_fixture()
        with connect(self.db,readonly=True) as db:
            queue=scan(db,snap.sha,limit=2000)
            with self.assertRaisesRegex(ValueError,"commit"):
                scan(db,"0"*40)
            review=make_review(queue)
            candidate=next(c for c in queue["candidates"] if c["source_path"]==path)
            d=next(d for d in review["decisions"] if d["candidate_id"]==candidate["candidate_id"])
            with self.assertRaisesRegex(ValueError,"no approved"):
                stage(db,snap,queue,review)
            d.update(decision="approved",reviewer="r",rationale="fixture",
                     annotations=[{"kind":"node","record":{"node_id":"EVT-C","title":"Test"}},
                                  {"kind":"assertion","record":{"assertion_id":"X","subject":"PHILL","predicate":"level","value":350,"valid_from":"EVT-C","valid_until":None,"end_kind":"open"}},
                                  {"kind":"assertion","record":{"assertion_id":"Y","subject":"PHILL","predicate":"level","value":351,"valid_from":"EVT-C","valid_until":None,"end_kind":"open"}}])
            with self.assertRaisesRegex(ValueError,"conflict"):
                stage(db,snap,queue,review)
            d["annotations"][-1]["record"]["value"]=350
            with self.assertRaisesRegex(ValueError,"duplicate semantic"):
                stage(db,snap,queue,review)
            d["annotations"].pop()
            candidate["evidence"]="altered"
            with self.assertRaisesRegex(ValueError,"digest"):
                stage(db,snap,queue,review)

    def test_semantic_review_exchange_is_unapproved(self):
        snap,path=self.review_fixture()
        with connect(self.db,readonly=True) as db:
            queue=scan(db,snap.sha,limit=2000)
            requests=prepare(db,snap,queue,limit=20)
        self.assertTrue(requests["requests"])
        def extractor(purpose,prompt):
            self.assertEqual(purpose,"extract_history")
            c=json.loads(prompt)["candidate"]
            if c["source_path"]!=path:
                return json.dumps({"candidate_id":c["candidate_id"],"disposition":"abstain",
                    "confidence":"low","rationale":"Not enough evidence","annotations":[]})
            return json.dumps({"candidate_id":c["candidate_id"],"disposition":"propose",
                "confidence":"high","rationale":"Fixture records evolution",
                "annotations":[{"kind":"node","record":{"node_id":"EVT-SEMANTIC","title":"Evolution complete"}},
                               {"kind":"assertion","record":{"assertion_id":"SEM-LEVEL","subject":"PHILL",
                                 "predicate":"level","value":350,"valid_from":"EVT-SEMANTIC",
                                 "valid_until":None,"end_kind":"unknown"}}]})
        raw=dispatch_requests(requests,extractor,"fixture-extractor")
        proposals=import_proposals(requests,raw)
        critics=prepare_critics(requests,proposals)
        self.assertTrue(critics["requests"])
        def critic(purpose,prompt):
            self.assertEqual(purpose,"critique_history")
            p=json.loads(prompt)
            self.assertNotIn("confidence",p)
            self.assertNotIn("rationale",p)
            return json.dumps({"candidate_id":p["candidate"]["candidate_id"],"assessments":[
                {"index":i,"verdict":"supported","rationale":"Fixture quote supports this"}
                for i in range(len(p["annotations"]))]})
        reports=import_critics(critics,dispatch_requests(critics,critic,"fixture-critic"),proposals)
        output=review_suggestions(queue,proposals,reports)
        self.assertEqual(output["approval"],"none")
        self.assertTrue(all(d["decision"]=="pending" and not d["annotations"]
                            for d in output["review_template"]["decisions"]))
        with connect(self.db,readonly=True) as db:
            with self.assertRaisesRegex(ValueError,"no approved"):
                stage(db,snap,queue,output["review_template"])

    def test_semantic_review_rejects_bad_labels_and_binding(self):
        snap,path=self.review_fixture()
        with connect(self.db,readonly=True) as db:
            queue=scan(db,snap.sha,limit=2000)
            requests=prepare(db,snap,queue,limit=20)
        def bad(purpose,prompt):
            c=json.loads(prompt)["candidate"]
            return json.dumps({"candidate_id":c["candidate_id"],"disposition":"propose",
                "confidence":"high","rationale":"Unsupported entity",
                "annotations":[{"kind":"assertion","record":{"assertion_id":"X","subject":"INVENTED",
                "predicate":"level","value":350,"valid_from":None,"valid_until":None,"end_kind":"unknown"}}]})
        raw=dispatch_requests(requests,bad,"fixture-model")
        with self.assertRaisesRegex(ValueError,"unknown assertion subject"):
            import_proposals(requests,raw)
        raw["responses"][0]["prompt_digest"]="wrong"
        with self.assertRaisesRegex(ValueError,"digest"):
            import_proposals(requests,raw)

    def test_discovery_api_revision_scope_and_readonly_queries(self):
        row,a,b,c=self.bitemporal_fixture()
        self.write("runtime/discovery/temporal_assertions.json",json.dumps({"schema":1,"assertions":[row]}))
        snap=self.commit()
        build(snap,self.db)
        def get(url,**args):
            return query_index(self.db,url+("?" + urlencode(args) if args else ""),snap.sha)
        self.assertEqual(get("/v1/health")["indexed_commit"],snap.sha)
        result=get("/v1/search",q="Shadownet")
        self.assertEqual(result["data"]["canon"],"ASCENDANT")
        self.assertTrue(result["data"]["results"])
        hit=result["data"]["results"][0]
        record=get("/v1/record",path=hit["path"],locator=hit["locator"])["data"]["record"]
        self.assertIn("Shadownet",record["body"])
        with self.assertRaises(APIError) as ctx:
            get("/v1/record",path=hit["path"],locator=hit["locator"],canon="ROOT")
        self.assertEqual(ctx.exception.status,404)
        self.assertEqual(get("/v1/fact-at",subject="PHILL",predicate="sample_status",event=a)["data"]["state"],"SUPPORTED")
        self.assertEqual(get("/v1/temporal-assertions",subject="PHILL",limit=1)["data"]["pagination"]["total"],1)
        self.assertEqual(get("/v1/chronology",left=a,right=b)["data"]["relation"],"BEFORE")
        self.assertEqual(get("/v1/knowledge-at",holder="PHILL",fact="unrecorded",event=a)["data"]["state"],"UNRESOLVED")
        for url in ("/v1/search?q=Shadownet&q=other","/v1/search?q=%ZZ","/v1/search?q=x&limit=101",
                    "/v1/search?q=x&sql=select","/v1/search?q=x&include_shared=1","/v1/fact-at?subject=PHILL",
                    "/v1/search?q=x&recorded_at="+snap.sha):
            with self.assertRaises(APIError) as ctx:
                query_index(self.db,url,snap.sha)
            self.assertEqual(ctx.exception.status,400)
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md","## New\nNew state\n")
        newer=self.commit()
        build(newer,self.db)
        with self.assertRaises(APIError) as ctx:
            get("/v1/health")
        self.assertEqual(ctx.exception.status,409)
        result=query_index(self.db,"/v1/fact-at?"+urlencode({"subject":"PHILL","predicate":"sample_status","event":a,"recorded_at":snap.sha}),newer.sha)
        self.assertEqual(result["indexed_commit"],newer.sha)
        self.assertEqual(result["data"]["commit"],snap.sha)

    def test_discovery_api_http_access_controls(self):
        snap=GitSnapshot.from_ref(self.repo)
        build(snap,self.db)
        token="a"*40
        with make_server(self.db,snap.sha,token,0) as server:
            thread=threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            self.addCleanup(thread.join,3)
            port=server.server_address[1]
            def request(method="GET",target="/v1/health",headers=None):
                conn=http.client.HTTPConnection("127.0.0.1",port,timeout=4)
                try:
                    conn.request(method,target,headers=headers or {})
                    response=conn.getresponse()
                    return response.status,dict(response.getheaders()),json.loads(response.read())
                finally:
                    conn.close()
            try:
                self.assertEqual(request()[0],401)
                conn=http.client.HTTPConnection("127.0.0.1",port,timeout=4)
                try:
                    conn.request("GET","/codex/")
                    response=conn.getresponse()
                    shell=response.read().decode()
                    self.assertEqual(response.status,200)
                    self.assertIn("default-src 'none'",response.getheader("Content-Security-Policy"))
                    self.assertIn("Pathweave Codex",shell)
                    self.assertNotIn(token,shell)
                    self.assertNotIn(snap.sha,shell)
                finally:
                    conn.close()
                for asset in ("/codex/style.css","/codex/app.js"):
                    conn=http.client.HTTPConnection("127.0.0.1",port,timeout=4)
                    try:
                        conn.request("GET",asset)
                        response=conn.getresponse()
                        self.assertEqual(response.status,200)
                        self.assertNotIn(token,response.read().decode())
                    finally:
                        conn.close()
                self.assertEqual(request(target="/codex/../discovery_api.py")[0],401)
                self.assertEqual(request(target="/codex/",headers={"Host":"example.invalid"})[0],403)
                auth={"Authorization":"Bearer "+token}
                status,headers,data=request(headers=auth)
                self.assertEqual(status,200)
                self.assertEqual(headers["Cache-Control"],"no-store")
                self.assertNotIn("Access-Control-Allow-Origin",headers)
                self.assertEqual(data["indexed_commit"],snap.sha)
                self.assertEqual(request(headers={**auth,"Host":"example.invalid"})[0],403)
                self.assertEqual(request(headers={**auth,"Origin":"http://example.invalid"})[0],403)
                self.assertEqual(request("POST",headers=auth)[0],405)
                self.assertEqual(request(target="/v1/build",headers=auth)[0],404)
                self.assertEqual(request(target="/v1/search?q=hello&token="+token,headers=auth)[0],400)
            finally:
                server.shutdown()
                thread.join(3)

    def test_profile_current_mirror_and_canon_scope(self):
        index="canons/ASCENDANT/character_sheets/00_Character_Sheets_INDEX.md"
        self.write(index,"- current/Phill_Character_Sheet.md\n- Phill_Character_Sheet.md\n")
        current="canons/ASCENDANT/character_sheets/current/Phill_Character_Sheet.md"
        legacy="canons/ASCENDANT/character_sheets/Phill_Character_Sheet.md"
        self.write(current,"# Phill\n## Current portrayal\nCurrent mirror text.\n")
        self.write(legacy,"# Phill\n## Historical\nStale mirror text.\n")
        self.write("canons/ASCENDANT/02_Phill_Stat_Sheet.md","# Stats\nCurrent numbers.\n")
        self.write("canons/ROOT/character_sheets/current/Phill_Character_Sheet.md","# Different canon\n")
        snap=self.commit()
        build(snap,self.db)
        data=query_index(self.db,"/v1/profile?entity_id=PHILL&limit=1",snap.sha)["data"]
        self.assertEqual(data["identity"]["entity_id"],"PHILL")
        self.assertEqual([d["role"] for d in data["documents"]],["stat_sheet","current_mirror","superseded_mirror"])
        self.assertEqual(data["documents"][1]["path"],current)
        self.assertTrue(data["documents"][1]["sections_truncated"])
        self.assertEqual(data["documents"][2]["sections"],[])
        hit=data["documents"][1]["sections"][0]
        record=query_index(self.db,"/v1/record?"+urlencode({"path":hit["path"],"locator":hit["locator"]}),snap.sha)["data"]["record"]
        self.assertEqual(record["blob"],hit["blob"])
        with self.assertRaises(APIError):
            query_index(self.db,"/v1/profile?entity_id=PHILL&canon=ROOT",snap.sha)
        with self.assertRaises(APIError):
            query_index(self.db,"/v1/profile?entity_id=PHILL&scope=academy&path=other",snap.sha)

    def test_vector_index_revision_scope_and_exact_provenance(self):
        from pathweave_runtime.vector_discovery import initialize, prepare, embed_batch, import_batch, semantic_search, status
        snap=GitSnapshot.from_ref(self.repo)
        build(snap,self.db)
        initialize(self.db,snap.sha)
        def next_batch():
            with connect(self.db,readonly=True) as db:
                return prepare(db,snap.sha,"fixture-v1",3,limit=2)
        def embed(texts):
            # Deterministic synthetic vectors exercise retrieval mechanics,
            # not semantic relevance or real embedding quality.
            return [[1,0,0] if "Shadownet" in t else [0,1,0] for t in texts]
        packet=next_batch()
        response=embed_batch(packet,embed)
        self.assertEqual(import_batch(self.db,packet,response)["added"],len(packet["items"]))
        self.assertEqual(import_batch(self.db,packet,response)["added"],0)
        with connect(self.db,readonly=True) as db:
            with self.assertRaisesRegex(ValueError,"coverage incomplete"):
                semantic_search(db,snap.sha,"fixture-v1",[1,0,0])
        for _ in range(100):
            packet=next_batch()
            if not packet["items"]:
                break
            import_batch(self.db,packet,embed_batch(packet,embed))
        else:
            self.fail("fixture batching did not terminate")
        with connect(self.db,readonly=True) as db:
            self.assertTrue(status(db,snap.sha,"fixture-v1")["complete"])
            result=semantic_search(db,snap.sha,"fixture-v1",[1,0,0])
            hit=result["results"][0]
            self.assertIn("Shadownet",hit["excerpt"])
            self.assertEqual(hit["canon"],"ASCENDANT")
            self.assertEqual(hit["score"],1)
            record=db.execute("SELECT body FROM record WHERE path=? AND locator=?",(hit["path"],hit["locator"])).fetchone()[0]
            self.assertEqual(record[hit["chunk_char_start"]:hit["chunk_char_end"]],hit["excerpt"])
            with self.assertRaisesRegex(ValueError,"coverage incomplete"):
                semantic_search(db,snap.sha,"fixture-v1",[1,0,0],canon="ROOT")
            with self.assertRaisesRegex(ValueError,"zero"):
                semantic_search(db,snap.sha,"fixture-v1",[0,0,0])
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md","## New\nUnique new material\n")
        new=self.commit()
        build(new,self.db)
        with connect(self.db,readonly=True) as db:
            with self.assertRaisesRegex(ValueError,"stale"):
                status(db,new.sha,"fixture-v1")
        initialize(self.db,new.sha)
        with connect(self.db,readonly=True) as db:
            state=status(db,new.sha,"fixture-v1")
            self.assertGreater(state["embedded"],0)
            self.assertGreater(state["missing"],0)

    def test_vector_batch_binding_and_atomic_invalid_response(self):
        from pathweave_runtime.vector_discovery import initialize, prepare, embed_batch, import_batch, status
        snap=GitSnapshot.from_ref(self.repo)
        build(snap,self.db)
        initialize(self.db,snap.sha)
        with connect(self.db,readonly=True) as db:
            packet=prepare(db,snap.sha,"fixture-v1",2)
        response=embed_batch(packet,lambda texts:[[1,1] for _ in texts])
        response["responses"][-1]["vector"]=[0,0]
        with self.assertRaisesRegex(ValueError,"zero"):
            import_batch(self.db,packet,response)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(status(db,snap.sha,"fixture-v1")["embedded"],0)
        response=embed_batch(packet,lambda texts:[[1,1] for _ in texts])
        bad=json.loads(json.dumps(packet))
        bad["items"][0]["text"]="tampered"
        bad["packet_digest"]=digest({k:v for k,v in bad.items() if k!="packet_digest"})
        response["packet_digest"]=bad["packet_digest"]
        with self.assertRaisesRegex(ValueError,"differs"):
            import_batch(self.db,bad,response)
        with connect(self.db,readonly=True) as db:
            self.assertEqual(status(db,snap.sha,"fixture-v1")["embedded"],0)

    def test_hybrid_fusion_and_explicit_provider(self):
        from pathweave_runtime.hybrid_discovery import QueryProvider, fuse
        from pathweave_runtime.vector_discovery import initialize, prepare, embed_batch, import_batch
        snap=GitSnapshot.from_ref(self.repo)
        build(snap,self.db)
        initialize(self.db,snap.sha)
        for _ in range(100):
            with connect(self.db,readonly=True) as db:
                p=prepare(db,snap.sha,"fixture-fusion",3,limit=32)
            if not p["items"]:
                break
            import_batch(self.db,p,embed_batch(p,lambda texts:[[1,0,0] if "Shadownet" in t else [0,1,0] for t in texts]))
        else:
            self.fail("embedding fixture did not finish")
        called=[]
        def embed(text):
            called.append(text)
            return [1,0,0]
        provider=QueryProvider("fixture-fusion",embed)
        url="/v1/ranked-search?q=Shadownet&limit=5"
        with self.assertRaises(APIError) as e:
            query_index(self.db,url,snap.sha)
        self.assertEqual(e.exception.status,503)
        self.assertFalse(query_index(self.db,"/v1/health",snap.sha)["data"]["semantic"]["available"])
        self.assertTrue(query_index(self.db,"/v1/health",snap.sha,provider)["data"]["semantic"]["available"])
        result=query_index(self.db,url,snap.sha,provider)["data"]
        self.assertEqual(called,["Shadownet"])
        self.assertTrue(result["coverage"]["complete"])
        self.assertEqual(result["ranking"],"weighted_reciprocal_rank_fusion")
        hit=result["results"][0]
        self.assertEqual(hit["matched_channels"],["lexical","semantic"])
        self.assertEqual(hit["canon"],"ASCENDANT")
        self.assertIn("Shadownet",hit["excerpt"])
        self.assertAlmostEqual(hit["score"],sum(0.5/(60+r) for r in hit["channel_ranks"].values()))
        result=query_index(self.db,url+"&mode=semantic",snap.sha,provider)["data"]
        self.assertEqual(result["mode"],"semantic")
        self.assertEqual(result["results"][0]["score"],1)
        with self.assertRaises(APIError):
            query_index(self.db,url+"&canon=ROOT",snap.sha,provider)
        self.assertEqual(len(called),2)
        with self.assertRaises(APIError):
            query_index(self.db,url+"&model=untrusted",snap.sha,provider)
        rows=[{"path":"a","locator":"x","canon":"ASCENDANT","blob":"b","byte_start":0,"score":-10,"excerpt":"lex"},
              {"path":"b","locator":"x","canon":"ASCENDANT","blob":"c","byte_start":0,"score":-5,"excerpt":"second"}]
        sem=[{**rows[1],"score":1,"excerpt":"sem"}]
        fused=fuse(rows,sem,limit=2)
        self.assertEqual(fused[0]["path"],"b")
        self.assertEqual(fused[0]["channel_excerpts"],{"lexical":"second","semantic":"sem"})
        with self.assertRaisesRegex(ValueError,"provenance"):
            fuse(rows,[{**sem[0],"blob":"different"}])
        with self.assertRaisesRegex(ValueError,"duplicate"):
            fuse(rows+rows,sem)

    def test_managed_refresh_backup_restore_and_failure_isolation(self):
        from pathweave_runtime.manage_discovery import Workspace, pinned, refresh, inspect, backup, restore
        old=GitSnapshot.from_ref(self.repo)
        ws=Workspace(self.root/"managed",self.repo,create=True)
        self.assertFalse(inspect(ws,old)["ready"])
        self.assertEqual(pinned(self.repo,old.sha).sha,old.sha)
        with self.assertRaisesRegex(ValueError,"full"):
            pinned(self.repo,"HEAD")
        with self.assertRaisesRegex(ValueError,"outside"):
            Workspace(self.repo/"bad",self.repo,create=True)
        first=refresh(ws,old,vectors=True)
        self.assertTrue(first["status"]["ready"])
        self.assertEqual(first["status"]["vector_mapping"],"current")
        backup_path=ws.root/"first.sqlite"
        backup(ws,old,backup_path)
        for reserved in ("index.sqlite-wal","index.sqlite-shm","index.sqlite-journal","manager.lock"):
            with self.assertRaisesRegex(ValueError,"reserved"):
                backup(ws,old,ws.root/reserved)
        sidecar=ws.root/"first.sqlite-wal"
        sidecar.touch()
        with self.assertRaisesRegex(ValueError,"sidecar"):
            restore(ws,old,backup_path)
        sidecar.unlink()
        with self.assertRaises(ValueError):
            backup(ws,old,backup_path)
        with ws.locked():
            with self.assertRaisesRegex(ValueError,"busy"):
                refresh(ws,old)
        self.write("canons/ASCENDANT/00_CURRENT_STATE.md","## New\nChanged state\n")
        newer=self.commit()
        result=refresh(ws,newer)
        self.assertGreater(result["build"]["reused"],0)
        self.assertEqual(result["status"]["vector_mapping"],"stale")
        self.assertFalse(inspect(ws,old)["ready"])
        with self.assertRaisesRegex(ValueError,"readiness"):
            restore(ws,newer,backup_path)
        self.assertTrue(inspect(ws,newer,True)["ready"])
        # Invalid manifest payload causes staged build to fail without
        # publishing it or destroying the previous successful index.
        self.write(self.shard,self.payload+"corrupted")
        invalid=self.commit()
        with self.assertRaises(ValueError):
            refresh(ws,invalid)
        self.assertTrue(inspect(ws,newer,True)["ready"])
        self.assertTrue(restore(ws,old,backup_path)["status"]["ready"])
        self.assertEqual(inspect(ws,old)["vector_mapping"],"current")
        self.assertFalse(inspect(ws,newer)["ready"])


if __name__ == "__main__":
    unittest.main()
