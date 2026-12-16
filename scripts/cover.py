"""Cover image for the post (1456x816, Substack's 16:9 header size)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge, Circle

ROOT = Path(__file__).resolve().parents[1]
UK, EU, INK, MUTE, BG, TRACK = "#257de0", "#f47230", "#191919", "#6b6b6b", "#f6f4ef", "#e3dfd6"
plt.rcParams["font.family"] = ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]

fig = plt.figure(figsize=(14.56, 8.16), dpi=100, facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1456); ax.set_ylim(0, 816); ax.axis("off")

# Left: headline
ax.text(90, 600, "UK and EU firms", fontsize=30, color=MUTE, fontweight="normal", va="center")
ax.text(90, 508, "Similar overall.", fontsize=58, color=INK, fontweight="bold", va="center")
ax.text(90, 420, "Apart at the top.", fontsize=58, color=INK, fontweight="bold", va="center")
ax.text(90, 332, "Share of firms using AI, 2026", fontsize=22, color=MUTE, va="center")

# Right: two tracks, 0–80%
x0, x1 = 820, 1370
X = lambda v: x0 + (x1 - x0) * v / 80

def split_dot(x, y, r=17):
    ax.add_patch(Circle((x, y), r + 4, fc=BG, ec="none", zorder=3))
    ax.add_patch(Wedge((x, y), r, 90, 270, fc=UK, ec="none", zorder=4))
    ax.add_patch(Wedge((x, y), r, 270, 90, fc=EU, ec="none", zorder=4))

def track(y, label, uk, eu, uk_lab_above):
    ax.text(x0, y + 62, label, fontsize=21, color=INK, fontweight="normal", va="center")
    ax.add_patch(FancyBboxPatch((x0, y - 5), x1 - x0, 10, boxstyle="round,pad=0,rounding_size=5", fc=TRACK, ec="none"))
    lo, hi = sorted([uk, eu])
    ax.plot([X(lo), X(hi)], [y, y], color=INK, lw=3, alpha=0.18, solid_capstyle="round", zorder=2)
    if hi - lo < 2:
        split_dot(X((uk + eu) / 2), y)
    else:
        for v, c in [(eu, EU), (uk, UK)]:
            ax.scatter([X(v)], [y], s=900, color=c, edgecolor=BG, linewidth=4, zorder=3)
    return lo, hi

track(520, "Firms with 10+ employees", 32.1, 32.5, True)
ax.text(X(32.3) - 14, 468, "UK 32%", fontsize=19, color=UK, ha="right", va="center", fontweight="bold")
ax.text(X(32.3) + 14, 468, "EU 33%", fontsize=19, color=EU, ha="left", va="center", fontweight="bold")
track(290, "Firms with 250+ employees", 44.6, 70.8, False)
ax.text(X(44.6), 238, "UK 45%", fontsize=19, color=UK, ha="center", va="center", fontweight="bold")
ax.text(X(70.8), 238, "EU 71%", fontsize=19, color=EU, ha="center", va="center", fontweight="bold")
for v in (0, 40, 80):
    ax.text(X(v), 165, f"{v}%", fontsize=15, color=MUTE, ha="center", va="center")

# Divider and source
ax.plot([740, 740], [150, 640], color=TRACK, lw=2)
ax.text(90, 72, "Sources: ONS Business Insights and Conditions Survey (March 2026); Eurostat, ICT usage in enterprises (2026)",
        fontsize=15, color=MUTE, va="center")
ax.add_patch(FancyBboxPatch((90, 700), 40, 6, boxstyle="round,pad=0,rounding_size=3", fc="#0f766e", ec="none"))

for p in [ROOT / "charts/cover.png", ROOT / "site/cover.png"]:
    fig.savefig(p, dpi=100, facecolor=BG)
print("cover written")
