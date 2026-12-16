# UK and EU firms' AI use

Compares the share of UK firms using AI (ONS Business Insights and Conditions Survey) with the share of EU firms (Eurostat, ICT usage in enterprises), 2023–2026, with sector detail and a look at large economies outside the EU.

Main finding: across firms with 10 or more employees, the UK and EU-27 are level (March 2026: UK 32.1%, EU 32.5%), and have been for three years. UK firms with 250+ employees report much less AI use than EU ones (44.6% vs 70.8%); part of that gap reflects differences between the surveys.

- `post/draft.md`: the write-up
- `METHODS.md`: sources, definitions, every number
- `site/`: newsletter-style page with Substack copy buttons, built by `scripts/site.py`
- `charts/`: six charts (over time, by size, UK among EU, beyond Europe, executive survey across seven countries, sectors)
- `data/raw/`: downloaded source files; `data/processed/`: tidy CSVs

## Reproduce

```bash
uv run python scripts/fetch.py   # download Eurostat isoc_e_aits and ONS BICS wave 165
uv run python scripts/build.py   # tidy CSVs into data/processed/
uv run python scripts/charts.py  # draw charts/
```

Data: ONS (Open Government Licence v3.0) and Eurostat (reuse permitted with acknowledgement). Code: MIT.
