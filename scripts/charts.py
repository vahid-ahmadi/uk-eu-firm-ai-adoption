"""Draw the three charts for the post into charts/."""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P, OUT = ROOT / "data" / "processed", ROOT / "charts"
OUT.mkdir(exist_ok=True)

UK, EU = "#257de0", "#f47230"  # validated categorical slots 1 and 2
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11,
    "axes.edgecolor": INK2, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.axisbelow": True, "figure.dpi": 100, "savefig.dpi": 200,
})
SOURCE = "Sources: ONS Business Insights and Conditions Survey (wave 165 time series); Eurostat isoc_e_aits (15 Dec 2026)."

b = pd.read_csv(P / "bics_ai_current_use.csv", parse_dates=["start"])
e = pd.read_csv(P / "eurostat_ai_by_tech_size.csv")
e_any = e[e.ai_tech == "ANY"]


def title(fig, t, sub):
    fig.text(0.01, 0.97, t, fontsize=15, fontweight="bold", color=INK, va="top")
    fig.text(0.01, 0.905, sub, fontsize=11, color=INK2, va="top")


def foot(fig, extra=""):
    fig.text(0.01, 0.015, (extra + "\n" if extra else "") + SOURCE, fontsize=8, color=INK2, va="bottom")


# 1. Firms with 10+ employees over time
uk = b[b.group == "All size bands excluding 0 - 9"].sort_values("start")
eu = e_any[(e_any.geo == "EU27_2020") & (e_any.sizeclas == "GE10") & (e_any.year >= 2024)]
fig, ax = plt.subplots(figsize=(8, 5.2))
fig.subplots_adjust(top=0.80, bottom=0.20, left=0.08, right=0.84)
ax.fill_between(uk.start, uk.use * 100, uk.use_excl_not_sure * 100, color=UK, alpha=0.12, linewidth=0)
ax.plot(uk.start, uk.use * 100, color=UK, lw=2, marker="o", ms=4)
eu_x = pd.to_datetime(eu.year.astype(str) + "-03-01")
ax.plot(eu_x, eu.value, color=EU, lw=0.8, alpha=0.5)
ax.plot(eu_x, eu.value, color=EU, lw=0, marker="D", ms=6.5, mec="white", mew=1.2, zorder=4)
for x, v in zip(eu_x, eu.value):
    ax.annotate(f"EU {v:.1f}%", (x, v), xytext=(-8, 8), textcoords="offset points", ha="right", color=INK, fontsize=9)
for d in ["2024-03-18", "2025-03-17", "2026-03-16"]:
    r = uk[uk.start == d].iloc[0]
    ax.annotate(f"UK {r.use*100:.1f}%", (r.start, r.use * 100), xytext=(8, -14), textcoords="offset points", color=INK, fontsize=9)
last = uk.iloc[-1]
ax.text(last.start + pd.Timedelta(days=20), last.use * 100, f"UK (ONS)\n{last.use*100:.1f}%", color=INK, fontsize=10, va="center")
ax.text(last.start + pd.Timedelta(days=20), last.use_excl_not_sure * 100 + 1, "UK if 'not sure'\nfirms are left out", color=INK2, fontsize=8.5, va="center")
ax.text(eu_x.iloc[0] - pd.Timedelta(days=60), eu.value.iloc[0] + 6, "EU-27 (Eurostat)", color=INK, fontsize=10, va="center", ha="center")
ax.set_ylim(0, 50); ax.set_xlim(pd.Timestamp("2023-07-01"), pd.Timestamp("2027-03-01")); ax.set_ylabel("% of firms using at least one AI technology")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y")); ax.xaxis.set_major_locator(mdates.YearLocator())
title(fig, "UK and EU firms report similar AI use each spring",
      "Firms with 10 or more employees. The March UK figure is within a point of the EU's in 2024, 2025 and 2026.")
foot(fig, "EU points are placed in March: Eurostat's survey runs in the first months of each year. UK line: roughly quarterly ONS waves;\n"
          "shaded band: UK share if firms answering 'not sure' use AI at the same rate as the rest. Industry coverage and questions differ (see methods).\n"
          "2025 EU figure is a Eurostat estimate on the new industry classification. Differences under ~2 points are within sampling error.")
fig.savefig(OUT / "1_uk_eu_over_time.png"); plt.close(fig)

# 2. By firm size, early 2026
w = b[b.wave_num == 153].set_index("group")
eu26 = e_any[(e_any.geo == "EU27_2020") & (e_any.year == 2026)].set_index("sizeclas").value
rows = [("10–49 employees", w.loc["10 - 49", "use"] * 100, None, w.loc["10 - 49", "use_excl_not_sure"] * 100, eu26["10-49"]),
        ("50–249 employees", w.loc["50 - 99", "use"] * 100, w.loc["100 - 249", "use"] * 100,
         (w.loc["50 - 99", "use_excl_not_sure"] * 100, w.loc["100 - 249", "use_excl_not_sure"] * 100), eu26["50-249"]),
        ("250+ employees", w.loc["250 +", "use"] * 100, None, w.loc["250 +", "use_excl_not_sure"] * 100, eu26["GE250"])]
fig, ax = plt.subplots(figsize=(8, 4.6))
fig.subplots_adjust(top=0.76, bottom=0.25, left=0.20, right=0.97)
for i, (lab, u_lo, u_hi, u_ns, ev) in enumerate(rows):
    y = len(rows) - 1 - i
    u_top = u_hi if u_hi is not None else u_lo
    ax.plot([u_lo, ev], [y, y], color=GRID, lw=6, solid_capstyle="round", zorder=1)
    if u_hi is not None:
        ax.plot([u_lo, u_hi], [y, y], color=UK, lw=3, zorder=2)
    ax.scatter([u_lo] + ([u_hi] if u_hi else []), [y] * (2 if u_hi else 1), s=90, color=UK, edgecolor="white", linewidth=1.5, zorder=3)
    ns = list(u_ns) if isinstance(u_ns, tuple) else [u_ns]
    ax.scatter(ns, [y] * len(ns), s=70, facecolor="white", edgecolor=UK, linewidth=1.8, zorder=3)
    ax.scatter([ev], [y], s=90, marker="D", color=EU, edgecolor="white", linewidth=1.5, zorder=3)
    uk_lab = f"{u_lo:.0f}–{u_hi:.0f}%" if u_hi else f"{u_lo:.0f}%"
    ax.text((u_lo + u_top) / 2, y - 0.30, f"UK {uk_lab}", ha="center", va="top", color=INK, fontsize=9)
    ax.text(ev, y + 0.22, f"EU {ev:.0f}%", ha="center", va="bottom", color=INK, fontsize=9)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1])
ax.set_xlim(15, 80); ax.set_ylim(-0.7, len(rows) - 0.35); ax.grid(axis="y", visible=False)
ax.set_xlabel("% of firms using at least one AI technology")
ax.scatter([], [], s=70, color=UK, label="UK, March 2026 (ONS)")
ax.scatter([], [], s=60, facecolor="white", edgecolor=UK, linewidth=1.8, label="UK if 'not sure' left out")
ax.scatter([], [], s=70, marker="D", color=EU, label="EU-27, 2026 (Eurostat)")
ax.legend(loc="upper left", bbox_to_anchor=(-0.02, 1.13), ncol=3, frameon=False, fontsize=9, handletextpad=0.3)
title(fig, "The gap widens with firm size", "Small firms are similar; UK firms with 50+ employees report less AI use than EU ones, most of all at 250+.")
foot(fig, "UK 50–249 is shown as the range between the ONS 50–99 and 100–249 bands (the published tables do not combine them).\n"
          "Hollow: UK share if 'not sure' firms use AI at the same rate as the rest. 23% of UK firms with 250+ employees answered 'not sure';\n"
          "Eurostat's question is yes/no. EU 50–249 diamond overlaps the UK 50–99 hollow marker.")
fig.savefig(OUT / "2_by_firm_size.png"); plt.close(fig)

# 3. UK among EU countries, early 2026
c = e_any[(e_any.year == 2026) & (e_any.sizeclas == "GE10")]
eu27 = ["BE","BG","CZ","DK","DE","EE","IE","EL","ES","FR","HR","IT","CY","LV","LT","LU","HU","MT","NL","AT","PL","PT","RO","SI","SK","FI","SE"]
c = c[c.geo.isin(eu27 + ["EU27_2020"])][["geo", "geo_label", "value"]].copy()
c.loc[c.geo == "EU27_2020", "geo_label"] = "EU-27"
c = pd.concat([c, pd.DataFrame([{"geo": "UK", "geo_label": "United Kingdom (Mar 2026)", "value": w.loc["All size bands excluding 0 - 9", "use"] * 100}])])
c = c.sort_values("value")
fig, ax = plt.subplots(figsize=(8, 8.6))
fig.subplots_adjust(top=0.89, bottom=0.11, left=0.30, right=0.95)
cols = [UK if g == "UK" else (EU if g == "EU27_2020" else "#c9c9c9") for g in c.geo]
ax.barh(c.geo_label, c.value, color=cols, height=0.72)
for y, (v, g) in enumerate(zip(c.value, c.geo)):
    ax.text(v + 0.6, y, f"{v:.1f}", va="center", fontsize=8.5, color=INK, fontweight="bold" if g in ("UK", "EU27_2020") else "normal")
for t in ax.get_yticklabels():
    if t.get_text().startswith(("United Kingdom", "EU-27")):
        t.set_fontweight("bold"); t.set_color(INK)
ax.grid(axis="y", visible=False); ax.set_xlim(0, 65); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% of firms (10+ employees) using at least one AI technology")
fig.text(0.01, 0.975, "The UK figure would sit in the middle of the EU range", fontsize=15, fontweight="bold", color=INK, va="top")
fig.text(0.01, 0.945, "UK (ONS, March 2026) 32.1%; EU-27 average 32.5%. Different surveys: gaps of a point or two are not meaningful.", fontsize=11, color=INK2, va="top")
foot(fig, "EU countries: 2026 survey (first months of the year). UK: ONS wave 153, 16–29 March 2026. Questions and coverage differ (see methods).")
fig.savefig(OUT / "3_uk_among_eu.png"); plt.close(fig)
print("charts written")

# 4. Official statistics beyond the EU (latest available, different surveys)
o = pd.read_csv(P / "oecd_ict_business_ai.csv")
o10 = o[(o.activity == "_T") & (o["size"] == "S_GE10")].dropna(subset=["value"])
latest = o10.sort_values("year").groupby("geo").tail(1).set_index("geo")
nat = pd.read_csv(ROOT / "data" / "national_surveys.csv")
tr = e_any[(e_any.geo == "TR") & (e_any.sizeclas == "GE10")].sort_values("year").iloc[-1]
yr = lambda g: str(int(latest.loc[g, "year"]))
rows4 = [
    ("EU-27", f"{eu26['GE10']:.1f}%  (2026)", eu26["GE10"], "eurostat"),
    ("Türkiye", f"{tr.value:.1f}%  ({int(tr.year)})", tr.value, "eurostat"),
    ("UK, 10+ employees", f"{w.loc['All size bands excluding 0 - 9', 'use'] * 100:.1f}%  (Mar 2026)", w.loc["All size bands excluding 0 - 9", "use"] * 100, "uk"),
    ("Korea", f"{latest.loc['KOR', 'value']:.1f}%  ({yr('KOR')}; series break 2022)", latest.loc["KOR", "value"], "oecd"),
    ("Brazil", f"{latest.loc['BRA', 'value']:.1f}%  ({yr('BRA')})", latest.loc["BRA", "value"], "oecd"),
    ("Japan", f"{latest.loc['JPN', 'value']:.1f}%  ({yr('JPN')})", latest.loc["JPN", "value"], "oecd"),
    ("UK, all sizes", f"{w.loc['All businesses', 'use'] * 100:.1f}%  (Mar 2026)" if "All businesses" in w.index else "25.9%  (Mar 2026)", w.loc["All businesses", "use"] * 100 if "All businesses" in w.index else 25.9, "uk_all"),
    ("United States", f"{nat.loc[nat.country == 'United States', 'value'].iloc[0]:.1f}%  (May 2026)", nat.loc[nat.country == "United States", "value"].iloc[0], "national"),
    ("Canada", f"{nat.loc[nat.country == 'Canada', 'value'].iloc[0]:.1f}%  (Apr–May 2026)", nat.loc[nat.country == "Canada", "value"].iloc[0], "national"),
    ("Australia", "about 12%  (2024–25)", nat.loc[nat.country == "Australia", "value"].iloc[0], "national"),
]
STY = {"eurostat": ("D", EU, EU), "oecd": ("^", "white", EU), "uk": ("o", UK, UK), "uk_all": ("o", "white", UK), "national": ("s", "#8a8a8a", "#8a8a8a")}
fig, ax = plt.subplots(figsize=(8, 6.2))
fig.subplots_adjust(top=0.72, bottom=0.22, left=0.24, right=0.95)
for i, (lab, txt, v, kind) in enumerate(rows4):
    y = len(rows4) - 1 - i
    m, fc, ec = STY[kind]
    ax.plot([0, v], [y, y], color=GRID, lw=1.2, zorder=1)
    ax.scatter([v], [y], s=80, marker=m, facecolor=fc, edgecolor=ec, linewidth=1.6, zorder=3)
    ax.text(v + 1, y, txt, va="center", fontsize=9, color=INK)
ax.set_yticks(range(len(rows4))); ax.set_yticklabels([r[0] for r in rows4][::-1])
ax.axhline(3.5, color=GRID, lw=0.8); ax.axhline(6.5, color=GRID, lw=0.8)
ax.set_xlim(0, 50); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% of firms using AI (definitions differ by survey)")
for kind, lab in [("eurostat", "Eurostat survey, 10+ employees"), ("oecd", "National survey compiled by OECD, 10+ employees"),
                  ("uk", "UK, ONS, 10+ employees"), ("uk_all", "UK, ONS, all firm sizes"), ("national", "National survey, all employer firms")]:
    m, fc, ec = STY[kind]
    ax.scatter([], [], marker=m, facecolor=fc, edgecolor=ec, linewidth=1.6, label=lab)
ax.legend(loc="upper left", bbox_to_anchor=(-0.32, 1.25), ncol=2, frameon=False, fontsize=8.5, handletextpad=0.3, columnspacing=1)
title(fig, "Official figures outside the EU are older or measured differently",
      "Latest official share of firms using AI, by country. Not a ranking: years, firm coverage and questions differ.")
fig.text(0.01, 0.015,
         "US: Census BTOS, any business function, past two weeks. Canada: Statistics Canada CSBC, to produce goods or deliver services, past 12 months.\n"
         "Australia: ABS Business Characteristics Survey, all employing businesses. Korea, Brazil, Japan: OECD ICT Access and Usage by Businesses,\n"
         "latest year available; the Korean series jumps from 3% (2021) to 28% (2022). Türkiye and EU-27: Eurostat isoc_e_aits. UK: ONS BICS wave 153.\n"
         "The US, Canadian and Australian surveys include firms with fewer than 10 employees; the nearer UK figure for them is the all-sizes one.", fontsize=8, color=INK2, va="bottom")
fig.savefig(OUT / "4_beyond_europe_official.png"); plt.close(fig)

# 5. Executive survey, seven countries, mid-2026 (grouped by weighting)
x = pd.read_csv(ROOT / "data" / "executive_survey.csv")
x["grp"] = (x.weighting == "equal-weighted").astype(int)
x = x.sort_values(["grp", "any_ai"], ascending=[False, True]).reset_index(drop=True)
ys, y = [], 0
for i, g in enumerate(x.grp):
    if i and g != x.grp[i - 1]:
        y += 0.7
    ys.append(y); y += 1
fig, ax = plt.subplots(figsize=(8, 5.0))
fig.subplots_adjust(top=0.72, bottom=0.25, left=0.17, right=0.95)
GREY = "#7f8c99"
for yy, (c, v, g) in zip(ys, zip(x.country, x.any_ai, x.grp)):
    b_ = ax.barh(yy, v, color=GREY if not g else "white", edgecolor=GREY, hatch="///" if g else None, height=0.66, linewidth=1)
    ax.text(v + 1, yy, f"{v:.0f}%", va="center", fontsize=9, color=INK)
ax.set_yticks(ys); ax.set_yticklabels(x.country)
ax.set_xlim(0, 105); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% using at least one AI technology (senior executives' answers; weighting differs, see note)")
from matplotlib.patches import Patch
ax.legend(handles=[Patch(facecolor=GREY, edgecolor=GREY, label="Weighted by employment"),
                   Patch(facecolor="white", edgecolor=GREY, hatch="///", label="Each firm counts equally")],
          loc="upper left", bbox_to_anchor=(-0.2, 1.13), ncol=2, frameon=False, fontsize=8.5)
title(fig, "Executive panels: same question, different weighting",
      "Senior executives in seven countries, May–July 2026. Solid and hatched bars are weighted differently\nand cannot be ranked against each other.")
fig.text(0.01, 0.015,
         "Source: Yotzov, Bloom, Bunn, Thwaites et al. (2026), 'Firm Data on AI', NBER WP 34836, dashboard data (Oct 2026), firm-data-ai.com.\n"
         "Panels: US Survey of Business Uncertainty, UK Decision Maker Panel, Bundesbank Online Panel, Mexico EMAER, Canada Business Leaders' Pulse,\n"
         "Australia BOSS, South Africa inflation expectations survey (101 responses). Panels are not representative samples of each country's firms.\n"
         "The UK panel gives 88% (employment-weighted); the ONS gives 35% of firms with 10+ employees and 49% of those with 250+ (June 2026).", fontsize=8, color=INK2, va="bottom")
fig.savefig(OUT / "5_executive_survey_g20.png"); plt.close(fig)

# 6. Sectors: UK (all firm sizes, March 2026) vs EU-27 (10+, 2026)
ind = pd.read_csv(P / "eurostat_ai_by_industry.csv")
ei = ind[(ind.geo == "EU27_2020") & (ind.year == 2026) & (ind.sizeclas == "GE10")].set_index("nace_r2_1").value
SECT = [  # label, ONS industry (SIC 2007), Eurostat NACE Rev. 2.1 code(s)
    ("Information and communication", "Information and communication", ["J", "K"]),
    ("Professional, scientific, technical", "Professional, scientific and technical activities", ["N"]),
    ("Real estate", "Real estate activities", ["M"]),
    ("Administrative and support", "Administrative and support service activities", ["O"]),
    ("Wholesale and retail", "Wholesale and retail trade; repair of motor vehicles and motorcycles", ["G"]),
    ("Manufacturing", "Manufacturing", ["C"]),
    ("Accommodation and food", "Accommodation and food service activities", ["I"]),
    ("Construction", "Construction", ["F"]),
    ("Transport and storage", "Transportation and storage", ["H"]),
]
srows = []
for lab, ons, codes in SECT:
    vals = [ei[c] for c in codes]
    srows.append((lab, w.loc[ons, "use"] * 100, min(vals), max(vals)))
srows.sort(key=lambda r: -r[1])
pd.DataFrame(srows, columns=["sector", "uk_all_sizes_mar2026", "eu27_10plus_2026_low", "eu27_10plus_2026_high"]).to_csv(P / "sector_comparison.csv", index=False)
fig, ax = plt.subplots(figsize=(8, 5.8))
fig.subplots_adjust(top=0.80, bottom=0.22, left=0.30, right=0.95)
for i, (lab, u, lo, hi) in enumerate(srows):
    y = len(srows) - 1 - i
    ax.plot([0, 90], [y, y], color=GRID, lw=0.6, zorder=0)
    if hi > lo:
        ax.plot([lo, hi], [y, y], color=EU, lw=2.5, zorder=2)
    ax.scatter([u], [y], s=80, color=UK, edgecolor="white", linewidth=1.2, zorder=3)
    ax.scatter([lo, hi] if hi > lo else [lo], [y] * (2 if hi > lo else 1), s=70, marker="D", color=EU, edgecolor="white", linewidth=1.2, zorder=3)
    ax.text(u - 1.5, y, f"{u:.0f}", ha="right", va="center", fontsize=8.5, color=INK)
    ax.text(hi + 1.5, y, f"{lo:.0f}–{hi:.0f}" if hi > lo else f"{hi:.0f}", ha="left", va="center", fontsize=8.5, color=INK)
ax.set_yticks(range(len(srows))); ax.set_yticklabels([r[0] for r in srows][::-1])
ax.set_xlim(0, 90); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% of firms using at least one AI technology")
ax.scatter([], [], s=70, color=UK, label="UK, all firm sizes, March 2026 (ONS)")
ax.scatter([], [], s=60, marker="D", color=EU, label="EU-27, firms with 10+ employees, 2026 (Eurostat)")
ax.legend(loc="upper left", bbox_to_anchor=(-0.42, 1.12), ncol=2, frameon=False, fontsize=8.5, handletextpad=0.3)
title(fig, "The same sectors lead and trail on both sides",
      "UK figures include firms with fewer than 10 employees, EU figures do not, so levels are not comparable.")
fig.text(0.01, 0.015, "Sorted by UK value. For all sectors combined the UK figure is 25.9% for all sizes and 32.1% for 10+. Information and communication\n"
         "spans two Eurostat sections under NACE Rev. 2.1 (J publishing/broadcasting, K telecoms/IT), shown as a range. Wholesale and retail: the EU\n"
         "figure excludes motor vehicle repair. Sources: ONS Business Insights and Conditions Survey (wave 153); Eurostat isoc_e_aitn (15 Dec 2026).", fontsize=8, color=INK2, va="bottom")
fig.savefig(OUT / "6_sectors.png"); plt.close(fig)
print("charts 4-6 written")
