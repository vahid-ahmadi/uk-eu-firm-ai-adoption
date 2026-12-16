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

# 4. Official statistics beyond Europe (latest available, different surveys)
o = pd.read_csv(P / "oecd_ict_business_ai.csv")
o10 = o[(o.activity == "_T") & (o["size"] == "S_GE10")].dropna(subset=["value"])
latest = o10.sort_values("year").groupby("geo").tail(1).set_index("geo")
nat = pd.read_csv(ROOT / "data" / "national_surveys.csv")
tr = e_any[(e_any.geo == "TR") & (e_any.sizeclas == "GE10")].sort_values("year").iloc[-1]
rows4 = [
    ("EU-27", eu26["GE10"], "2026", "model"),
    ("UK", w.loc["All size bands excluding 0 - 9", "use"] * 100, "Mar 2026", "uk"),
    ("Korea", latest.loc["KOR", "value"], str(int(latest.loc["KOR", "year"])), "model"),
    ("Brazil", latest.loc["BRA", "value"], str(int(latest.loc["BRA", "year"])), "model"),
    ("Türkiye", tr.value, str(int(tr.year)), "model"),
    ("Japan", latest.loc["JPN", "value"], str(int(latest.loc["JPN", "year"])), "model"),
    ("United States", nat.loc[nat.country == "United States", "value"].iloc[0], "May 2026", "national"),
    ("Canada", nat.loc[nat.country == "Canada", "value"].iloc[0], "Q2 2026", "national"),
    ("Australia", nat.loc[nat.country == "Australia", "value"].iloc[0], "2024–25", "national"),
]
fig, ax = plt.subplots(figsize=(8, 5.6))
fig.subplots_adjust(top=0.74, bottom=0.24, left=0.24, right=0.95)
colors = {"model": EU, "uk": UK, "national": "#8a8a8a"}
markers = {"model": "D", "uk": "o", "national": "s"}
for i, (lab, v, yr, kind) in enumerate(rows4):
    y = len(rows4) - 1 - i
    ax.plot([0, v], [y, y], color=GRID, lw=1.2, zorder=1)
    ax.scatter([v], [y], s=80, marker=markers[kind], color=colors[kind], edgecolor="white", linewidth=1.2, zorder=3)
    ax.text(v + 1, y, f"{v:.1f}%  ({yr})", va="center", fontsize=9, color=INK)
ax.set_yticks(range(len(rows4))); ax.set_yticklabels([r[0] for r in rows4][::-1])
ax.set_xlim(0, 45); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% of firms using AI (definitions differ by survey)")
ax.scatter([], [], marker="D", color=EU, label="Eurostat/OECD model survey, firms with 10+ employees")
ax.scatter([], [], marker="o", color=UK, label="UK, ONS, firms with 10+ employees")
ax.scatter([], [], marker="s", color="#8a8a8a", label="National survey, all employer firms")
ax.legend(loc="upper left", bbox_to_anchor=(-0.32, 1.19), ncol=2, frameon=False, fontsize=8.5, handletextpad=0.3, columnspacing=1)
title(fig, "Outside Europe, official figures are older or not comparable",
      "Latest official share of firms using AI, by country. Not a ranking: years, firm coverage and questions differ.")
fig.text(0.01, 0.015,
         "US: Census BTOS, any business function, past two weeks. Canada: Statistics Canada CSBC, to produce goods or services, past 12 months.\n"
         "Australia: ABS Business Characteristics Survey, all employing businesses. Korea, Brazil, Japan: OECD ICT Access and Usage by Businesses\n"
         "(latest year available). Türkiye and EU-27: Eurostat isoc_e_aits. UK: ONS BICS wave 153. The US, Canada and Australia include firms with\n"
         "fewer than 10 employees, which lowers their figures.", fontsize=8, color=INK2, va="bottom")
fig.savefig(OUT / "4_beyond_europe_official.png"); plt.close(fig)

# 5. Harmonised executive survey, mid-2026
x = pd.read_csv(ROOT / "data" / "executive_survey.csv").sort_values("any_ai")
fig, ax = plt.subplots(figsize=(8, 4.8))
fig.subplots_adjust(top=0.78, bottom=0.24, left=0.17, right=0.95)
cols = [UK if c == "UK" else "#9aa7b4" for c in x.country]
hatch = ["//" if wgt == "equal-weighted" else "" for wgt in x.weighting]
bars = ax.barh(x.country, x.any_ai, color=cols, height=0.66)
for b_, h in zip(bars, hatch):
    if h:
        b_.set_hatch(h); b_.set_edgecolor("white")
for y, (v, n) in enumerate(zip(x.any_ai, x.responses)):
    ax.text(v + 1, y, f"{v:.0f}%", va="center", fontsize=9, color=INK)
ax.set_xlim(0, 105); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% of firms using at least one AI technology (senior executives' answers)")
title(fig, "On one shared question, UK firms are near the top",
      "Survey of senior executives in seven G20 countries, May–July 2026, same AI question everywhere.")
fig.text(0.01, 0.015,
         "Source: Yotzov, Bloom, Bunn, Thwaites et al. (2026), 'Firm Data on AI', NBER WP 34836, dashboard data (Oct 2026), firm-data-ai.com.\n"
         "Solid bars are employment-weighted (US, UK, Germany, Mexico); hatched bars are equal-weighted (Canada, Australia, South Africa),\n"
         "which gives lower figures because small firms use AI less. South Africa: 101 responses. Executive panels report far higher use\n"
         "than official surveys: the UK panel gives 88% against 35% in the ONS survey (10+ firms, June 2026).", fontsize=8, color=INK2, va="bottom")
fig.savefig(OUT / "5_executive_survey_g20.png"); plt.close(fig)

# 6. Sectors: UK (all firm sizes, March 2026) vs EU-27 (10+, 2026)
ind = pd.read_csv(P / "eurostat_ai_by_industry.csv")
ei = ind[(ind.geo == "EU27_2020") & (ind.year == 2026) & (ind.sizeclas == "GE10")].set_index("nace_r2_1").value
SECT = [  # label, ONS industry, Eurostat NACE Rev. 2.1 code(s)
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
pd.DataFrame(srows, columns=["sector", "uk_all_sizes_mar2026", "eu27_10plus_2026_low", "eu27_10plus_2026_high"]).to_csv(P / "sector_comparison.csv", index=False)
fig, ax = plt.subplots(figsize=(8, 5.8))
fig.subplots_adjust(top=0.80, bottom=0.22, left=0.30, right=0.95)
for i, (lab, u, lo, hi) in enumerate(srows):
    y = len(srows) - 1 - i
    ax.plot([u, hi], [y, y], color=GRID, lw=5, solid_capstyle="round", zorder=1)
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
      "Sectors sorted by UK use. UK levels are lower partly because they include firms with fewer than 10 employees.")
fig.text(0.01, 0.015, "UK sector figures include micro firms (0–9 employees); for all sectors combined the UK figure is 25.9% for all sizes and 32.1% for 10+.\n"
         "Information and communication spans two Eurostat sections under NACE Rev. 2.1 (J publishing/broadcasting, K telecoms/IT), shown as a range.\n"
         "Sources: ONS Business Insights and Conditions Survey (wave 153); Eurostat isoc_e_aitn (15 Dec 2026).", fontsize=8, color=INK2, va="bottom")
fig.savefig(OUT / "6_sectors.png"); plt.close(fig)
print("charts 4-6 written")
