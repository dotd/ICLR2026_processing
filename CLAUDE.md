# ICLR 2026 Paper Filtering Plan

## Goal
Extract papers related to **Robotics**, **Reinforcement Learning (RL)**, **Vision-Language Models (VLMs)**, and **Vision-Language-Action Models (VLAs)** from the ICLR 2026 conference CSV.

## Input File
- **File**: `ICLR_cc_2026_Conference.csv`
- **Format**: Tab-separated, no header row, 11 columns, 5357 papers
- **Columns** (tab-delimited):
  1. Forum URL (e.g., `https://openreview.net/forum?id=6T3wJQhvc3`)
  2. Title
  3. Authors (semicolon-separated)
  4. Keywords (semicolon-separated)
  5. Topic/Category (e.g., "reinforcement learning", "applications to robotics, autonomy, planning")
  6. Venue (e.g., "ICLR 2026 Poster", "ICLR 2026 Oral")
  7. PDF URL (legacy content-hash URL)
  8. Supplementary material URL (may be empty)
  9. TL;DR summary
  10. (often empty)
  11. Abstract

## Filtering Strategy

A paper is included if **any** of the following conditions are met, checked across **columns 2 (Title), 4 (Keywords), 5 (Topic/Category), 9 (TL;DR), and 11 (Abstract)**:

### 1. Robotics
- **Category match** (column 5): `applications to robotics, autonomy, planning`
- **Keyword/text match** (case-insensitive): `robot`, `robotic`, `robotics`, `manipulation`, `locomotion`, `grasping`, `humanoid`, `embodied`, `dexterous`, `legged`, `quadruped`, `autonomous driving`, `self-driving`, `end-effector`, `sim-to-real`, `sim2real`

### 2. Reinforcement Learning (RL)
- **Category match** (column 5): `reinforcement learning`
- **Keyword/text match** (case-insensitive): `reinforcement learning`, `RL`, `Q-learning`, `policy gradient`, `actor-critic`, `PPO`, `DQN`, `SAC`, `TD3`, `RLHF`, `reward model`, `offline RL`, `online RL`, `multi-agent RL`, `MARL`, `MDP`, `Markov decision process`, `inverse RL`, `imitation learning`, `behavior cloning`

### 3. Vision-Language Models (VLMs)
- **Keyword/text match** (case-insensitive): `VLM`, `VLMs`, `vision-language model`, `vision language model`, `multimodal large language model`, `MLLM`, `MLLMs`, `visual language model`, `visual-language model`

### 4. Vision-Language-Action Models (VLAs)
- **Keyword/text match** (case-insensitive): `VLA`, `VLAs`, `vision-language-action`, `vision language action`

### Important Notes on Matching
- **RL as a standalone term**: Match `RL` only as a whole word (word boundary) to avoid false positives (e.g., "URL", "CURL", "pURL").
- **VLM/VLA as standalone terms**: Match only as whole words to avoid false positives.
- All matching is **case-insensitive**.
- A paper matched by multiple categories is included **once** in the output (no duplicates).

## Output
- **File**: `ICLR_2026_filtered_robotics_rl_vlm_vla.csv`
- **Format**: Tab-separated, preserving all 11 original columns plus one new column (no header row)
- **Column 12 (new)**: Matched topics — semicolon-separated list of which categories the paper matched (e.g., `rl;robotics` or `vlm;vla;robotics`). Values are sorted alphabetically for consistency.
- Each paper appears only once (no duplicates), even if it matches multiple categories

## Implementation

### Step 1: Filtering (`filter_papers.py`)
- Reads the input CSV using Python's `csv` module with tab delimiter
- Applies the filtering rules described above using regex for whole-word matching
- Appends a column 12 with matched topics (semicolon-separated, alphabetically sorted)
- Deduplicates (a paper appearing in multiple categories is written once)
- Writes the filtered results to the output CSV
- Prints a summary: total papers scanned, total papers matched, and breakdown by category

### Step 2: HTML generation (`generate_html.py`)
- Reads the filtered CSV (`ICLR_2026_filtered_robotics_rl_vlm_vla.csv`)
- Converts all papers to a JSON array embedded in a self-contained HTML file
- **Output**: `ICLR_2026_filtered_papers.html`

### HTML features
- **Collapsed view**: Only paper titles are visible by default; clicking a title expands to show all fields (forum link, PDF link, authors, keywords, category, venue, supplementary link, matched topics, TL;DR, abstract)
- **Forum link**: Links to the OpenReview forum page (`https://openreview.net/forum?id=...`)
- **PDF link**: Derived from the forum URL by replacing `forum` with `pdf` (`https://openreview.net/pdf?id=...`)
- **Topic badges**: Color-coded labels next to each title — Robotics (blue), RL (yellow), VLM (green), VLA (red)
- **Filter buttons**: Toggle between All / Robotics / RL / VLM / VLA to show only papers in a given category
- **Search box**: Live search across titles, authors, keywords, and abstracts with debounced input
- **Paper count**: Displays `N / 1689 papers` reflecting current filter and search state

## Files
| File | Description |
|------|-------------|
| `ICLR_cc_2026_Conference.csv` | Original input (5357 papers, tab-separated, 11 columns) |
| `filter_papers.py` | Filtering script — reads input, writes filtered CSV |
| `ICLR_2026_filtered_robotics_rl_vlm_vla.csv` | Filtered output (1689 papers, 12 columns) |
| `generate_html.py` | HTML generation script — reads filtered CSV, writes HTML |
| `ICLR_2026_filtered_papers.html` | Interactive HTML viewer (self-contained, no dependencies) |
