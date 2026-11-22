"""Privacy-preserving distinct-key diagnostics against synthetic indexed sources."""
import sqlite3
import unittest
from pathweave_runtime.anchor_dedup import anchor_dedup_report

SHA = "a"*40
P = "TX-ASC-20261101-001"
Q = "TX-ASC-20261102-002"
PATH = "canons/ASCENDANT/transcripts/sessions/2026-11-01/shard.md"


class AnchorDedupTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE metadata(key TEXT,value TEXT);
            CREATE TABLE source(path TEXT,package_id TEXT,hash_verified INT,classification TEXT);
            CREATE TABLE record(path TEXT,message_number INT);
            CREATE TABLE discovery_event(event_id TEXT,canon_scope TEXT);
            CREATE TABLE discovery_event_span(event_id TEXT,endpoint TEXT,raw TEXT,
                package_id TEXT,message_number INT,resolution TEXT);
        """)
        self.db.executemany("INSERT INTO metadata VALUES(?,?)",
                            (("commit",SHA),("schema","1")))
        self.db.execute("INSERT INTO discovery_event VALUES('E','ASCENDANT_or_prefork')")
        self.db.execute("INSERT INTO source VALUES(?,?,?,?)",(PATH,P,1,"exact"))

    def add(self, endpoint, package, path, message):
        raw=f"{package} {path} msg {message}"
        self.db.execute("INSERT INTO discovery_event_span VALUES(?,?,?,?,?,?)",
                        ("E",endpoint,raw,package,message,"locator_not_indexed"))

    def test_deduplicates_exact_keys_and_hides_ids(self):
        self.add("a",P,PATH,12)
        self.add("b",P,PATH,12)
        self.add("c",P,PATH,13)
        self.add("d",Q,"missing.md",1)
        self.add("e",Q,"another.md",2)
        report=anchor_dedup_report(self.db,SHA)
        self.assertEqual(report["total"],5)
        self.assertEqual(report["missing_messages"],{
            "references":3,"distinct_keys":2,
            "duplicate_references":1,"largest_group":2})
        self.assertEqual(report["missing_packages"],{
            "references":2,"distinct_ids":1,
            "duplicate_references":1,"largest_group":2})
        rendered=str(report)
        self.assertNotIn(P,rendered)
        self.assertNotIn(Q,rendered)
        self.assertNotIn(PATH,rendered)
        self.assertEqual(anchor_dedup_report(self.db,SHA,canon="ROOT")["total"],0)

    def test_invalid_pin_and_canon_fail_closed(self):
        with self.assertRaises(ValueError):
            anchor_dedup_report(self.db,"b"*40)
        with self.assertRaises(ValueError):
            anchor_dedup_report(self.db,SHA,canon="OTHER")
