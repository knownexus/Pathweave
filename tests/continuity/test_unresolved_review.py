import unittest
import sqlite3
import json
from pathweave_runtime.unresolved_review import unresolved_review

SHA="a"*40

class UnresolvedReviewTests(unittest.TestCase):
    def setUp(self):
        db=sqlite3.connect(":memory:")
        db.row_factory=sqlite3.Row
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
                       [("commit",SHA),("schema","1"),("canons",json.dumps(["ASCENDANT","ROOT"]))])
        db.execute("INSERT INTO discovery_event VALUES('E','ASCENDANT_or_prefork','reference/a.md',9)")
        db.executemany("INSERT INTO discovery_event_who VALUES(?,?,?,?)",
                       [("E","unresolved",None,0),
                        ("E","scope_ambiguous",None,1),
                        ("E","current_graph_label_match","PHILL",2)])
        db.executemany("INSERT INTO temporal_anchor VALUES(?,?,?,?,?,?,?)",
                       [("ASCENDANT","not_found","E","start","a",1,"b"),
                        ("ASCENDANT","not_found","E","end","a",2,"b"),
                        ("ASCENDANT","indexed_message_locator","E","other","a",3,"b")])
        self.db=db

    def test_reasons_and_empty_canon(self):
        report=unresolved_review(self.db,SHA)
        self.assertEqual(report["participant_total"],2)
        self.assertEqual(report["anchor_total"],2)
        self.assertEqual(report["anchor_reasons"][0]["count"],2)
        self.assertNotIn("participant_items",report)
        root=unresolved_review(self.db,SHA,canon="ROOT")
        self.assertEqual(root["participant_reasons"],[])

    def test_bounded_opt_in_locators(self):
        report=unresolved_review(self.db,SHA,include_items=True,limit=1)
        self.assertEqual(len(report["participant_items"]),1)
        self.assertEqual(len(report["anchor_items"]),1)
        self.assertNotIn("label",json.dumps(report))
        self.assertNotIn("raw",json.dumps(report))

    def test_filtered_batches_are_stable(self):
        self.db.execute("INSERT INTO discovery_event_who VALUES(?,?,?,?)",
                        ("E","unresolved",None,3))
        first = unresolved_review(self.db,SHA,include_items=True,
                                  participant_reason="unresolved",limit=1)
        second = unresolved_review(self.db,SHA,include_items=True,
                                   participant_reason="unresolved",limit=1,offset=1)
        self.assertEqual([x["ordinal"] for x in first["participant_items"]],[0])
        self.assertEqual([x["ordinal"] for x in second["participant_items"]],[3])
        anchor = unresolved_review(self.db,SHA,include_items=True,
                                   anchor_reason="not_found",limit=1,offset=1)
        self.assertEqual(anchor["anchor_items"][0]["endpoint"],"start")
        self.assertEqual(first["participant_total"],3)

    def test_reason_selection_validates_index(self):
        for kwargs in ({"participant_reason":"not_in_index"},
                       {"anchor_reason":"invalid"},
                       {"participant_reason":""},
                       {"offset":-1},{"offset":100001},{"offset":True}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                unresolved_review(self.db,SHA,include_items=True,**kwargs)

    def test_bad_pin_and_options(self):
        for kwargs in ({"expected_commit":"b"*40}, {"canon":"OTHER"},
                       {"limit":0},{"limit":101},{"include_items":"yes"}):
            with self.subTest(kwargs=kwargs),self.assertRaises(ValueError):
                unresolved_review(self.db,kwargs.pop("expected_commit",SHA),**kwargs)
