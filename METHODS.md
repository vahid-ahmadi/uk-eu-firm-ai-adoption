# Methods and sources

All numbers in the post come from two public datasets, downloaded by `scripts/fetch.py` and tidied by `scripts/build.py`. Charts are drawn by `scripts/charts.py`.

## Sources

| | UK | EU |
|---|---|---|
| Survey | ONS Business Insights and Conditions Survey (BICS) | Eurostat, ICT usage and e-commerce in enterprises |
| File | BICS wave 165 dataset (released 8 Oct 2026), sheet "AI Current Usage TS (WTD)" | Table `isoc_e_aits`, "Enterprises using AI technologies, by type of AI technology and size class" (updated 15 Dec 2026) |
| Periods | Roughly quarterly waves (every sixth fortnightly wave), 18 Sep 2023 to 4 Oct 2026 (13 waves) | Annual: 2021, 2023, 2024, 2025, 2026 |
| Fieldwork | Two-week live period per wave | National surveys "usually in the first half of the year"; 2026 surveys were run "in the first months of 2026" (Eurostat) |
| Firms | Private sector, all sizes (0+ employees); this analysis uses 10+ | 10+ employees and self-employed persons |
| Industries (UK) | Excludes agriculture, oil and gas extraction, energy, public administration and defence, public provision of education and health, finance and insurance (ONS QMI). Includes private education, health, arts and other services. | NACE Rev. 2.1 sections C to K, M to O and group 95.1, without the financial sector (finance is voluntary in 2026 and not in the headline). Under NACE Rev. 2.1 lettering this is manufacturing, energy, water, construction, trade, transport, accommodation, publishing and ICT, real estate, professional and administrative services; it excludes finance, education, health, arts and other services. |
| Question | "Which of the following artificial intelligence technologies, if any, does your business currently use?" Six named technologies, "other", "not sure", "does not use". | Eight technologies, each answered yes/no (no "not sure"), e.g. Luxembourg's national questionnaire, question E1. |
| Weighting | Weighted by business count | Weighted to the enterprise population |
| Response | Voluntary; 27.8% (10,756 firms) in wave 153 (March 2026), 25.7% (9,933) in wave 165 | Compulsory or voluntary depending on the country |

## Measures

- **UK share using AI** = 1 − "does not currently use AI" − "not sure". This matches ONS's published headline (for example 30% of all businesses and 38% of 10+ firms in wave 165).
- **UK share leaving out "not sure"** = share using AI ÷ (1 − "not sure"). This is the share among firms that gave a definite answer. It assumes the "not sure" firms use AI at the same rate as the rest, which is unknowable: it is a middle case, not a bound. The bounds are the headline share (no "not sure" firm uses AI) and the headline share plus "not sure" (all do): 44.6% to 67.2% for 250+ in March 2026.
- **EU share** = `isoc_e_aits`, `ai_tech = ANY`, `unit = PC_ENT`, `nace_r2_1 = C10-T951_X_L`.
- **Timing match**: each Eurostat year is compared with the ONS wave fielded in March of that year (waves 105, 129 and 153). EU points are drawn at 1 March in chart 1.
- **UK 50 to 249 employees**: ONS publishes 50–99 and 100–249 separately and not combined. The post reports the range between them; any weighted average lies inside it.
- **UK "10+"**: ONS row "All size bands excluding 0 - 9".

## Key numbers

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| UK 10+, March wave | 13.8 | 20.6 | 32.1 |
| EU-27 10+ | 13.5 | 19.9 | 32.5 |
| UK 250+, March wave | 23.8 | 31.2 | 44.6 |
| UK 250+, leaving out "not sure" | 33.7 | 43.0 | 57.6 |
| UK 250+ answering "not sure" | 29.4 | 27.4 | 22.6 |
| EU-27 250+ | 41.2 | 55.0 | 70.8 |

March 2026 by size (UK, ONS) against EU-27 2026: 10–49: 30.3 vs 28.8; 50–99: 39.3 and 100–249: 42.1 vs 50–249: 46.4; 250+: 44.6 vs 70.8. UK 10+ in wave 165 (21 Sep to 4 Oct 2026): 38.1.

EU-27 2026, 10+, by technology: text mining 20.7, speech recognition 12.1, natural language generation 15.2, pictures/video/audio 18.6, image recognition 6.4, machine learning 7.7, AI-based process automation 9.1, autonomous robots 1.7. UK 10+, March 2026: text generation using LLMs 17.3, visual content creation 13.8, "other" 1.9.

`data/processed/` holds every series used. Small differences from published headlines (for example Eurostat's news release gives 20.0% for 2025; the table gives 19.9%) come from rounding and revisions in the source.

## Sampling error and timing

ONS publishes no confidence intervals for these tables. With about 2,000 firms of 250+ employees responding per wave, a simple-random-sample margin is about ±2 points; for 10+ firms it is probably ±1.5–2 points or more after design effects. Differences under a point between the UK and EU are therefore not meaningful.

The match depends on timing. Against the neighbouring UK waves (10+ firms):

| Year | UK Dec (previous year) | UK Mar | UK Jun | EU-27 |
|---|---|---|---|---|
| 2024 | 11.8 | 13.8 | 14.8 | 13.5 |
| 2025 | 18.2 | 20.6 | 25.1 | 19.9 |
| 2026 | 28.7 | 32.1 | 34.9 | 32.5 |

Firms with 250+ employees are about 3% of EU firms with 10+ (derived from the EU 10–249, 250+ and 10+ shares), so the 10+ average mostly reflects small firms.

## Technology overlap (EU-27, 250+ employees, 2026)

Text mining 52.1, speech recognition 38.7, AI process automation 33.7, natural language generation 48.0, pictures/video/audio 47.0; any AI 70.8; two or more 61.1. So at most 9.7% of large EU firms use exactly one technology, which caps how much a shorter list could lower the count. UK 250+ "other": 2.4% (March 2026).

## Caveats not resolved

1. Industry coverage differs (see table). The published UK tables give industry and size separately, not crossed, so the UK figure cannot be rebuilt on Eurostat's exact coverage.
2. The technology lists differ. Eurostat's list includes text mining, speech recognition and AI process automation; the ONS list does not name them.
3. "Not sure" exists only in the UK survey.
4. Eurostat's 2025 figures under NACE Rev. 2.1 are estimates based on NACE Rev. 2 results (Eurostat news release, 15 Dec 2026).
5. Neither survey measures intensity of use.

## Links

- ONS BICS datasets: https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/businessinsightsandimpactontheukeconomy
- ONS BICS quality and methodology: https://www.ons.gov.uk/economy/economicoutputandproductivity/output/methodologies/businessinsightsandconditionssurveybicsqmi
- Eurostat news release, 15 Dec 2026: https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2
- Eurostat metadata: https://ec.europa.eu/eurostat/cache/metadata/EN/isoc_e_esms.htm
- Eurostat, Use of AI in enterprises: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises
- Example national questionnaire (Luxembourg, STATEC): https://statistiques.public.lu/dam-assets/fr/enquetes/enquetes-entreprises/tic-structurelles-entreprises/EN-questionnaire.pdf
