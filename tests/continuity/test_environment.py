from dataclasses import asdict, replace
import unittest

from pathweave_runtime.environment import (
    Environment, IsolationError, SessionBinding, require_operation, validate_isolation,
)


def fixture(name="production"):
    return Environment(name, name+"-app", name+"-deploy", name+"-endpoint",
                       name+"-store", name+"-signing", name+"-credential",
                       {"production":"read-write", "staging":"read-only",
                        "development":"none"}[name],
                       "a"*40, "b"*40, "v1", "v1")


class EnvironmentTests(unittest.TestCase):
    def test_valid_configs(self):
        for name in ("production", "staging", "development"):
            config = fixture(name)
            self.assertEqual(Environment.parse(asdict(config)), config)
        for name in ("staging", "development"):
            validate_isolation(fixture(name), fixture())

    def test_missing_extra_and_invalid_fields(self):
        raw = asdict(fixture("staging"))
        for key in raw:
            with self.subTest(key=key):
                with self.assertRaises(IsolationError):
                    Environment.parse({k:v for k,v in raw.items() if k != key})
        for changes in ({"extra": "x"}, {"name":"unknown"}, {"canon_sha":"main"},
                        {"runtime_sha":"HEAD"}, {"canon_sha":"0"*40},
                        {"application_id":None}, {"storage_identity":" "},
                        {"credential_mode":"read-write"}):
            with self.subTest(changes=changes):
                with self.assertRaises(IsolationError):
                    Environment.parse(dict(raw, **changes))

    def test_every_shared_resource_rejected(self):
        prod = fixture()
        stage = fixture("staging")
        for key in ("application_id", "deployment_id", "endpoint_identity",
                    "storage_identity", "signing_identity", "credential_identity"):
            with self.subTest(key=key):
                with self.assertRaises(IsolationError):
                    validate_isolation(replace(stage, **{key:getattr(prod,key)}), prod)

    def test_wrong_baseline_or_candidate(self):
        for candidate, baseline in ((fixture(),fixture()),
                                    (fixture("staging"),fixture("development"))):
            with self.assertRaises(IsolationError):
                validate_isolation(candidate, baseline)

    def test_operations_default_deny(self):
        for name in ("staging","development"):
            for op in ("capture","checkpoint","sync","unknown","delete","dry_run"):
                with self.subTest(name=name, op=op):
                    with self.assertRaises(IsolationError):
                        require_operation(fixture(name), op)
            require_operation(fixture(name), "read")
            require_operation(fixture(name), "evaluate")
        require_operation(fixture(), "capture")
        with self.assertRaises(IsolationError):
            require_operation(replace(fixture(),credential_mode="read-only"),"capture")

    def test_session_binding_and_canon_refresh(self):
        config = fixture("staging")
        binding = SessionBinding.from_environment(config)
        binding.require_compatible(config)
        binding.require_compatible(replace(config,canon_sha="c"*40))
        for changes in ({"runtime_sha":"d"*40},{"tool_contract":"v2"},
                        {"receipt_schema":"v2"},{"signing_identity":"other"},
                        {"application_id":"other"}):
            with self.assertRaises(IsolationError):
                binding.require_compatible(replace(config, **changes))
        with self.assertRaises(IsolationError):
            binding.require_compatible(fixture())

    def test_ambiguous_resource_identifiers(self):
        for value in ("PROD", "prod/../stage", "https://prod", "prod:443",
                      "prod\\stage", "prod\u200b", "a"*129):
            with self.subTest(value=value):
                with self.assertRaises(IsolationError):
                    replace(fixture("staging"), endpoint_identity=value).validate()
