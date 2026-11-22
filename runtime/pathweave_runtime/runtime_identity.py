"""Verify local Python package source against a pinned Git tree.

This checks on-disk source, not loaded bytecode or process integrity. Use a
trusted fresh process and checkout; never treat this as remote attestation.
"""
from pathlib import Path
import re
import subprocess

from .environment import IsolationError


def verify_runtime_source(repo, runtime_sha, package_dir=None):
    if not isinstance(runtime_sha, str) or not re.fullmatch(r"[0-9a-f]{40}", runtime_sha):
        raise IsolationError("full runtime commit required")
    root = Path(repo).resolve(strict=True)
    prefix = "runtime/pathweave_runtime/"
    package = Path(package_dir if package_dir is not None else Path(__file__).parent)
    if package.is_symlink() or package.resolve() != root / prefix.rstrip("/"):
        raise IsolationError("runtime package outside selected checkout")

    def git(*args):
        try:
            return subprocess.check_output(["git", *args], cwd=root, stderr=subprocess.DEVNULL)
        except subprocess.CalledProcessError as exc:
            raise IsolationError("runtime Git verification failed") from exc

    if git("rev-parse", runtime_sha+"^{commit}").decode().strip() != runtime_sha:
        raise IsolationError("runtime commit mismatch")
    entries = {}
    for row in git("ls-tree", "-r", "-z", runtime_sha, "--", prefix).split(b"\0"):
        if not row:
            continue
        meta, name = row.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        name = name.decode("utf-8")
        if name.endswith(".py"):
            if kind != "blob" or mode not in ("100644", "100755"):
                raise IsolationError("nonregular tracked Python source")
            entries[name[len(prefix):]] = oid
    if not entries or "__init__.py" not in entries:
        raise IsolationError("runtime source missing at selected commit")
    actual = {}
    for path in package.rglob("*"):
        if path.is_symlink():
            raise IsolationError("symlink inside runtime package")
        if path.suffix == ".py":
            if not path.is_file():
                raise IsolationError("nonregular Python source")
            actual[path.relative_to(package).as_posix()] = path
    if set(actual) != set(entries):
        raise IsolationError("runtime Python file inventory mismatch")
    for name, path in actual.items():
        if path.read_bytes() != git("cat-file", "blob", entries[name]):
            raise IsolationError("runtime Python content mismatch: "+name)
    return {"runtime_sha": runtime_sha, "python_files": len(entries),
            "verification": "on_disk_source_only"}
