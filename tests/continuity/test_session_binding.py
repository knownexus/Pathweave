from dataclasses import replace
import unittest

from pathweave_runtime.environment import IsolationError, SessionBinding
from pathweave_runtime.session_binding import (
    issue_binding, verify_binding, require_separate_keys,
)
from test_environment import fixture


class AuthenticatedBindingTests(unittest.TestCase):
    def setUp(self):
        self.config = fixture("staging")
        self.key = b"s"*32
        self.sid = "synthetic-session-01"
        self.token = issue_binding(self.config, self.sid, self.key)

    def verify(self, token=None, config=None, sid=None, key=None):
        return verify_binding(self.token if token is None else token,
                              self.config if config is None else config,
                              self.sid if sid is None else sid,
                              self.key if key is None else key)

    def test_round_trip_and_canon_refresh(self):
        self.assertEqual(self.verify(), SessionBinding.from_environment(self.config))
        self.verify(config=replace(self.config, canon_sha="c"*40))

    def test_runtime_contract_and_namespace_changes(self):
        for changes in ({"runtime_sha":"c"*40}, {"tool_contract":"v2"},
                        {"receipt_schema":"v2"}, {"application_id":"other"},
                        {"signing_identity":"other"}):
            with self.subTest(changes=changes), self.assertRaises(IsolationError):
                self.verify(config=replace(self.config, **changes))

    def test_cross_environment_replay_even_with_same_key(self):
        with self.assertRaises(IsolationError):
            self.verify(config=fixture())

    def test_cross_session_replay(self):
        with self.assertRaises(IsolationError):
            self.verify(sid="synthetic-session-02")

    def test_wrong_key(self):
        with self.assertRaises(IsolationError):
            self.verify(key=b"p"*32)

    def test_tampering_and_invalid_tokens(self):
        for token in ("", None, 12, "x"*10000, self.token+"0",
                      "0"+self.token[1:],
                      self.token[:-1]+("0" if self.token[-1] != "0" else "1")):
            if token is None:
                with self.assertRaises(IsolationError):
                    verify_binding(token, self.config, self.sid, self.key)
                continue
            with self.subTest(token_type=type(token)), self.assertRaises(IsolationError):
                self.verify(token=token)

    def test_invalid_key_and_identifier(self):
        for key in (b"", b"s"*31, "s"*32):
            with self.assertRaises(IsolationError):
                issue_binding(self.config, self.sid, key)
        for sid in ("", "short", "synthetic/session/01"):
            with self.assertRaises(IsolationError):
                issue_binding(self.config, sid, self.key)

    def test_separate_key_requirement(self):
        require_separate_keys(b"p"*32, self.key)
        with self.assertRaises(IsolationError):
            require_separate_keys(self.key, self.key)
