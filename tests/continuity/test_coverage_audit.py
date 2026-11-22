"""Coverage audit checks are projection-only and revision-bound."""
import json
import sqlite3
import unittest

from pathweave_runtime.coverage_audit import coverage_report

SHA = "a"*40


class CoverageAuditTests(unittest.TestCase):
    def setUp(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript("""
        CREATE TABLE metadata(key TEXT,value TEXT);
        CREATE TABLE source(kind TEXT,classification TEXT,hash_verified INT,coverage TEXT);
        CREATE TABLE record(id INT);
        CREATE TABLE temporal_node(canon TEXT,kind TEXT);
        CREATE TABLE temporal_anchor(canon TEXT,resolution TEXT,node_id TEXT,endpoint TEXT,source_path TEXT,line_start INT,source_blob TEXT);
        CREATE TABLE discovery_entity(canon TEXT);
        CREATE TABLE discovery_relationship(canon TEXT);
        CREATE TABLE discovery_knowledge_assertion(canon TEXT);
        CREATE TABLE discovery_knowledge_effective(canon TEXT);
        CREATE TABLE discovery_event(event_id TEXT,canon_scope TEXT,index_path TEXT,index_line_start INT);
        CREATE TABLE discovery_event_who(event_id TEXT,resolution TEXT,entity_id TEXT,ordinal INT);
        CREATE TABLE knowledge_transition(canon TEXT);
        """)
        db.executemany("INSERT INTO metadata VALUES(?,?)",
                       (("commit",SHA),("schema","1"),("canons",json.dumps(["ASCENDANT"]))))
        db.executemany("INSERT INTO source VALUES(?,?,?,?)",
                       (("transcript","exact",1,"full"),("transcript","summary",0,"shard_only")))
        db.execute("INSERT INTO record VALUES(1)")
        db.executemany("INSERT INTO temporal_anchor(canon,resolution) VALUES(?,?)",
                       (("ASCENDANT","indexed_message_locator"),
                        ("ASCENDANT","ambiguous")))
        db.execute("INSERT INTO discovery_event(event_id,canon_scope) VALUES('e','ASCENDANT_or_prefork')")
        db.execute("INSERT INTO discovery_event_who(event_id,resolution,entity_id) VALUES('e','unresolved',NULL)")
        self.db = db

    def test_counts_and_no_inference(self):
        result = coverage_report(self.db,SHA)
        self.assertEqual(result["exact_transcript_sources"],1)
        self.assertEqual(result["shard_only_sources"],1)
        self.assertEqual(result["canons"]["ASCENDANT"]["unresolved_event_anchors"],1)
        self.assertEqual(result["canons"]["ASCENDANT"]["unresolved_event_people"],1)
        self.assertEqual(result["canons"]["ASCENDANT"]["knowledge_assertions"],0)
        self.assertEqual(result["authority"],"diagnostic_only")
        self.assertNotIn("complete",result["canons"]["ASCENDANT"])

    def test_resolved_graph_label_not_counted_as_unresolved(self):
        self.db.execute("INSERT INTO discovery_event_who(event_id,resolution,entity_id) VALUES(?,?,?)",
                        ("e", "current_graph_label_match", "PHILL"))
        self.assertEqual(
            coverage_report(self.db, SHA)["canons"]["ASCENDANT"]["unresolved_event_people"],
            1,
        )

    def test_revision_mismatch_fails(self):
        with self.assertRaises(ValueError):
            coverage_report(self.db,"b"*40)

    def test_incompatible_schema_fails(self):
        self.db.execute("UPDATE metadata SET value='999' WHERE key='schema'")
        with self.assertRaises(ValueError):
            coverage_report(self.db,SHA)
