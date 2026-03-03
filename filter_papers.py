import csv
import re
import sys
from collections import defaultdict

INPUT_FILE = "ICLR_cc_2026_Conference.csv"
OUTPUT_FILE = "ICLR_2026_filtered_robotics_rl_vlm_vla.csv"

# --- Filtering patterns (case-insensitive, whole-word where needed) ---

# Category exact matches (column 4)
ROBOTICS_CATEGORY = "applications to robotics, autonomy, planning"
RL_CATEGORY = "reinforcement learning"

# Robotics text patterns
ROBOTICS_PATTERNS = re.compile(
    r'\brobot\b|\brobotic\b|\brobotics\b'
    r'|\bmanipulation\b|\blocomotion\b|\bgrasping\b'
    r'|\bhumanoid\b|\bembodied\b|\bdexterous\b'
    r'|\blegged\b|\bquadruped\b'
    r'|\bautonomous\s+driving\b|\bself[- ]driving\b'
    r'|\bend[- ]effector\b'
    r'|\bsim[- ]to[- ]real\b|\bsim2real\b',
    re.IGNORECASE
)

# RL text patterns
RL_PATTERNS = re.compile(
    r'\breinforcement\s+learning\b'
    r'|\bQ[- ]learning\b'
    r'|\bpolicy\s+gradient\b|\bactor[- ]critic\b'
    r'|\bPPO\b|\bDQN\b|\bSAC\b|\bTD3\b'
    r'|\bRLHF\b|\breward\s+model\b'
    r'|\boffline\s+RL\b|\bonline\s+RL\b'
    r'|\bmulti[- ]agent\s+RL\b|\bMARL\b'
    r'|\bMDP\b|\bMarkov\s+decision\s+process\b'
    r'|\binverse\s+RL\b'
    r'|\bimitation\s+learning\b|\bbehavior\s+cloning\b'
    r'|\b(?<![A-Za-z])RL(?![A-Za-z])\b',
    re.IGNORECASE
)

# VLM text patterns
VLM_PATTERNS = re.compile(
    r'\bVLMs?\b'
    r'|\bvision[- ]language\s+model'
    r'|\bvisual[- ]language\s+model'
    r'|\bmultimodal\s+large\s+language\s+model'
    r'|\bMLLMs?\b',
    re.IGNORECASE
)

# VLA text patterns
VLA_PATTERNS = re.compile(
    r'\bVLAs?\b'
    r'|\bvision[- ]language[- ]action',
    re.IGNORECASE
)


def matches_category(row, category_text):
    return row[4].strip().lower() == category_text.lower()


def matches_pattern(row, pattern):
    """Check pattern against title (1), keywords (3), category (4), tldr (8), abstract (10)."""
    for idx in (1, 3, 4, 8, 10):
        if idx < len(row) and pattern.search(row[idx]):
            return True
    return False


def classify_paper(row):
    categories = set()

    # Robotics
    if matches_category(row, ROBOTICS_CATEGORY) or matches_pattern(row, ROBOTICS_PATTERNS):
        categories.add("robotics")

    # RL
    if matches_category(row, RL_CATEGORY) or matches_pattern(row, RL_PATTERNS):
        categories.add("rl")

    # VLM
    if matches_pattern(row, VLM_PATTERNS):
        categories.add("vlm")

    # VLA
    if matches_pattern(row, VLA_PATTERNS):
        categories.add("vla")

    return categories


def main():
    matched_rows = []
    category_counts = defaultdict(int)
    total = 0

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        reader = csv.reader(f, delimiter="\t")
        for row in reader:
            total += 1
            cats = classify_paper(row)
            if cats:
                # Sort for consistent ordering, join with semicolon
                topics = ";".join(sorted(cats))
                matched_rows.append(row + [topics])
                for c in cats:
                    category_counts[c] += 1

    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        for row in matched_rows:
            writer.writerow(row)

    print(f"Total papers scanned: {total}")
    print(f"Total papers matched: {len(matched_rows)}")
    print(f"Breakdown by category:")
    for cat in ["robotics", "rl", "vlm", "vla"]:
        print(f"  {cat:10s}: {category_counts.get(cat, 0)}")


if __name__ == "__main__":
    main()
