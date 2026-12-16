"""Build site/index.html from post/draft.md: a newsletter-style page with Substack copy buttons."""
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).resolve().parents[1]
RAW = "https://raw.githubusercontent.com/vahid-ahmadi/uk-eu-firm-ai-adoption/main/charts/"
TITLE = "UK and EU firms report similar rates of AI use. The gap widens with firm size."
SUB = ("Official surveys show similar shares of UK and EU firms with 10 or more employees using AI. "
       "Large UK firms report less, and part of that may come from how the surveys ask.")

md = (ROOT / "post/draft.md").read_text()
body = md[md.index("\n", md.index("# ")) :].strip()

def table_to_list(m):  # Substack has no tables: turn the table into a bullet list
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in m.group(0).strip().splitlines()]
    head, data = rows[0], rows[2:]
    return "\n".join(f"- **{r[0]}**: " + "; ".join(f"{h} {v}" for h, v in zip(head[1:], r[1:])) for r in data) + "\n"

body = re.sub(r"(?m)^\|.*\|\n(?:^\|.*\|\n?)+", table_to_list, body + "\n")
html = markdown.markdown(body)
html = re.sub(r'<p><img alt="([^"]*)" src="' + re.escape(RAW) + r'([^"]+)" /></p>',
              lambda m: f'<figure><img src="{m.group(2)}" data-abs="{RAW}{m.group(2)}" alt="{m.group(1)}">'
                        f'<a class="dl no-copy" href="{RAW}{m.group(2)}" target="_blank" rel="noopener">Open chart image</a></figure>', html)

page = (ROOT / "scripts/site_template.html").read_text()
page = page.replace("{{TITLE}}", TITLE).replace("{{SUB}}", SUB).replace("{{BODY}}", html)
(ROOT / "site/index.html").write_text(page)
print("site/index.html written,", html.count("<figure>"), "figures")
