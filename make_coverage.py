#!/usr/bin/env python3
"""Write cells/coverage.json from an existing cells/index.json (build 52).

    python3 make_coverage.py [CELLS_DIR]

For cells already built and published, so coverage.json can be added without
rebuilding them. build_cells.py writes the same file on every new build.
Checks that every listed cell file exists and lies inside a listed region.
"""
import json
import math
import os
import sys

from build_cells import STEP, write_coverage


def main(cells_dir):
    with open(os.path.join(cells_dir, "index.json")) as f:
        index = json.load(f)
    if "regions" not in index:
        sys.exit("index.json has no regions: rebuild with build_cells.py")
    regs = [(r["name"], *r["bounds"]) for r in index["regions"]]

    def inside(name):
        la, lo = (int(x) for x in name[1:].split("_"))
        s, w = la / 100, lo / 100
        # touching a region is enough here: build_cells.py also writes the
        # row/column just past a north or east edge (ways that reach the
        # edge). The app only trusts cells wholly inside a region.
        eps = 1e-9
        return any(s <= n + eps and s + STEP >= s0 - eps and
                   w <= e + eps and w + STEP >= w0 - eps
                   for _, s0, w0, n, e in regs)

    missing = [c["name"] for c in index["cells"]
               if not os.path.exists(os.path.join(cells_dir, c["name"] + ".json.gz"))]
    outside = [c["name"] for c in index["cells"] if not inside(c["name"])]
    if missing:
        sys.exit(f"{len(missing)} cells in index.json have no file, e.g. {missing[:3]}")
    if outside:
        sys.exit(f"{len(outside)} cells lie outside every region, e.g. {outside[:3]}")
    cov = write_coverage(cells_dir, index)
    size = os.path.getsize(os.path.join(cells_dir, "coverage.json"))
    print(f"coverage.json: {len(cov['cells'])} cells, {len(cov['regions'])} regions, "
          f"{size / 1024:.1f} KB, generated {cov['generated']}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "cells")
