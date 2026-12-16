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
