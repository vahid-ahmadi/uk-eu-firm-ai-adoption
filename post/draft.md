# British and EU firms are using AI at the same rate. The gap is in big firms.

*Draft, 16 December 2026. Data and code: [github.com/vahid-ahmadi/uk-eu-firm-ai-adoption](https://github.com/vahid-ahmadi/uk-eu-firm-ai-adoption)*

Is Britain behind Europe on AI, or ahead of it? You can find both claims, usually backed by numbers that measure different things: consumer apps, surveys of executives, or one company's usage data. Yesterday Eurostat published its 2026 survey of how EU firms use AI. That gives the closest thing we have to a like-for-like answer: two official business surveys, one on each side of the Channel, asking firms the same basic question about the same kinds of tool.

The answer is that, across firms with 10 or more employees, the UK and the EU are level. They have been level for three years. The difference is among large firms, where UK businesses report much less AI use, and part of that gap looks like a quirk of how the UK survey asks the question.

## Level, year after year

The Office for National Statistics asks UK businesses which AI technologies they use as part of its Business Insights and Conditions Survey (BICS). Eurostat asks EU firms the same question, once a year, in a survey run by national statistics offices in the first months of the year. Lining up each Eurostat year with the ONS wave carried out in March gives this:

| Firms with 10+ employees | UK (ONS, March) | EU-27 (Eurostat) |
|---|---|---|
| 2024 | 13.8% | 13.5% |
| 2025 | 20.6% | 19.9% |
| 2026 | 32.1% | 32.5% |

![UK and EU firm AI use over time](../charts/1_uk_eu_over_time.png)

Three years, three readings within a point of each other, and both more than doubling between 2024 and 2026. The UK series has kept rising since: 38.1% of UK firms with 10 or more staff used at least one AI technology in late September 2026. We will only know whether EU firms kept pace when Eurostat's 2027 survey is published.

Among EU countries, the UK's March 2026 figure would sit in the middle: just below Spain (33.0%) and Germany (36.9%), just above France (31.3%), Italy (29.5%) and Ireland (29.4%). Denmark and the Netherlands lead at 58.8%. Romania is lowest at 12.0%.

![UK among EU countries](../charts/3_uk_among_eu.png)

## The gap is in large firms

Splitting by firm size tells a different story.

- **Small firms (10 to 49 employees):** UK 30.3%, EU 28.8%. Level, with the UK slightly ahead.
- **Medium firms (50 to 249):** UK 39% to 42% (the ONS publishes this as two bands), EU 46.4%.
- **Large firms (250 or more):** UK 44.6%, EU 70.8%. A 26-point gap.

![By firm size](../charts/2_by_firm_size.png)

Because small firms far outnumber large ones, the overall figures match even though large firms differ a lot. The large-firm gap is not new: it was 17 points in 2024 (23.8% against 41.2%) and 24 points in 2025 (31.2% against 55.0%).

## How much of the gap is real?

Three differences between the surveys could explain part of it.

**1. "Not sure".** The ONS question lets firms answer "not sure". In March 2026, 23% of UK firms with 250 or more employees did. Eurostat's model question asks yes or no for each technology, with no "not sure" option. A person answering a survey on behalf of a large company may not know what every department uses. If the "not sure" firms are left out and the share is taken among firms that gave a definite answer, UK large-firm use rises from 44.6% to 57.6%. That narrows the gap from 26 points to 13. It does not close it, and nobody knows how the "not sure" firms would have answered.

**2. The list of technologies.** Both surveys ask about generating text and images, machine learning for data analysis, image recognition and robotics. Eurostat also asks separately about text mining, speech recognition and AI-based workflow automation. These are often built into the enterprise software that large firms run. In the EU, text mining alone is used by 20.7% of firms with 10+ staff, and speech recognition by 12.1%. The ONS list has no separate item for them; firms would have to tick "other", which only 1.9% did. A narrower list will tend to undercount large firms most.

**3. Industries.** Eurostat's headline covers manufacturing, construction, trade, transport, hospitality, information and communication, real estate, professional and administrative services. It leaves out finance, education, health, arts and other services. BICS covers private-sector firms in education, health and the arts, and leaves out finance and energy. The UK sectors that Eurostat misses pull in both directions: in March 2026, 37.8% of UK education businesses used AI, but only 11.7% in health and social work. The published UK tables do not let me rebuild the UK figure on Eurostat's exact coverage by size.

There are other differences too. Response to BICS is voluntary (about a quarter of firms surveyed reply), and the two surveys are weighted in different ways.

## What this means

Two things can be said with some confidence. First, the claim that British firms in general lag European ones on AI is not supported by the official data: across firms with 10 or more employees the two have moved together for three years. Second, the UK's large firms report less AI use than EU large firms, by a margin that survives leaving out the "not sure" answers, but the size of that gap depends on survey design as much as on behaviour. The most useful single fix would be for the ONS to publish a version of its AI question that mirrors Eurostat's eight-item list, or for both to publish a comparison on matched definitions.

Neither survey says how much firms use AI, only whether they use it at all. A firm where one person drafts emails with a chatbot counts the same as one that has rebuilt its operations around AI. On that question, both surveys are silent.

---

*Methods, sources and all numbers: [METHODS.md](../METHODS.md). UK figures: ONS BICS wave 165 time series, "AI Current Usage", weighted by count; share using AI = 1 − "does not use" − "not sure". EU figures: Eurostat table isoc_e_aits, any AI technology, released 15 December 2026.*
