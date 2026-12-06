"""Standalone zero-dependency verification suite for AS-020:
Complete Day-4 Gaia DR4 All-Sky White-Dwarf Orbital Census (685 Stars, 920 Solutions),
Flat m1 = 0.65 M_sun Audit, Cooling-Track M1_WD Re-Weighting, CatWISE2020 Darkness Veto,
and Edge-On Gravitational Self-Lensing Predictions.

Uses Python standard library ONLY (no third-party packages required).
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
FIGS = ROOT / "figures"

FORBIDDEN_SUBSTRINGS = [
    "\u2014", "AstroCore", "AstroGuard", "GPUceratops", "Shovel", "Cast 2",
    "C:\\Users\\", "H:\\Projects\\", "H:/Projects/",
]


def load_csv(name: str) -> list[dict[str, str]]:
    with (DATA / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def fval(row: dict[str, str], key: str) -> float:
    s = (row.get(key) or "").strip()
    if not s or s.lower() == "nan":
        return float("nan")
    return float(s)


def check(results: list[tuple[str, bool, str]], name: str, cond: bool, detail: str) -> None:
    results.append((name, bool(cond), detail))


def main() -> int:
    results: list[tuple[str, bool, str]] = []

    # 1. Core files & PNG headers
    req_files = [
        DATA / "as020_summary.json",
        DATA / "dr4_wd_685_nss_complete_census.csv",
        DATA / "dr4_wd_920_solution_audit.csv",
        DATA / "dr4_wd_nelemans38_dr3_vs_dr4.csv",
        DATA / "dr4_wd_top30_sed_mc_autopsy.csv",
        DATA / "dr4_wd_edge_on_self_lensing_ephemerides.csv",
        FIGS / "fig1_as020_wd_cmd_and_m1_reweighting.png",
        FIGS / "fig2_as020_catwise_darkness_and_self_lensing.png",
        ROOT / "SHA256SUMS.txt",
        ROOT / "README.md",
        ROOT / "CITATION.cff",
        ROOT / "LICENSE",
    ]
    missing = [str(p.relative_to(ROOT)) for p in req_files if not p.exists()]
    png_ok = all((FIGS / fn).read_bytes()[:8] == b"\x89PNG\r\n\x1a\n" for fn in [
        "fig1_as020_wd_cmd_and_m1_reweighting.png",
        "fig2_as020_catwise_darkness_and_self_lensing.png",
    ])
    check(results, "01_bundle_files_and_png_headers", (not missing) and png_ok, f"missing={len(missing)}, png_ok={png_ok}")

    # 2. SHA-256 manifest integrity
    sha_lines = [ln.strip() for ln in (ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines() if ln.strip()]
    sha_bad = []
    for ln in sha_lines:
        expected, rel = ln.split(None, 1)
        target = ROOT / rel.strip()
        if not target.exists() or hashlib.sha256(target.read_bytes()).hexdigest() != expected:
            sha_bad.append(rel)
    check(results, "02_sha256_manifest_integrity", len(sha_lines) >= 10 and not sha_bad, f"verified={len(sha_lines)}, bad={len(sha_bad)}")

    # 3. Public editorial hygiene
    hygiene_hits = []
    for p in [ROOT / "README.md", ROOT / "CITATION.cff", DATA / "as020_summary.json"]:
        txt = p.read_text(encoding="utf-8")
        for bad in FORBIDDEN_SUBSTRINGS:
            if bad in txt:
                hygiene_hits.append(f"{p.name}:{bad}")
    check(results, "03_public_editorial_hygiene", not hygiene_hits, f"hits={hygiene_hits}")

    summary = json.loads((DATA / "as020_summary.json").read_text(encoding="utf-8"))
    c685 = load_csv("dr4_wd_685_nss_complete_census.csv")
    sol920 = load_csv("dr4_wd_920_solution_audit.csv")
    n38 = load_csv("dr4_wd_nelemans38_dr3_vs_dr4.csv")
    top30 = load_csv("dr4_wd_top30_sed_mc_autopsy.csv")
    lens7 = load_csv("dr4_wd_edge_on_self_lensing_ephemerides.csv")

    # 4. Complete 685 unique WD stars & 920 solutions (18.0x over DR3's 38)
    tot_sol = sum(int(r["n_rows"]) for r in sol920)
    check(
        results, "04_complete_685_wd_920_solutions",
        len(c685) == 685 and tot_sol == 920 and abs(len(c685) / 38.0 - 18.03) < 0.05,
        f"unique_wds={len(c685)}, total_solutions={tot_sol}, expansion={len(c685)/38.0:.2f}x",
    )

    # 5. Flat m1 = 0.65 M_sun hardcoded in 100% (602/602) of gaiadr4.nss_masses WD rows
    m1_vals = [fval(r, "m1_nss_masses") for r in c685 if not math.isnan(fval(r, "m1_nss_masses"))]
    n_065 = sum(1 for x in m1_vals if abs(x - 0.65) < 1e-4)
    check(
        results, "05_nss_masses_602_flat_065_trap",
        len(m1_vals) == 602 and n_065 == 602 and summary["traps_audited"]["nss_masses_m2_populated_count"] == 0,
        f"m1==0.65: {n_065}/{len(m1_vals)} (100.0%), m2_populated=0",
    )

    # 6. Short-period P < 30 d OrbitalAlternative false-massive trap (28.2% vs 5.2%, 24/25 = 96%)
    by_st = {r["solution_type"]: r for r in sol920}
    n_alt_p30 = int(by_st["OrbitalAlternative"]["n_p_lt_30d"])
    n_orb_p30 = int(by_st["Orbital"]["n_p_lt_30d"])
    n_alt_hi = int(by_st["OrbitalAlternative"]["n_p_lt_30d_m2_ge_080"])
    n_orb_hi = int(by_st["Orbital"]["n_p_lt_30d_m2_ge_080"])
    check(
        results, "06_short_period_orbital_alternative_trap",
        n_alt_p30 == 127 and n_orb_p30 == 24 and n_alt_hi == 24 and n_orb_hi == 1
        and summary["traps_audited"]["p_lt_30d_fisher_p"] < 1e-20,
        f"P<30d: Alt {n_alt_p30}/450 (28.2%) vs Orb {n_orb_p30}/463 (5.2%); M2>=0.80 P<30d: Alt={n_alt_hi}/25 (96%)",
    )

    # 7. Nelemans+2026 (38 DR3 WDs) re-audit: 37/38 recovered, 1 OrbitalTargetedSearch dropped
    rec37 = [r for r in n38 if (r.get("solution_type") or "").strip()]
    drp = [r for r in n38 if not (r.get("solution_type") or "").strip()]
    check(
        results, "07_nelemans2026_37of38_dr4_recovery",
        len(n38) == 38 and len(rec37) == 37 and len(drp) == 1 and drp[0]["source_id"] == "4698424845771339520",
        f"recovered={len(rec37)}/38, dropped={drp[0]['source_id']}",
    )

    # 8. Blind recovery of Gaia BH21 (4967649197068254080) at Rank #1
    bh21 = [r for r in top30 if r["source_id"] == "4967649197068254080"]
    check(
        results, "08_gaia_bh21_rank1_blind_recovery",
        len(bh21) == 1 and top30[0]["source_id"] == "4967649197068254080"
        and fval(bh21[0], "m2_dark_ast") > 10.5 and fval(bh21[0], "m2_dark_photm1") > 10.0
        and fval(bh21[0], "nb10_cnt") == 0 and fval(bh21[0], "g_minus_w1") < 0.5,
        f"BH21: M2={fval(bh21[0],'m2_dark_photm1'):.2f}-{fval(bh21[0],'m2_dark_ast'):.2f} M_sun, sig={fval(bh21[0],'significance'):.1f}, G-W1={fval(bh21[0],'g_minus_w1'):+.3f}",
    )

    # 9. Top 30 multi-archive & CatWISE2020 separation (22 clean dark Orbital, 3 vetoed red-IR, 5 Alt)
    c22 = [r for r in top30 if r["vet_class"] == "CLEAN_DARK_ORBITAL"]
    v3 = [r for r in top30 if r["vet_class"] == "VETO_CROWDED_OR_RED_IR"]
    a5 = [r for r in top30 if r["vet_class"] == "ORBITAL_ALTERNATIVE"]
    v3_gw1 = [fval(r, "g_minus_w1") for r in v3]
    c22_gw1 = [fval(r, "g_minus_w1") for r in c22 if not math.isnan(fval(r, "g_minus_w1"))]
    check(
        results, "09_catwise_darkness_veto_22_clean_3_red_ir",
        len(top30) == 30 and len(c22) == 22 and len(v3) == 3 and len(a5) == 5
        and min(v3_gw1) > 2.80 and max(c22_gw1) < 1.35,
        f"clean={len(c22)} (max G-W1={max(c22_gw1):+.2f}), vetoed_red_IR={len(v3)} (min G-W1={min(v3_gw1):+.2f}), Alt={len(a5)}",
    )

    # 10. 17 brand-new Day-4 Gaia DR4 clean dark-remnant Orbital binaries
    new17 = [r for r in c22 if r["is_known_prior"].lower() == "false"]
    check(
        results, "10_17_brand_new_dr4_dark_wd_binaries",
        len(new17) == 17,
        f"brand_new_in_dr4={len(new17)}/22 clean dark Orbital binaries",
    )

    # 11. Brand-new super-Chandrasekhar heavy-NS candidate DR4 6480059498710590208 (M2 = 1.94 M_sun, P>1.40 = 88.6%)
    r6480 = [r for r in c22 if r["source_id"] == "6480059498710590208"][0]
    check(
        results, "11_new_heavy_ns_candidate_6480059498710590208",
        fval(r6480, "nb10_cnt") == 0 and math.isnan(fval(r6480, "cw_w1"))
        and fval(r6480, "m1_wd_phot") > 1.20 and fval(r6480, "m2_dark_photm1") > 1.90
        and fval(r6480, "m2_ph_p16") > 1.45 and fval(r6480, "p_gt14_ph") > 0.85 and fval(r6480, "eccentricity") > 0.50,
        f"6480: M1={fval(r6480,'m1_wd_phot'):.3f} -> M2={fval(r6480,'m2_dark_photm1'):.3f} (p16={fval(r6480,'m2_ph_p16'):.3f}), e={fval(r6480,'eccentricity'):.3f}, P(>1.40)={fval(r6480,'p_gt14_ph'):.3f}",
    )

    # 12. Nelemans+2026 #1 DR4 2909342818326298112 promoted above Chandrasekhar at 180 sigma (P>1.40 = 96.9%)
    r2909 = [r for r in c22 if r["source_id"] == "2909342818326298112"][0]
    check(
        results, "12_promoted_180sigma_ns_2909342818326298112",
        fval(r2909, "significance") > 179.0 and fval(r2909, "m2_dark_photm1") > 1.50
        and fval(r2909, "m2_ph_p16") > 1.45 and fval(r2909, "p_gt14_ph") > 0.96 and fval(r2909, "M_W1") > 12.5,
        f"2909: sig={fval(r2909,'significance'):.1f}, M2={fval(r2909,'m2_dark_photm1'):.3f} (p16={fval(r2909,'m2_ph_p16'):.3f}), P(>1.40)={fval(r2909,'p_gt14_ph'):.3f}, M_W1={fval(r2909,'M_W1'):.2f}",
    )

    # 13. SDSS J1039+1739 (3985781052856829440) edge-on 88.9 deg + CatWISE M_W1 = 12.00 darkness check
    r3985 = [r for r in c22 if r["source_id"] == "3985781052856829440"][0]
    check(
        results, "13_sdss_j1039_edge_on_darkness_check",
        fval(r3985, "nb10_cnt") == 0 and abs(fval(r3985, "inclination") - 88.91) < 0.05
        and fval(r3985, "m2_dark_ast") > 1.85 and fval(r3985, "m2_dark_photm1") > 1.55 and fval(r3985, "M_W1") >= 12.0,
        f"3985: i={fval(r3985,'inclination'):.2f} deg, M2={fval(r3985,'m2_dark_photm1'):.2f}-{fval(r3985,'m2_dark_ast'):.2f} M_sun, M_W1={fval(r3985,'M_W1'):.2f}",
    )

    # 14. Demotion proof: bright low-mass/blended WDs drop sharply under photometric M1 (e.g. 2771 & 6421)
    r2771 = [r for r in c22 if r["source_id"] == "2771962413847257728"][0]
    r6421 = [r for r in c22 if r["source_id"] == "6421088124566374912"][0]
    check(
        results, "14_low_mass_wd_demotion_proof",
        fval(r2771, "m2_dark_ast") > 1.24 and fval(r2771, "m2_dark_photm1") < 0.85
        and fval(r6421, "m2_dark_ast") > 1.11 and fval(r6421, "m2_dark_photm1") < 0.85,
        f"2771: {fval(r2771,'m2_dark_ast'):.2f}->{fval(r2771,'m2_dark_photm1'):.2f}; 6421: {fval(r6421,'m2_dark_ast'):.2f}->{fval(r6421,'m2_dark_photm1'):.2f}",
    )

    # 15. Seven clean edge-on self-lensing targets, 4 within 1 sigma of 90.0 deg, peak brightening +1.9 to +2.64 mag
    within1 = [r for r in lens7 if fval(r, "sigma_from_90") <= 1.0]
    dmags = [fval(r, "dmag_peak") for r in lens7]
    check(
        results, "15_edge_on_self_lensing_ephemerides",
        len(lens7) == 7 and len(within1) == 4 and min(dmags) >= 1.90 and max(dmags) <= 2.70
        and summary["self_lensing"]["ref_epoch_jd"] == 2457936.875,
        f"edge_on={len(lens7)}, <=1sigma_90={len(within1)}, dmag={min(dmags):.2f}-{max(dmags):.2f} mag, ref=J2017.5",
    )

    # 16. Imminent 2027-2028 edge-on targets (2882030708973014016 & 3893966162580541184)
    by_l = {r["source_id"]: r for r in lens7}
    l2882 = by_l["2882030708973014016"]
    l3893 = by_l["3893966162580541184"]
    check(
        results, "16_imminent_2027_2028_self_lensing_targets",
        l2882["next_conj_utc"].startswith("2027-02") and fval(l2882, "dmag_peak") > 2.60
        and l3893["next_conj_utc"].startswith("2028-01") and fval(l3893, "sigma_from_90") < 0.25,
        f"2882: next {l2882['next_conj_utc']} (+{fval(l2882,'dmag_peak'):.2f} mag); 3893: i-90={fval(l3893,'sigma_from_90'):.2f}s, next {l3893['next_conj_utc']}",
    )

    passed = sum(1 for _, ok, _ in results if ok)
    for name, ok, detail in results:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"\nSUMMARY: {passed}/{len(results)} CHECKS PASSED")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
