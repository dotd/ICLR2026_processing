import csv
import json
import html

INPUT_FILE = "ICLR_2026_filtered_robotics_rl_vlm_vla.csv"
OUTPUT_FILE = "ICLR_2026_filtered_papers.html"

FIELD_NAMES = [
    "Forum URL", "Title", "Authors", "Keywords", "Topic/Category", "Venue",
    "PDF URL", "Supplementary URL", "TL;DR", "Field 9", "Abstract",
    "Matched Topics"
]

def main():
    papers = []
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter="\t")
        for row in reader:
            # Pad row to 12 columns if needed
            while len(row) < 12:
                row.append("")
            paper = {}
            for i, name in enumerate(FIELD_NAMES):
                paper[name] = row[i]
            papers.append(paper)

    papers_json = json.dumps(papers, ensure_ascii=False)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ICLR 2026 - Robotics, RL, VLM, VLA Papers</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    background: #f5f6fa;
    color: #2d3436;
    padding: 20px;
  }}
  h1 {{
    text-align: center;
    margin-bottom: 6px;
    font-size: 1.6em;
    color: #1a1a2e;
  }}
  .subtitle {{
    text-align: center;
    color: #636e72;
    margin-bottom: 20px;
    font-size: 0.95em;
  }}
  .controls {{
    max-width: 960px;
    margin: 0 auto 18px auto;
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    align-items: center;
  }}
  .search-box {{
    flex: 1;
    min-width: 200px;
    padding: 9px 14px;
    border: 1px solid #dfe6e9;
    border-radius: 6px;
    font-size: 0.95em;
    outline: none;
  }}
  .search-box:focus {{ border-color: #6c5ce7; }}
  .filter-btn {{
    padding: 7px 16px;
    border: 1px solid #dfe6e9;
    border-radius: 6px;
    background: #fff;
    cursor: pointer;
    font-size: 0.85em;
    font-weight: 500;
    transition: all 0.15s;
  }}
  .filter-btn:hover {{ background: #dfe6e9; }}
  .filter-btn.active {{
    background: #6c5ce7;
    color: #fff;
    border-color: #6c5ce7;
  }}
  .stats {{
    font-size: 0.85em;
    color: #636e72;
    margin-left: auto;
    white-space: nowrap;
  }}
  #paper-list {{
    max-width: 960px;
    margin: 0 auto;
  }}
  .paper {{
    background: #fff;
    border: 1px solid #dfe6e9;
    border-radius: 8px;
    margin-bottom: 8px;
    overflow: hidden;
    transition: box-shadow 0.15s;
  }}
  .paper:hover {{ box-shadow: 0 2px 8px rgba(0,0,0,0.08); }}
  .paper-header {{
    padding: 12px 16px;
    cursor: pointer;
    display: flex;
    align-items: flex-start;
    gap: 10px;
    user-select: none;
  }}
  .paper-header:hover {{ background: #fafbfc; }}
  .chevron {{
    flex-shrink: 0;
    width: 18px;
    height: 18px;
    margin-top: 2px;
    transition: transform 0.2s;
    fill: #b2bec3;
  }}
  .paper.open .chevron {{ transform: rotate(90deg); }}
  .paper-title {{
    font-weight: 600;
    font-size: 0.95em;
    flex: 1;
  }}
  .topic-badges {{
    display: flex;
    gap: 4px;
    flex-shrink: 0;
    margin-top: 1px;
  }}
  .badge {{
    padding: 2px 8px;
    border-radius: 10px;
    font-size: 0.7em;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }}
  .badge-robotics {{ background: #dfe6fd; color: #3b49df; }}
  .badge-rl {{ background: #ffeaa7; color: #856404; }}
  .badge-vlm {{ background: #d5f5e3; color: #1e8449; }}
  .badge-vla {{ background: #fadbd8; color: #c0392b; }}
  .paper-details {{
    display: none;
    padding: 0 16px 16px 44px;
  }}
  .paper.open .paper-details {{ display: block; }}
  .detail-row {{
    margin-bottom: 10px;
  }}
  .detail-label {{
    font-size: 0.78em;
    font-weight: 600;
    color: #636e72;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    margin-bottom: 2px;
  }}
  .detail-value {{
    font-size: 0.9em;
    line-height: 1.5;
    color: #2d3436;
    word-wrap: break-word;
  }}
  .detail-value a {{
    color: #6c5ce7;
    text-decoration: none;
  }}
  .detail-value a:hover {{ text-decoration: underline; }}
  .abstract {{
    background: #fafbfc;
    padding: 10px 12px;
    border-radius: 6px;
    border: 1px solid #f0f0f0;
  }}
  .no-results {{
    text-align: center;
    padding: 40px;
    color: #b2bec3;
    font-size: 1.1em;
  }}
</style>
</head>
<body>

<h1>ICLR 2026 Filtered Papers</h1>
<p class="subtitle">Robotics, Reinforcement Learning, VLM, VLA</p>

<div class="controls">
  <input type="text" class="search-box" id="searchBox" placeholder="Search titles, authors, keywords, abstracts...">
  <button class="filter-btn active" data-filter="all">All</button>
  <button class="filter-btn" data-filter="robotics">Robotics</button>
  <button class="filter-btn" data-filter="rl">RL</button>
  <button class="filter-btn" data-filter="vlm">VLM</button>
  <button class="filter-btn" data-filter="vla">VLA</button>
  <span class="stats" id="stats"></span>
</div>

<div id="paper-list"></div>

<script>
const PAPERS = {papers_json};

const chevronSVG = '<svg class="chevron" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg>';

const badgeClass = {{ robotics: "badge-robotics", rl: "badge-rl", vlm: "badge-vlm", vla: "badge-vla" }};

let activeFilter = "all";
let searchQuery = "";

function escapeHtml(str) {{
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}}

function makeBadges(topics) {{
  return topics.split(";").map(t =>
    '<span class="badge ' + (badgeClass[t] || "") + '">' + escapeHtml(t) + '</span>'
  ).join("");
}}

function makeLink(url, label) {{
  if (!url || !url.trim()) return '<span style="color:#b2bec3">N/A</span>';
  return '<a href="' + escapeHtml(url) + '" target="_blank" rel="noopener">' + escapeHtml(label || url) + '</a>';
}}

function forumToPdfUrl(forumUrl) {{
  if (!forumUrl) return "";
  return forumUrl.replace("/forum?", "/pdf?");
}}

function renderPapers() {{
  const list = document.getElementById("paper-list");
  const lowerQ = searchQuery.toLowerCase();

  const filtered = PAPERS.filter(p => {{
    if (activeFilter !== "all" && !p["Matched Topics"].split(";").includes(activeFilter)) return false;
    if (lowerQ) {{
      const hay = (p.Title + " " + p.Authors + " " + p.Keywords + " " + p["TL;DR"] + " " + p.Abstract).toLowerCase();
      if (!hay.includes(lowerQ)) return false;
    }}
    return true;
  }});

  document.getElementById("stats").textContent = filtered.length + " / " + PAPERS.length + " papers";

  if (filtered.length === 0) {{
    list.innerHTML = '<div class="no-results">No papers match your search.</div>';
    return;
  }}

  const frag = document.createDocumentFragment();

  filtered.forEach((p, idx) => {{
    const el = document.createElement("div");
    el.className = "paper";
    el.innerHTML =
      '<div class="paper-header" onclick="togglePaper(this.parentElement)">' +
        chevronSVG +
        '<span class="paper-title">' + escapeHtml(p.Title) + '</span>' +
        '<div class="topic-badges">' + makeBadges(p["Matched Topics"]) + '</div>' +
      '</div>' +
      '<div class="paper-details">' +
        detail("Forum", makeLink(p["Forum URL"], "OpenReview Forum")) +
        detail("PDF", makeLink(forumToPdfUrl(p["Forum URL"]), "Download PDF")) +
        detail("Authors", escapeHtml(p.Authors).replace(/;/g, ", ")) +
        detail("Keywords", escapeHtml(p.Keywords).replace(/;/g, ", ")) +
        detail("Category", escapeHtml(p["Topic/Category"])) +
        detail("Venue", escapeHtml(p.Venue)) +
        (p["Supplementary URL"] ? detail("Supplementary", makeLink(p["Supplementary URL"], "Download")) : "") +
        detail("Matched Topics", makeBadges(p["Matched Topics"])) +
        (p["TL;DR"] ? detail("TL;DR", escapeHtml(p["TL;DR"])) : "") +
        (p.Abstract ? detail("Abstract", '<div class="abstract">' + escapeHtml(p.Abstract) + '</div>') : "") +
      '</div>';
    frag.appendChild(el);
  }});

  list.innerHTML = "";
  list.appendChild(frag);
}}

function detail(label, valueHtml) {{
  return '<div class="detail-row"><div class="detail-label">' + label + '</div><div class="detail-value">' + valueHtml + '</div></div>';
}}

function togglePaper(el) {{
  el.classList.toggle("open");
}}

// Filter buttons
document.querySelectorAll(".filter-btn").forEach(btn => {{
  btn.addEventListener("click", () => {{
    document.querySelectorAll(".filter-btn").forEach(b => b.classList.remove("active"));
    btn.classList.add("active");
    activeFilter = btn.dataset.filter;
    renderPapers();
  }});
}});

// Search
let debounceTimer;
document.getElementById("searchBox").addEventListener("input", e => {{
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {{
    searchQuery = e.target.value;
    renderPapers();
  }}, 200);
}});

renderPapers();
</script>
</body>
</html>"""

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(html_content)

    print(f"Generated {OUTPUT_FILE} with {len(papers)} papers")


if __name__ == "__main__":
    main()
