"""Synthetic, private, bounded review of distinct missing locator keys."""
import sqlite3
import unittest
from pathweave_runtime.anchor_review import anchor_review_groups

SHA="a"*40
P="TX-ASC-20261101-001"
Q="TX-ASC-20261102-002"
PATH="canons/ASCENDANT/transcripts/2026-11-01/shard.md"

class AnchorReviewTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
          CREATE TABLE metadata(key TEXT,value TEXT);
          CREATE TABLE source(path TEXT,package_id TEXT,hash_verified INT,classification TEXT);
          CREATE TABLE record(path TEXT,message_number INT);
          CREATE TABLE discovery_event(event_id TEXT,canon_scope TEXT,index_path TEXT,index_line_start INT);
          CREATE TABLE discovery_event_span(event_id TEXT,endpoint TEXT,raw TEXT,
                     package_id TEXT,message_number INT,resolution TEXT);
        """)
        self.db.executemany("INSERT INTO metadata VALUES(?,?)",
                            (("commit",SHA),("schema","1")))
        self.db.execute("INSERT INTO discovery_event VALUES('E','ASCENDANT_or_prefork','reference/FIGHT_INDEX.md',17)")
        self.db.execute("INSERT INTO source VALUES(?,?,?,?)",(PATH,P,1,"exact"))

    def add(self, endpoint, package, path, number):
        self.db.execute("INSERT INTO discovery_event_span VALUES(?,?,?,?,?,?)",
                        ("E",endpoint,f"{package} {path} msg {number}",
                         package,number,"locator_not_indexed"))

    def report(self, **kwargs):
        return anchor_review_groups(self.db,SHA,**kwargs)

    def test_groups_duplicates_and_location_only(self):
        self.add("a",Q,"missing-a.md",3)
        self.add("b",Q,"missing-b.md",4)
        self.add("c","TX-ASC-20261103-003","missing.md",5)
        self.db.execute("PRAGMA query_only=OFF")
        report=self.report(kind="package",limit=1)
        self.assertEqual((report["distinct_keys"],report["total_references"]),(2,3))
        self.assertEqual(report["groups"][0]["references"],2)
        self.assertEqual(report["groups"][0]["sample_references"][0]["index_line"],17)
        self.assertNotIn("raw",str(report))
        second=self.report(kind="package",limit=1,offset=1)
        self.assertEqual(len(second["groups"]),1)

    def test_message_groups_preserve_shard_and_number(self):
        self.add("a",P,PATH,3)
        self.add("b",P,PATH,4)
        result=self.report(kind="message")
        self.assertEqual(result["distinct_keys"],2)
        self.assertEqual(result["groups"][0]["shard_path"],PATH)

    def test_fail_closed(self):
        with self.assertRaises(ValueError):
            anchor_review_groups(self.db,"b"*40)
        for kwargs in ({"canon":"INVALID"},{"kind":"bad"},{"limit":0},
                       {"limit":True},{"offset":-1},{"offset":True}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                self.report(**kwargs)
