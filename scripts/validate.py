#!/usr/bin/env python3
"""Self-check validator for novtau-filament-profiles."""

import csv
import json
import pathlib
import re
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
JSON_PATH = REPO_ROOT / "data" / "novtau-grades.json"
CSV_PATH = REPO_ROOT / "data" / "novtau-grades.csv"

EXPECTED_GRADE_COUNT = 61
REQUIRED_JSON_FIELDS = {
    "slug",
    "family_id",
    "name",
    "series",
    "spec_id",
    "diameter",
    "diameter_mm",
    "diameter_tolerance_mm",
    "net_weight",
    "net_weight_g",
    "spool_type",
    "nozzle_temp",
    "nozzle_temp_min_c",
    "nozzle_temp_max_c",
    "bed_temp",
    "bed_temp_min_c",
    "bed_temp_max_c",
    "drying",
    "drying_temp_min_c",
    "drying_temp_max_c",
    "drying_time_min_h",
    "drying_time_max_h",
    "recommended_print_speed",
    "print_speed_max_mm_s",
    "product_url",
    "tds_pdf_url",
    "tds_doc_id",
    "compliance_tier",
    "stock_colors",
    "compliance_scope",
}

EXPECTED_TDS_COUNT = 61
EXPECTED_STOCK_COLORS = 477
TDS_URL_PREFIX = "https://novtau.com/downloads/novtau-"
TDS_URL_SUFFIX = "-tds-v1.pdf"

# Superseded production figures that must never reappear in published docs.
OBSOLETE_CLAIMS = [
    (r"1,000\s*(?:tonnes?|tons?)", "obsolete 1,000 tonnes capacity claim"),
    (r"120\+\s*(?:production\s*)?lines", "obsolete 120+ production lines claim"),
]

FORBIDDEN_PATTERNS = [
    (r"[A-Za-z]:\\Users\\", "Windows user path"),
    (r"[A-Za-z]:\\Codex\\", "Local workspace path"),
    (r"novtau-web-vis-templates", "Internal repo name"),
    (r"novtau-web-pakfactory-rebuild-v1", "Internal repo name"),
    (r"gh[opsu]_[A-Za-z0-9]{20,}", "GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GitHub fine-grained PAT"),
    (r"sk-[A-Za-z0-9]{20,}", "API secret key"),
]


def fail(msg: str) -> None:
    print(f"[FAIL] {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    if not JSON_PATH.exists() or not CSV_PATH.exists():
        fail("Missing data/novtau-grades.json or data/novtau-grades.csv")

    data = json.loads(JSON_PATH.read_text(encoding="utf-8"))
    grades = data.get("grades")
    if not isinstance(grades, list):
        fail("'grades' must be a list")

    if len(grades) != EXPECTED_GRADE_COUNT or data.get("total_grades") != EXPECTED_GRADE_COUNT:
        fail(f"Expected {EXPECTED_GRADE_COUNT} grades, got len={len(grades)}, total_grades={data.get('total_grades')}")

    seen_slugs: set[str] = set()
    json_by_slug: dict[str, dict] = {}
    for g in grades:
        missing = REQUIRED_JSON_FIELDS - set(g.keys())
        if missing:
            fail(f"Grade {g.get('slug')} missing required fields: {sorted(missing)}")

        slug = g["slug"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            fail(f"Invalid slug format: {slug!r}")
        if slug in seen_slugs:
            fail(f"Duplicate slug: {slug!r}")
        seen_slugs.add(slug)
        json_by_slug[slug] = g

        if g["product_url"] != f"https://novtau.com/filaments/{slug}":
            fail(f"Product URL mismatch for {slug}: {g['product_url']}")

        expected_tds = f"{TDS_URL_PREFIX}{slug}{TDS_URL_SUFFIX}"
        if g["tds_pdf_url"] != expected_tds:
            fail(f"TDS URL mismatch for {slug}: {g['tds_pdf_url']} != {expected_tds}")

        if not isinstance(g["stock_colors"], int) or isinstance(g["stock_colors"], bool) or g["stock_colors"] < 0:
            fail(f"stock_colors must be a non-negative integer for {slug}: {g['stock_colors']!r}")

        if g["compliance_tier"] not in {"pla-tested-reference", "petg-gt106-reference", "batch-coa-on-request"}:
            fail(f"Unknown compliance_tier for {slug}: {g['compliance_tier']!r}")

        if not re.fullmatch(r"TDS-[A-Z0-9-]+-V1", g["tds_doc_id"] or ""):
            fail(f"Unexpected tds_doc_id for {slug}: {g['tds_doc_id']!r}")

        if g["diameter"] != "1.75 mm ± 0.02 mm" or g["diameter_mm"] != 1.75 or g["diameter_tolerance_mm"] != 0.02:
            fail(f"Unexpected diameter spec for {slug}: {g['diameter']}")

        if g["net_weight"] != "1 kg" or g["net_weight_g"] != 1000:
            fail(f"Unexpected net weight for {slug}: {g['net_weight']}")

        if not (150 <= g["nozzle_temp_min_c"] <= g["nozzle_temp_max_c"] <= 350):
            fail(f"Nozzle temp out of sane range for {slug}")

        if not (0 <= g["bed_temp_min_c"] <= g["bed_temp_max_c"] <= 150):
            fail(f"Bed temp out of sane range for {slug}")

        if not (30 <= g["drying_temp_min_c"] <= g["drying_temp_max_c"] <= 130):
            fail(f"Drying temp out of sane range for {slug}")

        if not (1 <= g["drying_time_min_h"] <= g["drying_time_max_h"] <= 24):
            fail(f"Drying time out of sane range for {slug}")

        if g["series"] != "PLA" and "PLA RoHS/REACH/MSDS only" not in g["compliance_scope"]:
            fail(f"Non-PLA grade {slug} missing 'PLA RoHS/REACH/MSDS only' boundary")

        if slug in {"petg-cf", "petg-ht"} and g.get("mechanical_coa_ref"):
            fail(f"Excluded PETG grade {slug} must not reference GT106 COA")

    # Verify 61/61 TDS coverage and the live stock-color total
    tds_ok = sum(1 for g in grades if g["tds_pdf_url"].startswith(TDS_URL_PREFIX) and g["tds_pdf_url"].endswith(TDS_URL_SUFFIX))
    if tds_ok != EXPECTED_TDS_COUNT:
        fail(f"Expected {EXPECTED_TDS_COUNT}/{EXPECTED_TDS_COUNT} TDS URLs, got {tds_ok}/{EXPECTED_TDS_COUNT}")

    stock_total = sum(g["stock_colors"] for g in grades)
    if stock_total != EXPECTED_STOCK_COLORS:
        fail(f"Expected {EXPECTED_STOCK_COLORS} total stock colors, got {stock_total}")
    if data.get("total_stock_colors") != EXPECTED_STOCK_COLORS:
        fail(f"total_stock_colors must be {EXPECTED_STOCK_COLORS}, got {data.get('total_stock_colors')!r}")

    # Verify PETG Basic has GT106 reference
    petg_basic = json_by_slug.get("petg-basic")
    if not petg_basic or petg_basic.get("mechanical_coa_ref") != "GT106":
        fail("petg-basic must carry verified GT106 mechanical COA reference")
    mech = petg_basic.get("mechanical_reference", {})
    if len(mech.get("printed_part_typical_values", [])) != 9 or len(mech.get("virgin_base_resin_astm_reference", [])) != 5:
        fail("petg-basic GT106 COA must have 9 printed-part rows and 5 virgin base resin ASTM rows")

    # Verify compliance section
    comp = data.get("compliance", {})
    if comp.get("scope") != "PLA RoHS/REACH/MSDS only":
        fail("Top-level compliance.scope must be 'PLA RoHS/REACH/MSDS only'")
    if len(comp.get("reports", [])) != 3:
        fail("Expected 3 PLA compliance reports (RoHS, REACH SVHC, MSDS)")

    # Verify CSV parity
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != EXPECTED_GRADE_COUNT:
        fail(f"CSV row count mismatch: expected {EXPECTED_GRADE_COUNT}, got {len(rows)}")

    csv_slugs = [r["slug"] for r in rows]
    if csv_slugs != [g["slug"] for g in grades]:
        fail("CSV slug order/set does not match JSON grades exactly")

    for r in rows:
        g = json_by_slug[r["slug"]]
        for field in ("family_id", "name", "series", "diameter", "net_weight", "spool_type", "nozzle_temp", "bed_temp", "drying", "recommended_print_speed", "product_url", "tds_pdf_url", "tds_doc_id", "compliance_tier"):
            if r[field] != g[field]:
                fail(f"CSV/JSON mismatch for {r['slug']}.{field}: {r[field]!r} != {g[field]!r}")
        if r["stock_colors"] != str(g["stock_colors"]):
            fail(f"CSV/JSON mismatch for {r['slug']}.stock_colors: {r['stock_colors']!r} != {g['stock_colors']!r}")

    # Scan all repository text files for local paths or secrets (excluding this validator's own regex definitions)
    for path in sorted(REPO_ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or path == pathlib.Path(__file__).resolve():
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat, desc in FORBIDDEN_PATTERNS:
            if re.search(pat, content):
                fail(f"Forbidden pattern ({desc}) found in {path.relative_to(REPO_ROOT)}")
        for pat, desc in OBSOLETE_CLAIMS:
            if re.search(pat, content, re.IGNORECASE):
                fail(f"Obsolete claim ({desc}) found in {path.relative_to(REPO_ROOT)}")

    print(
        f"[PASS] Validated {len(grades)}/{EXPECTED_GRADE_COUNT} NOVTAU filament grades across JSON & CSV "
        f"(slug parity 61/61, TDS Rev. 1.0 URLs {tds_ok}/{EXPECTED_TDS_COUNT}, {stock_total} stock colors, "
        f"GT106 COA verified, PLA-only compliance verified, 0 obsolete claims, 0 local paths/secrets)."
    )


if __name__ == "__main__":
    main()
