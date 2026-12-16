"""Download the raw data: Eurostat isoc_e_aits (JSON-stat) and the ONS BICS wave 165 workbook."""
from pathlib import Path

import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

SOURCES = {
    # Enterprises using AI technologies, by type of AI technology and size class (NACE Rev. 2.1)
    "eurostat_isoc_e_aits.json": (
        "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_e_aits"
        "?format=JSON&lang=EN"
    ),
    # ONS Business Insights and Conditions Survey, wave 165 (AI questions, 21 Sep - 4 Oct 2026)
    "ons_bics_wave165.xlsx": (
        "https://www.ons.gov.uk/file?uri=/economy/economicoutputandproductivity/output/datasets/"
        "businessinsightsandimpactontheukeconomy/bicswave165/bicswave1652final.xlsx"
    ),
}

for name, url in SOURCES.items():
    r = requests.get(url, timeout=120, headers={"User-Agent": "research-data-fetch"})
    r.raise_for_status()
    (RAW / name).write_bytes(r.content)
    print(f"{name}: {len(r.content):,} bytes")
