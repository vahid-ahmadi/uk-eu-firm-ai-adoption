"""Turn the raw downloads into tidy CSVs in data/processed/."""
from itertools import product
from pathlib import Path
import json

import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "data" / "raw", ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)


def eurostat(name: str = "eurostat_isoc_e_aits.json") -> pd.DataFrame:
    d = json.loads((RAW / name).read_text())
    dims = d["id"]
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda kv: kv[1]) for k in dims}
    labels = {k: d["dimension"][k]["category"].get("label", {}) for k in dims}
    sizes = [len(cats[k]) for k in dims]
    rows = []
    for combo in product(*[range(n) for n in sizes]):
        flat = 0
        for i, n in zip(combo, sizes):
            flat = flat * n + i
        v = d["value"].get(str(flat))
        if v is None:
            continue
        rec = {k: cats[k][i][0] for k, i in zip(dims, combo)}
        rec["value"] = v
        rec["flag"] = d.get("status", {}).get(str(flat), "")
        rows.append(rec)
    df = pd.DataFrame(rows)
    df["geo_label"] = df["geo"].map(labels["geo"])
    if "nace_r2_1" in df:
        df["nace_label"] = df["nace_r2_1"].map(labels["nace_r2_1"])
    df = df[(df["unit"] == "PC_ENT")].drop(columns=["freq", "unit"])
    df["year"] = df["time"].astype(int)
    return df.drop(columns="time")


def bics() -> pd.DataFrame:
    wb = openpyxl.load_workbook(RAW / "ons_bics_wave165.xlsx", read_only=True)
    rows = list(wb["AI Current Usage TS (WTD)"].iter_rows(values_only=True))
    hdr = [h for h in rows[5] if h is not None]
    recs = [dict(zip(hdr, r[: len(hdr)])) for r in rows[6:] if r[0]]
    df = pd.DataFrame(recs)
    df = df.rename(columns={
        "Dates": "dates", "Wave": "wave", "Industry/Size Band": "group",
        "Not sure": "not_sure", "Business does not currently use artificial intelligence technologies": "no_use",
        "Text generation using Large Language Models": "llm_text",
    })
    df["group"] = df["group"].str.strip()
    for c in hdr[3:]:
        col = {"Not sure": "not_sure", "Business does not currently use artificial intelligence technologies": "no_use",
               "Text generation using Large Language Models": "llm_text"}.get(c, c)
        df[col] = pd.to_numeric(df[col], errors="coerce")  # "[c]" (suppressed) -> NaN
    df["start"] = pd.to_datetime(df["dates"].str.split(" to ").str[0], format="%d %B %Y")
    # Share using at least one AI technology: not "does not use" and not "not sure" (ONS's own definition).
    df["use"] = 1 - df["no_use"] - df["not_sure"]
    # Share among businesses that gave a definite answer.
    df["use_excl_not_sure"] = df["use"] / (1 - df["not_sure"])
    df["wave_num"] = df["wave"].str.extract(r"(\d+)").astype(int)
    return df


def oecd() -> pd.DataFrame:
    d = pd.read_csv(RAW / "oecd_ict_business_ai.csv", low_memory=False)
    d = d[["REF_AREA", "Reference area", "ACTIVITY", "Economic activity", "SIZE_CLASS", "TIME_PERIOD", "OBS_VALUE"]]
    return d.rename(columns={"REF_AREA": "geo", "Reference area": "geo_label", "ACTIVITY": "activity",
                             "Economic activity": "activity_label", "SIZE_CLASS": "size", "TIME_PERIOD": "year",
                             "OBS_VALUE": "value"})


if __name__ == "__main__":
    eurostat("eurostat_isoc_e_aitn.json").query("ai_tech == 'ANY'").to_csv(OUT / "eurostat_ai_by_industry.csv", index=False)
    oecd().to_csv(OUT / "oecd_ict_business_ai.csv", index=False)
    e = eurostat()
    e.to_csv(OUT / "eurostat_ai_by_tech_size.csv", index=False)
    b = bics()
    b.to_csv(OUT / "bics_ai_current_use.csv", index=False)
    any_ = e[(e.ai_tech == "ANY")]
    print(any_[any_.geo == "EU27_2020"].pivot_table(index="sizeclas", columns="year", values="value"))
    sizes = ["All businesses", "All size bands excluding 0 - 9", "10 - 49", "50 - 99", "100 - 249", "250 +"]
    t = b[b.group.isin(sizes)].pivot_table(index="start", columns="group", values="use")[sizes]
    print((t * 100).round(1))
    t2 = b[b.group.isin(sizes)].pivot_table(index="start", columns="group", values="not_sure")[sizes]
    print("not sure", (t2 * 100).round(1), sep="\n")
