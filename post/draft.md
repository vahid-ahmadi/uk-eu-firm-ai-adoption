# UK and EU firms report similar rates of AI use. The gap widens with firm size.

*Data and code: [github.com/vahid-ahmadi/uk-eu-firm-ai-adoption](https://github.com/vahid-ahmadi/uk-eu-firm-ai-adoption)*

Is the UK behind Europe on AI, or ahead of it? Claims go both ways, usually backed by numbers that measure different things: consumer apps, surveys of executives, or one company's usage data. On 15 December 2026 Eurostat [published its 2026 survey](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20261215-2) of how EU firms use AI. That gives the closest thing we have to a like-for-like answer: two official business surveys, one on each side of the Channel, asking firms a similar question about broadly the same kinds of tool.

Across firms with 10 or more employees, the UK and EU figures have been within a point of each other in each of the last three springs, closer than either survey can measure. The difference is in larger firms: UK firms with 250 or more employees report much less AI use than EU ones, and part of that gap may reflect how the UK survey asks the question.

## Similar, each spring

The Office for National Statistics asks UK businesses which AI technologies they use, as part of its [Business Insights and Conditions Survey](https://www.ons.gov.uk/economy/economicoutputandproductivity/output/datasets/businessinsightsandimpactontheukeconomy) (BICS), roughly every quarter. Eurostat [asks EU firms a similar question](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises) once a year, in surveys run by national statistics offices in the first months of the year. Lining up each Eurostat year with the ONS wave carried out in March gives this:

| Firms with 10+ employees | UK (ONS, March) | EU-27 (Eurostat) |
|---|---|---|
| 2024 | 13.8% | 13.5% |
| 2025 | 20.6% | 19.9%* |
| 2026 | 32.1% | 32.5% |

*\*Eurostat estimate: 2025 figures were converted to the new industry classification used from 2026.*

![UK and EU firm AI use over time](https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/1_uk_eu_over_time.png)

In all three years the two figures differ by less than a point, which is smaller than the sampling error in either survey. The match depends partly on timing: against the December or June UK waves instead, the UK figure runs from 4 points below to 5 points above the EU's. Both series more than doubled between 2024 and 2026. The UK series has kept rising since: 38.1% of UK firms with 10 or more employees used at least one AI technology in late September 2026. Whether EU firms kept pace will only be known when Eurostat's 2027 survey is out.

Among EU countries, the UK's March 2026 figure would sit in the middle: close to Spain (33.0%), Malta (31.9%) and France (31.3%), below Germany (36.9%), and above Italy (29.5%) and Ireland (29.4%). Differences of a point or two between countries in different surveys are not meaningful. Denmark and the Netherlands lead at 58.8%; Romania is lowest at 12.0%.

![UK figure among EU countries](https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/3_uk_among_eu.png)

## The gap widens with firm size

Splitting by firm size tells a different story (March 2026 for the UK, 2026 for the EU):

- **Small firms (10 to 49 employees):** UK 30.3%, EU 28.8%.
- **Medium firms (50 to 249):** UK 39% to 42% (the ONS publishes this as two bands), EU 46.4%.
- **Large firms (250 or more):** UK 44.6%, EU 70.8%, a 26-point gap.

![By firm size](https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/2_by_firm_size.png)

Firms with 250 or more employees are only about 3% of firms with 10 or more, so the overall figures match even though large firms differ by 26 points and medium firms by 4 to 7. The overall figure counts firms, not workers, so it mostly reflects firms with 10 to 49 employees. Weighted by employment, the comparison would look less even; neither source publishes that. The large-firm gap is not new: it was 17 points in 2024 (23.8% against 41.2%) and 24 points in 2025 (31.2% against 55.0%). The ONS publishes no confidence intervals for these figures, but with about 2,000 large firms responding, sampling error is of the order of 2 points, far smaller than the gap.

## The same sectors lead and trail

The ONS publishes AI use by sector only for firms of all sizes, including those with fewer than 10 employees, while Eurostat [publishes it](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_aitn/default/table) for firms with 10 or more. The levels are therefore not comparable: across all sectors, the UK figure is 25.9% for all firm sizes against 32.1% for firms with 10 or more employees. The ordering of sectors can still be compared. In both, information and communication (UK 49%, EU 71% to 79%) and professional, scientific and technical services (40%, 57%) lead, and construction (13%, 23%), transport and storage (8%, 22%) and hospitality (15%, 22%) trail. Across the nine broad sectors that can be matched, the rank correlation between the UK and EU orderings is 0.92; with nine points this is indicative only.

![By sector](https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/6_sectors.png)

The difference between the two series varies by sector, but it cannot be read as a UK gap. For all sectors together, including firms with fewer than 10 employees lowers the UK figure by 6 points (25.9% against 32.1%). The differences in administrative services and retail (5 to 6 points) are about that size. They are larger in manufacturing and construction (10 to 11), transport and real estate (13 to 14), professional services (17) and information and communication (22 to 30). Relative to its EU level, transport stands out: the UK figure is 8% against 22%, and 19% of UK transport firms answered "not sure". The published tables do not show how many micro firms each UK sector has, and the ONS publishes no confidence intervals by sector. A clean comparison would need the ONS to publish sector figures for firms with 10 or more employees.

## How much of the gap is real?

Three differences between the surveys could explain part of it.

**1. "Not sure".** The ONS question lets firms answer "not sure". In March 2026, 23% of UK firms with 250 or more employees did. Eurostat's question asks [yes or no for each technology](https://statistiques.public.lu/dam-assets/fr/enquetes/enquetes-entreprises/tic-structurelles-entreprises/EN-questionnaire.pdf), with no "not sure" option. Someone answering on behalf of a large company may not know what every department uses. If the "not sure" firms use AI at the same rate as firms that gave a definite answer, UK large-firm use would be 57.6% and the gap 13 points. If every one of them uses AI, it would be 67.2% and the gap 4 points. If none does, the gap stays at 26. The same adjustment applies to smaller firms, where fewer answer "not sure" (10% of firms with 10 to 49 employees): it would put UK firms with 10 or more employees at 36.0%, above the EU's 32.5%. "Not sure" cannot explain why the gap has grown, though: the share of large UK firms answering "not sure" fell from 29% in 2024 to 23% in 2026 while the gap widened.

**2. The list of technologies.** Both surveys ask about generating text and images, machine learning for data analysis, image recognition and robotics. Eurostat also asks separately about text mining, speech recognition and AI-based workflow automation. Among EU firms with 250 or more employees, 52.1% use text mining, 38.7% speech recognition and 33.7% workflow automation. The ONS list has no separate item for these; firms would have to tick "other", which 2.4% of large UK firms did. The effect is limited, though: 61.1% of large EU firms use two or more AI technologies, so at most about 10% could be counted only because of an item the ONS list lacks.

**3. Industries.** Eurostat's headline covers manufacturing, energy and water, construction, trade, transport, hospitality, information and communication, real estate, professional and administrative services. It leaves out finance, education, health, arts and other services. BICS covers private-sector firms in education, health and the arts, and leaves out finance and energy. The UK sectors that Eurostat misses pull in both directions: in March 2026, among UK businesses of all sizes, 37.8% in education used AI but only 11.7% in health and social work. The published UK tables do not allow the UK figure to be rebuilt on Eurostat's exact coverage by firm size.

Two more differences matter. Response to BICS is [voluntary](https://www.ons.gov.uk/economy/economicoutputandproductivity/output/methodologies/businessinsightsandconditionssurveybicsqmi), and only about a quarter to three in ten firms reply, so non-response could bias the UK figures in either direction. And the two surveys are weighted differently: BICS so that each business counts equally across the UK business population, Eurostat to each country's enterprise population.

## Beyond Europe

Comparing the UK with large economies outside the EU is harder. The [OECD compiles AI figures](https://data-explorer.oecd.org/) for firms with 10 or more employees from national surveys in some non-European countries, on definitions intended to match Eurostat's, but most are one to five years old and national questions vary: Korea 32.9% (2024; the Korean series jumps from 3% in 2021 to 28% in 2022, which suggests a change of definition), Brazil 17.5% (2025), Japan 9.2% (2023), Canada 8.3% (2023) and the US 5.7% (2021). Türkiye, which runs Eurostat's survey, reports 13.9% for 2026. The UK does not appear in the OECD's AI figures.

National statistics offices publish newer figures, each with its own question. The [US Census Bureau found](https://census.gov/library/stories/2026/05/ai-use-businesses.html) 19.8% of employer businesses had used AI in any business function in the two weeks to 3 May 2026, and, over December 2025 to May 2026, 37% of those with 250 or more employees. [Statistics Canada found](https://www150.statcan.gc.ca/n1/daily-quotidien/260527/dq260527a-eng.htm) 19.2% of employer businesses had used AI to produce goods or deliver services in the previous 12 months (April to May 2026). The [Australian Bureau of Statistics found](https://www.abs.gov.au/media-centre/media-releases/business-adoption-artificial-intelligence-accelerates-2024-25) around 12% of employing businesses used AI in 2024–25, and around 35% of those with 200 or more employees. These surveys include firms with fewer than 10 employees, so the nearer UK figure is the one for all firm sizes: 25.9% in March 2026 and 28.9% in June. The questions and reference periods still differ (two weeks in the US, 12 months in Canada), so these are not a ranking.

![Official figures outside the EU](https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/4_beyond_europe_official.png)

One survey asks the same question across countries. Economists at the Bank of England, the Federal Reserve Bank of Atlanta, Stanford and other institutions [asked senior executives](https://www.firm-data-ai.com/) in seven countries (all G20 members) which AI technologies their firms use, with a list of technologies close to the ONS survey's. In May to July 2026, the reported share using at least one was 95% in the US, 88% in the UK, 82% in Canada, 78% in Germany, 68% in Australia, 64% in Mexico and 56% in South Africa. Executive panels report far higher use than official surveys: the UK panel gives 88%, weighted by employment, against 35% of firms with 10 or more employees and 49% of firms with 250 or more in the ONS survey in June 2026. The panels are also weighted differently. Among the four panels weighted by employment, the UK (88%) is below the US (95%) and above Germany (78%) and Mexico (64%). The Canadian, Australian and South African figures count each firm equally and cannot be ranked against these. The panels are not representative samples of each country's firms, and the South African figure rests on 101 responses. The US figure on the dashboard is also well above the one in the [authors' paper](https://www.nber.org/papers/w34836) for the previous wave (93.5% against 78%), which I could not reconcile.

![Executive survey across seven countries](https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/5_executive_survey_g20.png)

For Mexico, South Africa, China, India, Indonesia, Saudi Arabia, Argentina and Russia I found no official figure on firms' AI use that could be compared.

## What the data can and cannot say

First, the official data do not show UK firms as a whole behind EU firms on the share using any AI: among firms with 10 or more employees the two figures have been within a point of each other each spring since 2024. That average counts firms, so it mostly reflects those with 10 to 49 employees. Second, UK medium and large firms report less AI use than their EU counterparts, under any assumption about the "not sure" answers (a gap of 4 to 26 points for large firms). How much of that gap reflects survey design and how much reflects behaviour cannot be settled with the published data. A closer comparison would need the UK survey to ask about Eurostat's eight technologies without a "not sure" option, or either office to publish results on matched definitions and industries.

Outside Europe, official figures are either older or measured differently. A survey of executives that asks the same question in seven countries puts the UK below the US and above Germany and Mexico among the four panels weighted the same way, but executive panels report far higher use than official surveys and are not representative samples.

Neither survey says how much firms use AI, only whether they use it at all. A firm where one person drafts emails with a chatbot counts the same as one that has rebuilt its operations around AI.

---

*Methods, sources and every number: [METHODS.md](https://github.com/vahid-ahmadi/uk-eu-firm-ai-adoption/blob/main/METHODS.md). UK: ONS BICS wave 165 time series, "AI Current Usage"; share using AI = 1 − "does not use" − "not sure". EU: Eurostat table isoc_e_aits, any AI technology, released 15 December 2026.*
