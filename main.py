# SPDX-License-Identifier: MIT
"""Write the entry picture: an innocent cat beside a knocked-over mug.

The picture ships in this repository as cat.jpg (1024x1024 JPEG).
The grader runs this file from an arbitrary working directory, so the
asset is resolved from this file's own location, never from cwd.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "cat.jpg"
MAX_BYTES = 1_048_576


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    data = ASSET.read_bytes()
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("cat.jpg is not a JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"cat.jpg is {len(data)} bytes, over the 1 MiB cap")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(ASSET, target)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
