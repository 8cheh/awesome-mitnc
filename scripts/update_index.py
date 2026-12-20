#!/usr/bin/env python3
"""Refresh/check the awesome-mitnc index.

Adoption evidence lives in code search, which needs authentication:
  gh search code 'MITNC-1.0 filename:LICENSE' --limit 1000
  gh search code 'LicenseRef-MITNC-1.0' --limit 1000
  gh search code '"MIT + NO CLAUDE"' --limit 1000
Classify: LICENSE* file containing MITNC-1.0 = confirmed; README/manifest/
description = declared; news/blog/feed/changelog only = mention (exclude).
This script validates data.json counts and, with --check-images, that every
<img> in README.md (including srcset) loads as an image.
"""
import json, re, sys, urllib.request, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent

def check_images():
    text = (ROOT / "README.md").read_text()
    urls = re.findall(r'<img[^>]+src="([^"]+)"', text)
    for srcset in re.findall(r'srcset="([^"]+)"', text):
        urls += [p.strip().split()[0] for p in srcset.split(",") if p.strip()]
    bad = []
    for u in urls:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "awesome-mitnc"})
            with urllib.request.urlopen(req, timeout=20) as r:
                if not r.headers.get_content_type().startswith("image/"):
                    bad.append((u, r.headers.get_content_type()))
        except Exception as e:
            bad.append((u, str(e)))
    print(f"{len(urls)} images, {len(bad)} broken")
    for u, e in bad:
        print("BROKEN", u, e)
    return 1 if bad else 0

def main():
    data = json.loads((ROOT / "data.json").read_text())
    rows = data["adopters"]
    conf = sum(r["evidence_class"] == "confirmed" for r in rows)
    decl = sum(r["evidence_class"] == "declared" for r in rows)
    assert data["counts"]["adopters_indexed"] == len(rows), "count mismatch"
    assert data["counts"]["confirmed_license_file"] == conf, "confirmed mismatch"
    assert data["counts"]["declared"] == decl, "declared mismatch"
    assert len({r["repo"].lower() for r in rows}) == len(rows), "duplicates"
    print(f"data.json OK: {len(rows)} adopters ({conf} confirmed, {decl} declared)")
    if "--check-images" in sys.argv:
        return check_images()
    return 0

if __name__ == "__main__":
    sys.exit(main())
