"""Full-corpus offline staging smoke test. No network or live writes."""
from pathlib import Path
import subprocess

from pathweave_runtime.environment import IsolationError
from pathweave_runtime.runtime_identity import verify_runtime_source
from pathweave_runtime.snapshot_staging import snapshot_staging


def main():
    root = Path(__file__).resolve().parents[2]
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    report = verify_runtime_source(root, sha)
    before = subprocess.check_output(["git", "status", "--porcelain"], cwd=root)
    with snapshot_staging(root, sha, sha) as a, snapshot_staging(root, sha, sha) as b:
        sid, token = a.open_session()
        other, _ = b.open_session()
        assert a.workspace != b.workspace
        result = a.dispatch("read", sid, token, {"query": "Shadownet"})
        assert result["indexed_commit"] == sha and result["authority"] == "discovery_only"
        hits = result["data"]["results"]
        assert hits and all(hit["path"] and hit["locator"] and hit["blob"] for hit in hits)
        for svc, session, op, req in ((b, other, "read", {"query":"Shadownet"}),
                                      (a, sid, "checkpoint", {"query":"Shadownet"}),
                                      (a, sid, "read", {"query":"Shadownet","ref":"main"})):
            try:
                svc.dispatch(op, session, token, req)
            except IsolationError:
                pass
            else:
                raise AssertionError("isolation violation")
        a.refresh(sha)
        assert a.dispatch("evaluate", sid, token, {"query":"Shadownet"})["returned_matches"] > 0
        workspaces = (a.workspace, b.workspace)
    assert all(not p.exists() for p in workspaces)
    assert subprocess.check_output(["git", "status", "--porcelain"], cwd=root) == before
    assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip() == sha
    print("Offline full-corpus staging passed; verified Python files:", report["python_files"])


if __name__ == "__main__":
    main()
