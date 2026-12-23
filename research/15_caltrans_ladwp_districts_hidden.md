# Dossier 15: Under-Reported California Infrastructure Bid-Rigging, Municipal Utility Collusion, Broadband Overruns & Special District Scandals (2000–2026)

**As-of Date:** December 23, 2026  
**Structured Data:** `research/15_caltrans_ladwp_districts_hidden.json`  
**Scope:** 6 deduplicated audit cases (`new_cases[]`) + 4 court-verified federal felony corruption cases (`new_corruption_cases[]`) backed by 33 verified primary sources (DOJ USAO-CDCA, DOJ Antitrust Division / USAO-EDCA, SEC, California Supreme Court, California State Auditor, LAO, CDT, CalMatters, LA Times, Courthouse News, LAist). Zero overlap with existing `audit-dataset.json` records.

---

## Executive Summary Table

| Case ID | Case Title | Taxonomy | Era | Primary Dollar Scope | Key Oversight Body |
| --- | --- | --- | --- | --- | --- |
| `ladwp-billing-collusive-lawsuit-bribery` | LADWP Billing System Meltdown, Collusive \$67M Settlement & Federal Bribery Ring | `confirmed_fraud` | 2018–2026 | \$67.0M settlement (\$117.5M+ combined exposure incl. \$30M Aventador, \$6.03M PLG, \$10M+ Ardent/\$17M SCPPA, \$2.5M sanctions) | DOJ USAO-CDCA / FBI / CA Supreme Court / State Bar |
| `caltrans-federal-bid-rigging-bribery-conspiracy` | Caltrans Highway Maintenance & Repair Federal Bid-Rigging & Bribery Conspiracy | `confirmed_fraud` | 2018–2026 | \$8.0M+ rigged contracts (\$984,699.53 verified bribes & restitution; \$15M plea cap) | DOJ Antitrust Division / Procurement Collusion Strike Force / USAO-EDCA |
| `ca-middle-mile-broadband-cost-escalation` | California Middle-Mile Broadband Initiative (MMBI) Cost Escalation & Scope Cut | `cost_overruns` | 2018–2026 | \$3.25B → \$3.873B funded → \$5.373B projected (+65.3%; cut 10,513 → ~8,209 mi) | LAO (Report 4867) / CDT / Legislature |
| `caltrans-sr710-surplus-homes-mismanagement` | Caltrans SR-710 Corridor Surplus Homes Mismanagement & Delayed Disposal | `unverified_spending` | 2010–2017 | \$22.0M foregone rent + \$22.5M repair spend (\$279M portfolio across ~460 properties) | CA State Auditor (`2011-120` & `2026-133`) |
| `westlands-water-district-sec-enron-accounting-fraud` | Westlands Water District SEC "Enron Accounting" Municipal Bond Fraud Order | `confirmed_fraud` | 2010–2017 | \$77.0M 2012 bond issue (\$195K SEC civil penalties: \$125K district, \$50K GM, \$20K Asst. GM) | U.S. SEC (`2016-43` / `33-10053`) |
| `ocpa-cca-governance-procurement-audit` | Orange County Power Authority (OCPA) Noncompetitive Contracting & \$1B+ Oversight Gap | `unverified_spending` | 2018–2026 | \$5.66M+ direct exposure (\$1.8M contracts, \$1.96M CPUC fine, \$3.4M miss; \$36.4M FY21–22 spend overseeing \$1B+ PPAs) | CA State Auditor (`2022-120`) / CPUC / OC Grand Jury |

---

## 1. LADWP \$67M+ Billing Meltdown & Federal Collusive-Lawsuit Bribery Ring (2013–2024)

* **Case ID:** `ladwp-billing-collusive-lawsuit-bribery` | **Corruption IDs:** `CA-CORR-13`, `CA-CORR-14`, `CA-CORR-15`
* **Core Facts:** Following LADWP's September 2013 launch of a defective PricewaterhouseCoopers (PwC) customer billing system that overcharged hundreds of thousands of Los Angeles ratepayers, City Special Counsel **Paul O. Paradis** simultaneously represented Los Angeles against PwC while secretly representing ratepayer **Antwon Jones**. Paradis drafted a sham class-action complaint (*Jones v. City of Los Angeles*, filed April 1, 2015) fronted by Ohio attorney Jack Landskroner and local counsel Michael Libman to settle all ratepayer claims on city-favorable terms without adversarial discovery for **\$67 million**—producing \$13M–\$19M in plaintiffs' fees and a concealed **\$2.175 million kickback** routed to Paradis through shell companies.
* **Procurement Bribery & Extortion Cover-Up:** Paradis bribed LADWP General Manager **David H. Wright** with a promised \$1 million/year CEO job, a luxury Mercedes, and a \$600K–\$1.2M sign-on bonus to push a **\$30 million no-bid contract** for Paradis's company, Aventador Utility Services LLC (on top of \$6.03M in prior no-bid Paradis Law Group contracts), relying on a May 2017 "Independent Monitor" report ghostwritten by Paradis. LADWP cybersecurity chief **David F. Alexander** rigged a **\$17 million** Southern California Public Power Authority (SCPPA) bid for Paradis's firm and lied to the FBI. In late 2017, LA City Attorney Civil Litigation Chief **Thomas H. Peters** threatened to fire co-counsel Paul Kiesel unless Kiesel paid an **\$800,000** extortion demand to a former employee threatening to expose the collusive lawsuit.
* **Federal Convictions & Civil Sanctions:**
  * **David H. Wright:** Guilty plea Jan 25, 2022 (bribery); sentenced Apr 25, 2022 to **72 months (6 years)** federal prison + \$75,000 fine.
  * **David F. Alexander:** Guilty plea Feb 8, 2022 (false statements to FBI); sentenced June 7, 2022 to **48 months (4 years)** federal prison + \$50,000 fine.
  * **Thomas H. Peters:** Guilty plea Apr 5, 2022 (aiding & abetting extortion); sentenced May 9, 2023 to **9 months home detention**, 3 years probation, and \$50,000 fine.
  * **Paul O. Paradis:** Guilty plea Jan 28, 2022 (bribery); sentenced Nov 7, 2023 to **33 months** federal prison.
  * **Civil Fallout:** Los Angeles dismissed *City v. PwC* with prejudice in Sept 2019; on August 22, 2024, the California Supreme Court (*City of Los Angeles v. PricewaterhouseCoopers, LLP*, S277211) unanimously affirmed **\$2.5 million** in discovery sanctions against the City. Courts also upheld **\$1.65 million** in fee forfeiture against Michael Libman (Dec 2023), and California State Bar disciplinary cases against attorneys tied to the scandal remained active into November 2026.
* **Reforms:** LADWP appointed its first independent Inspector General (Sergio Perez) in April 2022, though Jan 2024 LA Times disclosures of private commissioner-vendor calls underscored ongoing governance risks.

---

## 2. Caltrans Federal Bid-Rigging & Bribery Conspiracy (2015–2023)

* **Case ID:** `caltrans-federal-bid-rigging-bribery-conspiracy` | **Corruption ID:** `CA-CORR-16`
* **Core Facts:** Prosecuted by the DOJ Antitrust Division (San Francisco Office) and the Procurement Collusion Strike Force in Sacramento (EDCA), Caltrans District 4 Senior Transportation Engineer and Contract Manager **Choon Foo "Keith" Yong** conspired from February 2015 through December 2019 with Sanger contractor **Bill R. Miller** (BRM Construction) and contractor **William D. Opp** to rig bids on **\$8 million+** in state highway maintenance-facility and bridge toll-building repair contracts (plus \$600,000 in additional District 1 contracts rigged by Miller).
* **Mechanism & Bribe Spreadsheet:** Yong leaked competing bids and steered contracts while Opp formed a sham competing construction company nominally headed by his wife (and Miller recruited his cousin) to submit intentionally high cover bids. Yong kept a personal spreadsheet tracking **\$984,699.53** in bribes—including cash envelopes (\$40,100 and \$37,300 single drops), over \$130,000 in home remodeling by Miller's crew, cases of wine, and furniture.
* **Federal Convictions (April 2023):** All three pleaded guilty to Sherman Act bid-rigging (`15 U.S.C. § 1`) and federal-program bribery (`18 U.S.C. § 666`):
  * **Bill R. Miller:** 78 months prison + \$984,699.53 restitution (Apr 17, 2023).
  * **Choon Foo "Keith" Yong:** 49 months prison + \$984,699.53 restitution (Apr 24, 2023).
  * **William D. Opp:** 45 months prison + \$797,940.73 joint-and-several restitution (Apr 24, 2023).

---

## 3. California Middle-Mile Broadband Initiative (MMBI) Cost Escalation & Scope Cut (2021–2026)

* **Case ID:** `ca-middle-mile-broadband-cost-escalation`
* **Cost & Scope Trajectory:** Enacted under SB 156 (July 2021) at **\$3.25 billion** (ARP funds) for a ~10,000-mile open-access fiber network by December 31, 2026. Subsequent appropriations (SB 189 \$550M GF + SB 104 \$73M IIJA) raised funding to **\$3.873 billion**. In January 2024, Governor Newsom proposed an additional **\$1.50 billion General Fund** (\$250M FY24–25 + \$1.25B FY25–26) to reach **\$5.373 billion** (+65.3% / +\$2.123B over SB 156) for 10,513 miles.
* **Oversight & Scope Cut:** LAO Report 4867 (Feb 28, 2024) recommended rejecting the \$1.5B augmentation due to missing standalone Caltrans construction cost data and \$1.5B in unencumbered/unexpended prior broadband General Fund. After the 2024–25 budget omitted the \$1.5B expansion, CDT trimmed the funded buildout from 10,513 miles to **~8,209 miles** (~22% cut), shifting heavily toward commercial leases (CVIN \$715M, Lumen, Boldyn) and joint builds (Arcadian \$487M). CalMatters (Oct 2023) documented low-income communities temporarily pushed into an unfunded "Phase 2."
* **2026 Status:** Per CDT's June 2026 Broadband for All Update (as of May 2026), only **423 miles** were operational/ready to connect (3,381 miles fiber completed, 1,617 in construction, 2,787 still in preconstruction), with permitting delays pushing full completion past December 2026.

---

## 4. Caltrans SR-710 Corridor Surplus Homes Mismanagement (2000–2026)

* **Case ID:** `caltrans-sr710-surplus-homes-mismanagement`
* **CSA 2011-120 Findings (Aug 16, 2012):** Across ~460 parcels valued at \$279M in El Sereno, Pasadena, and South Pasadena (acquired since 1954 for the canceled SR-710 extension), Caltrans forewent **~\$22.0 million** in rental revenue (July 2007–Dec 2011) by charging 345 tenants an average 57% of outdated market rents—including 15 state employees receiving untaxed below-market housing (an unconstitutional gift of public funds)—and failed to verify annual income for 58 affordable-rent tenants (\$940K/yr). Caltrans spent **\$22.5 million** on repairs vs. \$12.8 million net rent (2008–2011), could not justify 18 of 30 sampled repair projects, and transferred \$4.7M/yr to DGS for >10 years without an interagency agreement—where DGS paid related-party small businesses 35% markups on Home Depot retail goods.
* **2019–2026 Aftermath & Second Audit:** Despite SB 7 (2019), SB 381 (2021), and SB 959 (2022), ~100 homes remained vacant into 2024–2026, tenants sued Caltrans in 2025 over unauthorized pricing formulas, and JLAC approved a second California State Auditor investigation (**Audit 2026-133**) on March 24, 2026.

---

## 5. Westlands Water District SEC "Enron Accounting" Municipal Bond Fraud Order (2010–2016)

* **Case ID:** `westlands-water-district-sec-enron-accounting-fraud`
* **SEC Enforcement Order (`SEC 2016-43` / `33-10053`, March 9, 2016):** Facing 2010 drought revenue shortfalls that threatened its 1.25 bond debt-service coverage covenant, California's largest agricultural water district reclassified reserve accounts as revenue rather than raising rates on its grower-board customers—transactions General Manager **Thomas W. Birmingham** called "a little Enron accounting." Westlands omitted these adjustments in its **\$77 million** 2012 municipal bond offering, masking a true 2010 coverage ratio of **0.11**.
* **Outcome:** Westlands paid **\$125,000** (only the second municipal issuer and first water district fined by the SEC), Birmingham paid **\$50,000**, and former Assistant GM **Louie David Ciapponi** paid **\$20,000** under Section 17(a)(2) cease-and-desist orders (without admitting or denying findings). Moody's placed ~\$200M in regional water bonds on negative credit watch.

---

## 6. Orange County Power Authority (OCPA) Governance & Procurement Audit (2020–2024)

* **Case ID:** `ocpa-cca-governance-procurement-audit`
* **CSA 2022-120 Findings (Feb 28, 2023):** Audited under JLAC Rule 17 following a June 2022 OC Grand Jury report, OCPA repeatedly violated its own contracting rules through noncompetitive awards and serial amendments across **\$1.8 million** in marketing and financial contracts, committed ratepayers to **\$1 billion+** in power purchase agreements without hiring a Power Resources Director (11 of 20 staff positions vacant), missed FY21–22 net income projections by **\$3.4 million**, and saw residential participation fall to 77% (vs. 95% projected). Separately, CPUC fined OCPA **\$1.96 million** for failing to procure adequate summer resource-adequacy power, and Orange County withdrew in December 2022.
* **Reforms:** OCPA fired CEO Brian Probolsky in April 2023 (\$450,000 severance), General Counsel Ryan Baron resigned, and the Board adopted CSA-verified procurement, PPA transparency (Policy #22), and rate-change (Policy #23) reforms.
