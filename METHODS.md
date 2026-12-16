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

## Sectors

UK: ONS BICS wave 153 (16–29 March 2026), industry rows, all firm sizes (0+ employees); ONS does not publish industry by size. EU: Eurostat `isoc_e_aitn`, firms with 10+ employees, 2026, NACE Rev. 2.1. Matching: manufacturing C=C; construction F=F; wholesale and retail G=G; transport H=H; accommodation and food I=I; information and communication (ONS, SIC 2007 J) = Eurostat J and K under NACE Rev. 2.1, shown as the range between them; real estate (SIC L) = Rev. 2.1 M; professional, scientific and technical (SIC M) = Rev. 2.1 N; administrative and support (SIC N) = Rev. 2.1 O. Rank correlation of the nine sectors (EU midpoint for ICT): 0.92. Table: `data/processed/sector_comparison.csv`. G is not exact: NACE Rev. 2.1 moves repair of motor vehicles out of G, while the ONS SIC 2007 row includes it. Some activities also moved between sections in Rev. 2.1, so matches are approximate at the margins. Rank correlation with n=9 is indicative only (about 0.82 without the top two sectors).

## Beyond Europe

- OECD ICT Access and Usage by Businesses, indicator G14_B (businesses using AI), firms with 10+ employees, latest year per country: Korea 32.9 (2024), Brazil 17.5 (2025), Japan 9.2 (2023), Canada 8.3 (2023), Australia 3.4 (2022), US 5.7 (2021). No UK. The Korean series jumps from 2.7 (2021) to 28.0 (2022), a likely definition change. For the US, Canada and Australia the text and chart use the newer national-survey figures instead of these OECD values. `data/processed/oecd_ict_business_ai.csv`.
- Türkiye: Eurostat `isoc_e_aits`, 13.9 (2026).
- National surveys (`data/national_surveys.csv`, each checked against the source page): US Census BTOS 19.8% of employer businesses, any business function, past two weeks to 3 May 2026; 37% of firms with 250+ employees (Dec 2025–May 2026). Statistics Canada CSBC 19.2% of employer businesses, AI to produce goods or deliver services in the past 12 months, collected 1 April–6 May 2026. ABS Business Characteristics Survey around 12% of employing businesses in 2024–25; around 35% of businesses with 200+ persons employed.
- Executive survey (`data/executive_survey.csv`, taken from the "Firm Data on AI" dashboard data, wave May–July 2026, file `data/raw/firm_data_ai_current_adoption.js`): US 94.9 (n=1,012), UK 87.9 (1,964), Canada 81.9 (872), Germany 77.9 (2,303), Australia 68.4 (908), Mexico 63.7 (1,719), South Africa 56.4 (101). US, UK, Germany and Mexico are employment-weighted; Canada, Australia and South Africa equal-weighted. The paper's February 2026 version (Atlanta Fed WP 2026-3) reports shares (basis unclear) for Nov 2025–Jan 2026 of US 78, UK 71, Germany 65, Australia 59; the dashboard gives higher US values for the same wave (93.5), so the two use different weighting for the US. Technology list close to the ONS BICS question: the May–July 2026 wave replaces 'text generation using LLMs' with 'generative AI' and merges robotics and autonomous vehicles. UK any-AI rose from 71.3 to 87.9 between waves, so the two waves are not strictly comparable. Panels are not representative samples; South Africa has 101 responses.

## Links

- ONS BICS datasets: https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/businessinsightsandimpactontheukeconomy
- ONS BICS quality and methodology: https://www.ons.gov.uk/economy/economicoutputandproductivity/output/methodologies/businessinsightsandconditionssurveybicsqmi
- Eurostat news release, 15 Dec 2026: https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2
- Eurostat metadata: https://ec.europa.eu/eurostat/cache/metadata/EN/isoc_e_esms.htm
- Eurostat, Use of AI in enterprises: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises
- Census BTOS AI story (May 2026): https://census.gov/library/stories/2026/05/ai-use-businesses.html
- Statistics Canada, The Daily, 27 May 2026: https://www150.statcan.gc.ca/n1/daily-quotidien/260527/dq260527a-eng.htm
- ABS, business adoption of AI 2024–25: https://www.abs.gov.au/media-centre/media-releases/business-adoption-artificial-intelligence-accelerates-2024-25
- Firm Data on AI dashboard: https://www.firm-data-ai.com/ ; NBER WP 34836: https://www.nber.org/papers/w34836
- OECD ICT Access and Usage by Businesses (SDMX): https://sdmx.oecd.org/public/rest/data/OECD.STI.DEP,DSD_ICT_B@DF_BUSINESSES,1.1/.A.G14_B.PT_ENT...
- Example national questionnaire (Luxembourg, STATEC): https://statistiques.public.lu/dam-assets/fr/enquetes/enquetes-entreprises/tic-structurelles-entreprises/EN-questionnaire.pdf
