"""Synthetic repository-index combinations for read-only anchor failure diagnostics."""
import sqlite3
import unittest
from pathweave_runtime.anchor_cause import anchor_cause_report

SHA="a"*40
PACKAGE="TX-ASC-20261101-001"
PATH="canons/ASCENDANT/transcripts/sessions/2026-11-01/TX-ASC-20261101-001/shard.md"


class AnchorCauseTests(unittest.TestCase):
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

    def add(self, endpoint="start", path=PATH, package=PACKAGE, number=12):
        raw=f"{package} {path} msg {number}"
        self.db.execute("INSERT INTO discovery_event_span VALUES(?,?,?,?,?,?)",
                        ("E",endpoint,raw,package,number,"locator_not_indexed"))

    def report(self):
        try:
            return anchor_cause_report(self.db,SHA)
        finally:
            # Test fixtures intentionally mutate between independent calls;
            # production opens a separate readonly connection.
            self.db.execute("PRAGMA query_only=OFF")

    def test_missing_package_and_path(self):
        self.add()
        self.assertEqual(self.report()["causes"][0]["cause"],"package_not_indexed")
        self.db.execute("INSERT INTO source VALUES(?,?,?,?)",
                        ("other.md",PACKAGE,1,"exact"))
        self.assertEqual(self.report()["causes"][0]["cause"],"path_not_indexed")

    def test_bad_path_package_and_hash(self):
        self.add()
        self.db.execute("INSERT INTO source VALUES(?,?,?,?)",
                        (PATH,"OTHER",1,"exact"))
        self.assertEqual(self.report()["causes"][0]["cause"],"path_package_mismatch")
        self.db.execute("UPDATE source SET package_id=?,hash_verified=0",
                        (PACKAGE,))
        self.assertEqual(self.report()["causes"][0]["cause"],"source_not_hash_verified")

    def test_message_and_lookup_inconsistency(self):
        self.add()
        self.db.execute("INSERT INTO source VALUES(?,?,?,?)",
                        (PATH,PACKAGE,1,"exact"))
        self.assertEqual(self.report()["causes"][0]["cause"],"message_not_indexed")
        self.db.execute("INSERT INTO record VALUES(?,?)",(PATH,12))
        self.assertEqual(self.report()["causes"][0]["cause"],
                         "lookup_inconsistency_requires_review")

    def test_scope_and_revision_are_fail_closed(self):
        self.add()
        with self.assertRaises(ValueError):
            anchor_cause_report(self.db,"b"*40)
        with self.assertRaises(ValueError):
            anchor_cause_report(self.db,SHA,"UNKNOWN")
        self.assertEqual(anchor_cause_report(self.db,SHA,"ROOT")["total"],0)
