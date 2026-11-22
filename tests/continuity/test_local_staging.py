from pathlib import Path
import sqlite3
import unittest

from pathweave_runtime.environment import IsolationError
from pathweave_runtime.local_staging import local_staging


class LocalStagingTests(unittest.TestCase):
    def test_lifecycle_refresh_and_cleanup(self):
        with local_staging({"a":"synthetic apple"}, "a"*40) as svc:
            workspace = svc.workspace
            sid, token = svc.open_session()
            original = svc.canon_sha
            result = svc.dispatch("read",sid,token,{"query":"apple"})
            self.assertEqual(result["matches"], ["a"])
            self.assertEqual(result["authority"], "synthetic_only")
            svc.refresh({"b":"synthetic banana"})
            self.assertNotEqual(svc.canon_sha, original)
            self.assertEqual(svc.dispatch("evaluate",sid,token,{"query":"banana"})["match_count"],1)
            with sqlite3.connect(workspace/"staging.sqlite") as db:
                rows = db.execute("SELECT * FROM audit").fetchall()
            self.assertEqual(len(rows),2)
            self.assertNotIn("apple", str(rows))
            self.assertNotIn(token, str(rows))
            with self.assertRaises(IsolationError):
                svc.refresh({})
            self.assertEqual(svc.dispatch("read",sid,token,{"query":"banana"})["matches"],["b"])
        self.assertFalse(workspace.exists())
        with self.assertRaises(IsolationError):
            svc.open_session()

    def test_instances_and_sessions_are_isolated(self):
        with local_staging({"a":"one"}, "a"*40) as a, local_staging({"b":"two"}, "a"*40) as b:
            sid, token = a.open_session()
            other, other_token = b.open_session()
            self.assertNotEqual(a.workspace,b.workspace)
            for target, session, binding in ((b,sid,token),(b,other,token),(a,sid,other_token)):
                with self.assertRaises(IsolationError):
                    target.dispatch("read",session,binding,{"query":"one"})
            self.assertFalse((a.workspace/"staging.sqlite").exists())
            self.assertFalse((b.workspace/"staging.sqlite").exists())

    def test_denied_requests_do_not_create_audit(self):
        with local_staging({"a":"one"}, "a"*40) as svc:
            sid, token = svc.open_session()
            for op, request in (("sync",{"query":"one"}),("read",{"query":"one","ref":"main"}),
                                ("capture",{"query":"one"}),("checkpoint",{"query":"one"})):
                with self.assertRaises(IsolationError):
                    svc.dispatch(op,sid,token,request)
            self.assertFalse((svc.workspace/"staging.sqlite").exists())
