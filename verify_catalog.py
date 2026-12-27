#!/usr/bin/env python3
"""
100% Deterministic Verification Gate for /workspace/b2b-intel-catalog/
Verifies:
  1. Zero volatile folder names (dist, build, out, coverage, target) under /workspace/b2b-intel-catalog/
  2. Discovery parity between /workspace/b2b-*-intel/ and catalog.json / CATALOG_MANIFEST.json
  3. Every DB sample pack (CSV, Parquet row count <= 100 & == min(100, primary_rows), column parity,
     non-empty DATA_DICTIONARY.md, PRICING_AND_LICENSE.md, README.md, verbatim SHA-256 SAMPLE_BUYER_REPORT.md)
  4. Every sample_zips/<slug>_sample_pack.zip passes ZipFile.testzip() is None, contains all 6 files,
     and matches exact SHA-256 & byte size in CATALOG_MANIFEST.json
  5. Live DuckDB base-table row-count parity & live audit check-count parity (0 mismatches)
  6. index.html inline JS passes node --check (0 errors) and embedded JSON parses & matches catalog.json
  7. README.md exists and matches verified portfolio totals
"""

from __future__ import annotations

import csv
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Any

import duckdb
import pyarrow.parquet as pq

WORKSPACE = Path("/workspace")
CATALOG_DIR = WORKSPACE / "b2b-intel-catalog"
SAMPLES_DIR = CATALOG_DIR / "samples"
ZIPS_DIR = CATALOG_DIR / "sample_zips"
VOLATILE_NAMES = {"dist", "build", "out", "coverage", "target"}
EXPECTED_PACK_FILES = [
    "README.md",
    "PRICING_AND_LICENSE.md",
    "DATA_DICTIONARY.md",
    "SAMPLE_BUYER_REPORT.md",
    "sample_100_rows.csv",
    "sample_100_rows.parquet",
]

checks: list[dict[str, Any]] = []


def record(name: str, passed: bool, detail: str) -> None:
    checks.append({"name": name, "passed": passed, "detail": detail})
    tag = "PASS" if passed else "FAIL"
    print(f"  [{tag}] {name}: {detail}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_live_audit(db_dir: Path, audit_path: Path) -> tuple[int, int, int]:
    with open(audit_path, "r", encoding="utf-8") as f:
        a = json.load(f)
    if "total_checks" in a and ("passed" in a or "passed_checks" in a):
        total = int(a["total_checks"])
        passed = int(a.get("passed", a.get("passed_checks", 0)))
        failed = int(a.get("failed", a.get("failed_checks", total - passed)))
        return total, passed, failed
    if "passed" in a and "failed" in a:
        passed = int(a["passed"])
        failed = int(a["failed"])
        return passed + failed, passed, failed
    if isinstance(a.get("checks"), dict) and "total" in a["checks"]:
        return int(a["checks"]["total"]), int(a["checks"]["passed"]), int(a["checks"]["failed"])
    if isinstance(a.get("summary"), dict) and "total_checks" in a["summary"]:
        return int(a["summary"]["total_checks"]), int(a["summary"]["passed"]), int(a["summary"]["failed"])
    if isinstance(a.get("verification"), dict) and "total_checks" in a["verification"]:
        return int(a["verification"]["total_checks"]), int(a["verification"]["passed"]), int(a["verification"]["failed"])

    vpy = db_dir / "verify.py"
    py_exec = sys.executable
    for cand in [db_dir / ".venv/bin/python", db_dir / "pyvenv/bin/python"]:
        if cand.exists() and os.access(cand, os.X_OK):
            py_exec = str(cand)
            break
    proc = subprocess.run([py_exec, str(vpy)], cwd=str(db_dir), capture_output=True, text=True, timeout=120)
    if proc.returncode != 0 and py_exec != sys.executable:
        proc = subprocess.run([sys.executable, str(vpy)], cwd=str(db_dir), capture_output=True, text=True, timeout=120)
    out = (proc.stdout or "") + "\n" + (proc.stderr or "")
    m = re.search(r"(\d+)\s+PASSED,\s*(\d+)\s+FAILED", out, re.I)
    if m:
        passed, failed = int(m.group(1)), int(m.group(2))
        return passed + failed, passed, failed
    m2 = re.search(r"(\d+)\s*/\s*(\d+)\s*(?:checks\s+)?pass", out, re.I)
    if m2:
        passed, total = int(m2.group(1)), int(m2.group(2))
        return total, passed, total - passed
    raise RuntimeError(f"Cannot parse verify.py output for {db_dir.name}")


def main() -> int:
    print("=== B2B Intelligence Catalog Deterministic Verification Gate ===")

    # 1. Volatile folder check
    bad_dirs = []
    for root, dirs, _ in os.walk(CATALOG_DIR):
        dirs[:] = [d for d in dirs if d != ".venv"]
        for d in dirs:
            if d in VOLATILE_NAMES:
                bad_dirs.append(os.path.join(root, d))
    record("no_volatile_folder_names", len(bad_dirs) == 0, f"volatile_dirs={bad_dirs}")

    # 2. Core files exist
    core_files = [
        CATALOG_DIR / "build_catalog.py",
        CATALOG_DIR / "verify_catalog.py",
        CATALOG_DIR / "catalog.json",
        CATALOG_DIR / "CATALOG_MANIFEST.json",
        CATALOG_DIR / "index.html",
        CATALOG_DIR / "README.md",
    ]
    missing_core = [p.name for p in core_files if not p.exists() or p.stat().st_size == 0]
    record("core_artifacts_present", len(missing_core) == 0, f"missing={missing_core}")
    if missing_core:
        return 1

    catalog = json.loads((CATALOG_DIR / "catalog.json").read_text(encoding="utf-8"))
    manifest = json.loads((CATALOG_DIR / "CATALOG_MANIFEST.json").read_text(encoding="utf-8"))

    # 3. Discovery parity
    live_complete = []
    for p in sorted(glob.glob(str(WORKSPACE / "b2b-*-intel"))):
        d = Path(p)
        if not d.is_dir():
            continue
        ducks = sorted(d.glob("*.duckdb"))
        rep = d / "reports"
        ana = [rep / fn for fn in ("analytics_summary.json", "phase2_analytics.json") if (rep / fn).exists()]
        aud = [rep / fn for fn in ("audit.json", "phase3_audit.json", "phase2_audit.json") if (rep / fn).exists()]
        sbr = d / "SAMPLE_BUYER_REPORT.md"
        if ducks and ana and aud and sbr.exists():
            live_complete.append(d.name)

    cat_slugs = sorted(d["slug"] for d in catalog["databases"])
    man_slugs = sorted(b["slug"] for b in manifest["bundles"])
    record(
        "discovery_parity",
        live_complete == cat_slugs == man_slugs and len(live_complete) > 0,
        f"live={len(live_complete)}, catalog={len(cat_slugs)}, manifest={len(man_slugs)}",
    )

    man_by_slug = {b["slug"]: b for b in manifest["bundles"]}
    duck_mismatches = []
    audit_mismatches = []
    sample_failures = []
    zip_failures = []

    for db in catalog["databases"]:
        slug = db["slug"]
        db_dir = WORKSPACE / slug
        duck_path = sorted(db_dir.glob("*.duckdb"))[0]
        rep = db_dir / "reports"
        audit_path = [rep / fn for fn in ("audit.json", "phase3_audit.json", "phase2_audit.json") if (rep / fn).exists()][0]

        # Live DuckDB parity
        con = duckdb.connect(str(duck_path), read_only=True)
        live_tables = {
            r[0]: int(con.execute(f'SELECT COUNT(*) FROM "{r[0]}"').fetchone()[0])
            for r in con.execute(
                "SELECT table_name FROM information_schema.tables WHERE table_schema='main' AND table_type='BASE TABLE' ORDER BY table_name"
            ).fetchall()
        }
        con.close()
        cat_tables = {t["name"]: t["row_count"] for t in db["base_tables"]}
        if live_tables != cat_tables or sum(live_tables.values()) != db["total_records"]:
            duck_mismatches.append(f"{slug}: live={live_tables} cat={cat_tables}")

        # Live audit parity
        ltot, lpass, lfail = parse_live_audit(db_dir, audit_path)
        if (
            ltot != db["audit"]["total_checks"]
            or lpass != db["audit"]["passed_checks"]
            or lfail != db["audit"]["failed_checks"]
            or lfail != 0
        ):
            audit_mismatches.append(f"{slug}: live=({lpass}/{ltot}, fail={lfail}) cat={db['audit']}")

        # Sample pack verification
        sdir = SAMPLES_DIR / slug
        for fn in EXPECTED_PACK_FILES:
            fp = sdir / fn
            if not fp.exists() or fp.stat().st_size == 0:
                sample_failures.append(f"{slug}: missing/empty {fn}")

        # Verbatim SAMPLE_BUYER_REPORT.md check
        if (sdir / "SAMPLE_BUYER_REPORT.md").exists():
            if sha256_file(sdir / "SAMPLE_BUYER_REPORT.md") != sha256_file(db_dir / "SAMPLE_BUYER_REPORT.md"):
                sample_failures.append(f"{slug}: SAMPLE_BUYER_REPORT.md sha256 mismatch")

        # CSV & Parquet row count + column parity
        csv_path = sdir / "sample_100_rows.csv"
        pq_path = sdir / "sample_100_rows.parquet"
        if csv_path.exists() and pq_path.exists():
            pt = pq.read_table(pq_path)
            with open(csv_path, "r", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)
                csv_header = next(reader)
                csv_rows = sum(1 for _ in reader)
            expected_sample_rows = min(100, live_tables[db["primary_table"]])
            if pt.num_rows != expected_sample_rows or csv_rows != expected_sample_rows or pt.num_rows > 100:
                sample_failures.append(f"{slug}: rows pq={pt.num_rows} csv={csv_rows} expected={expected_sample_rows}")
            if pt.column_names != csv_header:
                sample_failures.append(f"{slug}: column mismatch pq vs csv")

        # Zip verification
        zpath = ZIPS_DIR / f"{slug}_sample_pack.zip"
        if not zpath.exists():
            zip_failures.append(f"{slug}: missing zip")
        else:
            with zipfile.ZipFile(zpath, "r") as zf:
                bad = zf.testzip()
                if bad is not None:
                    zip_failures.append(f"{slug}: corrupt member {bad}")
                names = set(zf.namelist())
                expected_arc = {f"{slug}_sample_pack/{fn}" for fn in EXPECTED_PACK_FILES}
                if names != expected_arc:
                    zip_failures.append(f"{slug}: zip members mismatch")
            actual_sha = sha256_file(zpath)
            actual_bytes = zpath.stat().st_size
            m_entry = man_by_slug.get(slug, {})
            if actual_sha != m_entry.get("zip_sha256") or actual_sha != db["zip"]["zip_sha256"]:
                zip_failures.append(f"{slug}: zip sha256 mismatch")
            if actual_bytes != m_entry.get("zip_bytes") or actual_bytes != db["zip"]["zip_bytes"]:
                zip_failures.append(f"{slug}: zip bytes mismatch")

    record("live_duckdb_row_count_parity", len(duck_mismatches) == 0, f"mismatches={len(duck_mismatches)}")
    record("live_audit_check_count_parity", len(audit_mismatches) == 0, f"mismatches={len(audit_mismatches)}")
    record("all_sample_packs_valid", len(sample_failures) == 0, f"verified={len(catalog['databases'])}, failures={len(sample_failures)}")
    record("all_sample_zips_valid_and_sha256_matched", len(zip_failures) == 0, f"verified={len(catalog['databases'])}, failures={len(zip_failures)}")

    # 4. Summary math parity
    s = catalog["summary"]
    sum_records = sum(d["total_records"] for d in catalog["databases"])
    sum_tables = sum(d["table_count"] for d in catalog["databases"])
    sum_checks = sum(d["audit"]["total_checks"] for d in catalog["databases"])
    sum_passed = sum(d["audit"]["passed_checks"] for d in catalog["databases"])
    math_ok = (
        s["total_databases"] == len(catalog["databases"])
        and s["total_records"] == sum_records
        and s["total_base_tables"] == sum_tables
        and s["total_verification_checks"] == sum_checks
        and s["total_passed_checks"] == sum_passed
        and s["total_sample_zips"] == len(manifest["bundles"])
        and s["overall_pass_rate_pct"] == 100.0
    )
    record(
        "catalog_summary_math_exact",
        math_ok,
        f"dbs={s['total_databases']}, records={sum_records:,}, checks={sum_passed:,}/{sum_checks:,}",
    )

    # 5. index.html inline JS check with node --check + embedded JSON parity
    html = (CATALOG_DIR / "index.html").read_text(encoding="utf-8")
    js_blocks = []
    embedded_ok = False
    for m in re.finditer(r"<script([^>]*)>([\s\S]*?)<\/script>", html, re.I):
        attrs = m.group(1)
        body = m.group(2)
        if 'type="application/json"' in attrs:
            emb = json.loads(body.replace("<\\/", "</"))
            embedded_ok = emb.get("summary") == catalog["summary"]
        else:
            js_blocks.append(body)

    js_errors = []
    for idx, js in enumerate(js_blocks, 1):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as tf:
            tf.write(js)
            tmp_js = tf.name
        try:
            proc = subprocess.run(["node", "--check", tmp_js], capture_output=True, text=True, timeout=30)
            if proc.returncode != 0:
                js_errors.append(f"block#{idx}: {proc.stderr.strip()}")
        finally:
            os.unlink(tmp_js)

    record("index_html_inline_js_node_check", len(js_blocks) >= 1 and len(js_errors) == 0, f"blocks={len(js_blocks)}, errors={js_errors}")
    record("index_html_embedded_json_parity", embedded_ok, f"matches_catalog_summary={embedded_ok}")

    # 6. README parity
    readme = (CATALOG_DIR / "README.md").read_text(encoding="utf-8")
    readme_ok = (
        f"**{s['total_databases']}**" in readme
        and f"**{s['total_records']:,}**" in readme
        and f"**{s['total_passed_checks']:,}/{s['total_verification_checks']:,} PASS" in readme
    )
    record("readme_totals_sync", readme_ok, f"dbs={s['total_databases']}, records={s['total_records']:,}")

    passed_cnt = sum(1 for c in checks if c["passed"])
    total_cnt = len(checks)
    failed_cnt = total_cnt - passed_cnt
    print(f"\n=== VERIFICATION SUMMARY: {passed_cnt}/{total_cnt} PASSED ({100.0 * passed_cnt / total_cnt:.1f}%), {failed_cnt} FAILED ===")

    # Save machine-readable audit report
    (CATALOG_DIR / "catalog_verification.json").write_text(
        json.dumps(
            {
                "total_checks": total_cnt,
                "passed_checks": passed_cnt,
                "failed_checks": failed_cnt,
                "pass_rate_pct": round(100.0 * passed_cnt / total_cnt, 2),
                "status": "PASS" if failed_cnt == 0 else "FAIL",
                "summary": s,
                "checks": checks,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return 0 if failed_cnt == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
