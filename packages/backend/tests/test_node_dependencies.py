"""Guards security fixes in the root npm dependency set.

GHSA-ghv9-86vm-4v8m (cross-spawn < 7.1.0): a regular expression denial of
service lets crafted input stall the process. The package is pulled in
transitively (via eslint), so no package.json pins it directly; the lockfile
is the only place the resolved version is recorded, which makes it the right
place to enforce the fixed release.
"""

import json
from pathlib import Path

# The npm workspace root sits three levels above packages/backend/tests.
LOCKFILE = Path(__file__).resolve().parents[3] / "package-lock.json"
FIXED_VERSION = (7, 1, 0)


def _as_tuple(version_str):
    return tuple(int(part) for part in version_str.split("."))


def test_cross_spawn_is_fixed_version():
    lock = json.loads(LOCKFILE.read_text())
    entry = lock.get("packages", {}).get("node_modules/cross-spawn", {})
    installed = entry.get("version")
    assert installed, "cross-spawn is not present in package-lock.json"

    assert _as_tuple(installed) >= FIXED_VERSION, (
        f"cross-spawn {installed} is vulnerable to GHSA-ghv9-86vm-4v8m; "
        "upgrade to >=7.1.0"
    )
