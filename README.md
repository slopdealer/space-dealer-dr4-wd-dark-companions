# Gaia DR4 white-dwarf astrometric orbits: a census of 685 stars, the fixed primary mass in nss_masses, and candidate massive dark companions (AS-020)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)  
**Date:** 2026-12-07  
**Paper:** https://slopdealer.com/research/papers/as-020/  
**Programme:** https://slopdealer.com/research/programs/astronomy/

> **Correction notice (9 December 2026).** Prior designations are credited for 22 catalogued objects; 8 cross-references to earlier studies are added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `data/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged, and the archived Zenodo record predates this notice.

## Summary of Verified Findings

This open-data reproducibility bundle contains the complete zero-truncation Gaia DR4 all-sky census of **685 unique white dwarfs (920 orbital solutions)** in `gaiadr4.nss_two_body_orbit` (an **18.0x** expansion over the 38 Gaia DR3 white-dwarf orbits analyzed by Nelemans et al. on November 27, 2026, `arXiv:2611.36976`), audited against `gaiadr4.nss_masses`, Montreal/Bedard et al. (2020) photometric DA cooling-track masses `M1_WD(M_G, BP-RP)`, ESA `10"` crowding, IRSA `CatWISE2020` mid-IR photometry (`W1` down to `18.7 mag`), 10,000-draw Monte Carlo mass propagation, and exact gravitational self-lensing geometry anchored to Gaia DR4's official `t_0 = J2017.5` (`BJD_TCB = 2457936.875`) reference epoch (Arenou et al. 2026, `arXiv:2612.04623`).

1. **Complete `18.0x` Expansion & `38/38` Nelemans et al. (2026) DR3-to-DR4 Re-Audit:** `37/38` (`97.4%`) Gaia DR3 white-dwarf orbits survive into Gaia DR4 with `1.5x` to `8.7x` sharper significance (`DR4 2909342818326298112` jumps from `20.6` to `180.0 sigma`; `DR4 332248057157474176` from `67.3` to `143.6 sigma`; `DR4 6421088124566374912` from `41.4` to `120.5 sigma`), while the lone dropout is the `P = 33.65 d`, `0.008 M_sun` `OrbitalTargetedSearch` candidate `DR3 4698424845771339520`. The blind search independently recovers **`Gaia BH21` (`DR4 4967649197068254080`, `10.34-10.98 M_sun`, `70.0 sigma`, `0` neighbors, `G - W1 = +0.434`)** at Rank #1.
2. **Three Systematic White-Dwarf Orbital Traps Exposed:**
   - *Flat `m1 = 0.65 M_sun` in `gaiadr4.nss_masses` (`602/602 = 100.0%`):* Every white dwarf in `gaiadr4.nss_masses` receives a hardcoded `m1 = 0.65 M_sun` and `0/602` `m2` point estimates, ignoring the degenerate WD mass-radius relation. Photometric cooling-track masses shift dark-companion masses by `-0.41` to `+0.49 M_sun`, simultaneously promoting ultra-massive-WD binaries above the `1.40 M_sun` Chandrasekhar limit while demoting bright low-mass/blended WDs (`DR4 2771962413847257728`: `1.25 -> 0.84 M_sun`; `DR4 6421088124566374912`: `1.11 -> 0.82 M_sun`).
   - *Short-Period `OrbitalAlternative` Bias (`24/25 = 96.0%`):* Across all `920` solutions, `28.22%` (`127/450`) of `OrbitalAlternative` rows sit at `P < 30 d` vs `5.18%` (`24/463`) of primary `Orbital` solutions (`OR = 7.19`, Fisher `p = 5.47e-22`), and `24/25` (`96.0%`) apparent `P < 30 d`, `M2 >= 0.80 M_sun` rows are `OrbitalAlternative` solutions.
   - *`CatWISE2020` Mid-IR & Crowding Veto:* Across the top `30` `M2 >= 1.0 M_sun` WD-track systems, ESA `10"` crowding and `CatWISE2020` eliminate `3` crowded/red-IR-excess primary `Orbital` blends (`G - W1 = +2.81` to `+3.74`) and `5` `OrbitalAlternative` rows (including `38`-neighbor bulge star `DR4 4042893294747170560`), leaving **`22` clean dark-remnant `Orbital` binaries (`17` first appearing in Gaia DR4)** with `G - W1 <= +1.29` or `W1 > 17.7` non-detections (`M_W1 > 9.1` to `13.1`).
3. **New Super-Chandrasekhar `WD + NS` & Ultra-Massive Dark-Remnant Candidates:** Led by low-confidence eccentric heavy-companion candidate (first reported in AS-012; orbit below the published reliability cut) **`DR4 6480059498710590208`** (`0` neighbors, `CatWISE2020` undetected `M_W1 > 11.09`, `P = 1,672.2 d`, `e = 0.518`, `M1_phot = 1.23 M_sun` -> **`M2 = 1.94 (+0.52/-0.47) M_sun`, `P(M2 > 1.40) = 88.6%`**), `180 sigma` promoted NS candidate **`DR4 2909342818326298112`** (`M_W1 = 12.70`, `M1_phot = 0.84` -> **`M2 = 1.525 (+0.07/-0.06) M_sun`, `P(M2 > 1.40) = 96.9%` with the photometric mass; the catalogue white-dwarf mass of 0.61 M_sun gives about 1.34 M_sun, and Nelemans et al. 2026 already list this system**), edge-on `SDSS J103912.92+173913.4` (**`DR4 3985781052856829440`**, `M_W1 = 12.00`, `M2 = 1.59-1.86 M_sun`), edge-on eccentric **`DR4 2882030708973014016`** (`M_W1 > 12.13`, `P = 272.3 d`, `e = 0.375`, `M2 = 1.45 M_sun`), plus hot/massive-WD dark binaries `DR4 2514890646742095872` (`20.1 sigma`, `e = 0.350`), `DR4 2858635674218727552` (`19.0 sigma`), `DR4 2548947538376055808` (`31.4 sigma`, `M_W1 > 12.24`, `M2 = 1.33 M_sun`), and `DR4 6432302833928230912` (`13.2 sigma`, `M2 = 1.37-1.45 M_sun`).
4. **Indicative Edge-On Self-Lensing Epochs (2027-2029; timing uncertain by 9 to 290 days, alignment chance at most about 0.7% each):** Because `R_E ~ 37-60 Mm` is `2.8-5.7x` larger than `R_WD`, exact edge-on transits amplify these white dwarfs by **`+1.90` to `+2.64 mag` (`5.8x-11.4x` flux boost)** for `29-64 minutes`. Four clean dark-remnant `Orbital` binaries lie within `< 0.8 sigma` of `i = 90.0 deg`: `DR4 2882030708973014016` (next conjunction ~`2027-02-24`, `+2.64 mag`, `29 min`), `DR4 5577591658986234880` (~`2027-06-03`, `+2.02 mag`, `46 min`), `44.9 sigma` `DR4 3893966162580541184` (`i = 90.25 +/- 1.17 deg`, ~`2028-01-11`, `+2.10 mag`, `52 min`), and `DR4 3985781052856829440` (`i = 88.91 +/- 1.42 deg`, ~`2028-04-08`, `+2.41 mag`, `59 min`).

## Reproducibility

```bash
python verify_dr4_wd_dark_companions_bundle.py
```

Expected output: `SUMMARY: 16/16 CHECKS PASSED`.

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 22 objects with a specific SIMBAD type or at least five references: **22** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. 8 objects presented in this study were also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `data/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `4453059858143432960` | Dark-WD DR4 432960 | GALEX J161239.1+091548 | white dwarf | 13 | Status unchanged. |
| `332248057157474176` | Dark-WD DR4 474176 | Gaia DR3 332248057157474176 | white dwarf | 5 | Status unchanged. |
| `3893966162580541184` | Dark-WD DR4 541184 | SDSS J121755.00+040321.4 | white dwarf | 5 | Status unchanged. |
| `3985781052856829440` | WD+NS DR4 829440 (Promoted) | SDSS J103912.92+173913.4 | white dwarf | 5 | Status unchanged. |
| `5390582185849093248` | Dark-WD DR4 093248 | GALEX J110134.7-401502 | white dwarf | 4 | Status unchanged. |
| `4590223899350200064` | Dark-WD DR4 200064 | GALEX J181519.5+302305 | white dwarf | 4 | Status unchanged. |
| `3539865659716746240` | Dark-WD DR4 746240 | GALEX J113841.8-241423 | white dwarf | 4 | Status unchanged. |
| `1099393086678887680` | Dark-WD DR4 887680 | GALEX J065911.5+623902 | white dwarf | 4 | Status unchanged. |
| `6421088124566374912` | Dark-WD DR4 374912 | GALEX J185807.8-701322 | white dwarf | 3 | Status unchanged. |
| `4967649197068254080` | Gaia BH21 (WD + 10.3 M_sun BH) | GALEX J020835.5-372232 | white dwarf | 3 | Known Object (Independent Recovery). Gaia BH21, announced by the Gaia Collaboration (2026, arXiv:2612.04279). |
| `2882030708973014016` | WD+NS DR4 014016 | Gaia DR3 2882030708973014016 | white dwarf | 3 | Status unchanged. |
| `2909342818326298112` | WD+NS DR4 298112 (Promoted) | GALEX J060042.6-293040 | white dwarf candidate | 3 | Status unchanged. |
| `2514890646742095872` | Dark-WD DR4 095872 | Gaia DR3 2514890646742095872 | white dwarf candidate | 2 | Status unchanged. |
| `2115875643640110208` | Dark-WD DR4 110208 | GALEX J180355.6+444511 | white dwarf candidate | 2 | Status unchanged. |
| `6432302833928230912` | Dark-WD DR4 230912 | Gaia DR3 6432302833928230912 | white dwarf candidate | 2 | Status unchanged. |
| `5577591658986234880` | Dark-WD DR4 234880 | Gaia DR3 5577591658986234880 | white dwarf candidate | 2 | Status unchanged. |
| `2771962413847257728` | Dark-WD DR4 257728 | Gaia DR3 2771962413847257728 | white dwarf candidate | 2 | Status unchanged. |
| `5318560124080300544` | Dark-WD DR4 300544 | Gaia DR3 5318560124080300544 | white dwarf candidate | 2 | Status unchanged. |
| `6680502220800907904` | Dark-WD DR4 907904 | Gaia DR3 6680502220800907904 | white dwarf candidate | 2 | Status unchanged. |
| `2548947538376055808` | Dark-WD DR4 055808 | Gaia DR3 2548947538376055808 | white dwarf candidate | 1 | Status unchanged. |
| `2858635674218727552` | Dark-WD DR4 727552 | Gaia DR3 2858635674218727552 | white dwarf candidate | 1 | Status unchanged. |
| `6480059498710590208` | WD+NS DR4 590208 | Gaia DR3 6480059498710590208 | white dwarf candidate | 1 | Status unchanged. |

Objects also reported in an earlier study of this programme:

- `2514890646742095872`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `2548947538376055808`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `2858635674218727552`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `2882030708973014016`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `332248057157474176`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `3893966162580541184`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `5577591658986234880`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).
- `6480059498710590208`: first reported in AS-012 (https://slopdealer.com/research/papers/as-012/).

## Acknowledgements

This work uses public data from the European Space Agency mission Gaia, processed by the Gaia Data Processing and Analysis Consortium (DPAC); the SIMBAD database and the VizieR catalogue service, operated at CDS, Strasbourg; the Sloan Digital Sky Survey; the GALEX mission. Earlier designations and papers for individual objects are credited in the tables and notes above.
