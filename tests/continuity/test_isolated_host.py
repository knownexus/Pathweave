from dataclasses import replace
import unittest

from pathweave_runtime.environment import IsolationError
from pathweave_runtime.isolated_host import IsolatedHost
from test_environment import fixture


class IsolatedHostTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.config = fixture("staging")
        self.sid = "synthetic-session-01"
        self.host = self.make_host()
        self.token = self.host.open_session(self.sid)

    def handler(self, kind):
        def run(query, sha):
            self.calls.append((kind, query, sha))
            return kind
        return run

    def make_host(self, **changes):
        kwargs = dict(config=self.config, production_baseline=fixture(),
                      loaded_runtime_sha=self.config.runtime_sha,
                      loaded_canon_sha=self.config.canon_sha, _key=b"s"*32,
                      _read=self.handler("read"), _evaluate=self.handler("evaluate"))
        return IsolatedHost(**dict(kwargs, **changes))

    def dispatch(self, operation="read", **changes):
        kwargs = dict(authenticated_session_id=self.sid, token=self.token,
                      request={"query": "synthetic query"})
        return self.host.dispatch(operation, **dict(kwargs, **changes))

    def test_read_and_evaluate(self):
        self.assertEqual(self.dispatch(), "read")
        self.assertEqual(self.dispatch("evaluate"), "evaluate")
        self.assertEqual(len(self.calls), 2)

    def test_write_aliases_and_unknown_operations_never_dispatch(self):
        for op in ("capture", "checkpoint", "sync", "delete", "dry_run",
                   "capture_visible_tail", "save_checkpoint", "READ", "", None, []):
            with self.subTest(op=op), self.assertRaises(IsolationError):
                self.dispatch(op)
        self.assertEqual(self.calls, [])

    def test_invalid_binding_never_dispatches(self):
        for changes in ({"token":""}, {"token":self.token[:-1]},
                        {"authenticated_session_id":"synthetic-session-02"}):
            with self.assertRaises(IsolationError):
                self.dispatch(**changes)
        self.assertEqual(self.calls, [])

    def test_request_cannot_override_deployment_or_pin(self):
        for field in ("environment","ref","canon_sha","runtime_sha","handler",
                      "operation","dry_run","credentials"):
            with self.assertRaises(IsolationError):
                self.dispatch(request={"query":"hello",field:"production"})
        for request in ({}, {"query":""}, {"query":5}, {"query":"x"*8193}, []):
            with self.assertRaises(IsolationError):
                self.dispatch(request=request)
        self.assertEqual(self.calls, [])

    def test_production_and_mismatched_build_rejected(self):
        for changes in ({"config":fixture()}, {"loaded_runtime_sha":"c"*40},
                        {"loaded_canon_sha":"c"*40}, {"_key":b"x"},
                        {"config":replace(self.config,storage_identity=fixture().storage_identity)},
                        {"_read":None}):
            with self.assertRaises(IsolationError):
                self.make_host(**changes)
        self.assertEqual(self.calls, [])

    def test_refresh_keeps_old_adapter_and_binding(self):
        newer = self.host.refresh(verified_canon_sha="c"*40,
                                  read_handler=self.handler("new-read"),
                                  evaluate_handler=self.handler("new-evaluate"))
        self.assertEqual(newer.dispatch("read", authenticated_session_id=self.sid,
                                       token=self.token, request={"query":"q"}), "new-read")
        self.assertEqual(self.calls[-1][-1], "c"*40)
        self.assertEqual(self.host.loaded_canon_sha, self.config.canon_sha)
        with self.assertRaises(IsolationError):
            self.host.refresh(verified_canon_sha="main",
                              read_handler=self.handler("x"),
                              evaluate_handler=self.handler("y"))

    def test_other_key_rejects_token(self):
        other = self.make_host(_key=b"t"*32)
        with self.assertRaises(IsolationError):
            other.dispatch("read", authenticated_session_id=self.sid,
                           token=self.token, request={"query":"q"})
        self.assertEqual(self.calls, [])
