"""Discovery integration tests against a real pinned temporary Git repository."""
import hashlib
import json
from pathlib import Path
import sqlite3
import subprocess
import tempfile
import unittest

from pathweave_runtime.canon import GitSnapshot
from pathweave_runtime.discovery import build, search, message_spans, connect
from pathweave_runtime.structured_discovery import entities, events
from pathweave_runtime.fact_discovery import relationships, knowledge, compare_knowledge
from pathweave_runtime.temporal_discovery import temporal_nodes, chronology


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


if __name__ == "__main__":
    unittest.main()
