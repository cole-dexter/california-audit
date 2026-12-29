# Wave 22: provider payment comparison correction (2026-12-26)

The original six growth multiples divided CY2024 **by Provider** totals by CY2023 sums of visible **by Provider and Service** rows. This was a scope mismatch, not a change to the underlying CY2024 values. The corrected calculation matches both calendar years on NPI and the actual Medicare payment field, `Tot_Mdcr_Pymt_Amt`, not an allowed or standardized payment field.

| Wave 22 ID | 2023 provider total (USD) | 2024 provider total (USD) | 2024 / 2023 |
|---|---:|---:|---:|
| w22-cms-01 | 4,304,239.24 | 22,612,938.04 | 5.25 |
| w22-cms-02 | 6,882,789.76 | 20,534,191.69 | 2.98 |
| w22-cms-03 | 9,011,148.28 | 16,857,998.52 | 1.87 |
| w22-cms-04 | 68,688.59 | 12,884,793.01 | 187.58 |
| w22-cms-05 | 21,308.77 | 12,088,521.35 | 567.30 |
| w22-cms-06 | 1,836,768.52 | 3,869,179.81 | 2.11 |

Primary source: [CMS by Provider API documentation](https://data.cms.gov/provider-summary-by-type-of-service/medicare-physician-other-practitioners/medicare-physician-other-practitioners-by-provider/api-docs), CY2023 version `8ba584c6-a43a-4b0b-a35a-eb9a59e3a571`, CY2024 version `4d0b2df0-1e99-4db7-a574-a571d99217f1`. Query each version at `https://data.cms.gov/data-api/v1/dataset/{version}/data` with `filter[Rndrng_NPI]={npi}` and `column=Rndrng_NPI,Tot_Mdcr_Pymt_Amt`. All 12 requests returned exactly one matching row on December 26; selected response fields and individual query URLs are saved in the CMS input fixture. Both years are provider-level data; first provider's NPI was enumerated in March 2023, so full calendar exposure is not necessarily comparable.

The 2023 visible-service sums, 2024 category amounts and provider-minus-visible gaps are preserved separately. The [CMS methodology](https://data.cms.gov/sites/default/files/2025-04/MUP_PHY_RY25_202350312_Methodology_508.pdf) describes beneficiary-count suppression and service-level aggregation. A difference between full provider payment and published service rows does not identify the omitted procedure, nor does it establish improper payment. An absent visible code is not zero underlying payment. Visible-to-visible category ratios are not full category growth. The 2026 lookup of affiliations is context only, not a historical billing relationship. No allegation of unlawful conduct.

## IRS EO BMF clarification

Rechecked the [California EO BMF](https://www.irs.gov/pub/irs-soi/eo_ca.csv) December 26: Scott Valley Indian Community (EIN 853218128) STATUS 01, SUBSECTION 03, TAX_PERIOD 202512, FILING_REQ_CD 01, REVENUE_AMT 6556984; Del Norte Senior Center (942321066) STATUS 01, SUBSECTION 03, TAX_PERIOD 202506, FILING_REQ_CD 01, REVENUE_AMT 2396597. The [IRS data dictionary](https://www.irs.gov/pub/irs-soi/eo-info.pdf) defines TAX_PERIOD as the latest return's tax period and code 01 as the filing requirement of Form 990 or 990-EZ. These fields do not verify the specific form or filing date. No inference of non-filing or earlier California delinquency is made from missing digitized returns or a current state status.

The original 2024 totals, case IDs, non-additive accounting, other Wave 22 findings and existing case counts are unchanged.
