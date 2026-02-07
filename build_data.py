#!/usr/bin/env python3
"""
Build problem data JSON from NeetCode Rust solutions.

Walks through all directories in NeetCode-Solutions/, extracts metadata
and code from each .rs file, and outputs a structured JSON file.
"""

import json
import os
import re

SOLUTIONS_DIR = "/Users/zach/Desktop/neet_rust/NeetCode-Solutions"
OUTPUT_FILE = "/Users/zach/Desktop/neet_rust/problems_data.json"

# Difficulty mappings by LeetCode problem number
EASY = {
    1, 9, 20, 21, 70, 100, 104, 121, 125, 136, 141, 190, 191, 206, 217,
    226, 242, 268, 338, 371, 392, 424, 572, 703, 704, 746, 876
}
MEDIUM = {
    2, 3, 5, 11, 15, 17, 22, 33, 36, 39, 40, 43, 46, 48, 49, 50, 53, 54,
    55, 56, 62, 73, 74, 78, 79, 90, 91, 97, 98, 105, 128, 130, 131, 133,
    138, 139, 143, 146, 150, 152, 153, 155, 198, 199, 200, 207, 208, 210,
    211, 213, 215, 230, 235, 238, 261, 271, 286, 287, 295, 300, 322, 323,
    332, 347, 355, 377, 394, 416, 417, 435, 452, 494, 518, 567, 621, 647,
    659, 678, 684, 695, 743, 763, 778, 875, 973, 981, 994, 1143, 1899
}
HARD = {
    4, 23, 25, 42, 51, 76, 84, 115, 124, 127, 10, 72, 212, 239, 269,
    295, 312, 329, 1851
}


def get_difficulty(problem_number: int) -> str:
    """Return the difficulty string for a given LeetCode problem number."""
    if problem_number in EASY:
        return "Easy"
    if problem_number in HARD:
        return "Hard"
    if problem_number in MEDIUM:
        return "Medium"
    # Default to Medium if not found in any list
    return "Medium"


def parse_category_dir(dirname: str):
    """
    Parse a category directory name like '01_Arrays_&_Hashing'.
    Returns (category_number, category_name) e.g. (1, 'Arrays & Hashing').
    """
    match = re.match(r"^(\d+)_(.+)$", dirname)
    if not match:
        return None, None
    cat_num = int(match.group(1))
    cat_name = match.group(2).replace("_", " ")
    return cat_num, cat_name


def parse_problem_dir(dirname: str):
    """
    Parse a problem directory name like '01_Contains_Duplicate'.
    Returns the problem order as an integer, e.g. 1.
    """
    match = re.match(r"^(\d+)_", dirname)
    if not match:
        return None
    return int(match.group(1))


def parse_rs_file(filepath: str):
    """
    Parse a .rs file to extract:
    - problem_number (from filename)
    - leetcode_slug (from filename, for URL construction)
    - problem_name (from the 'Problem: LeetCode XXX - Name' comment line)
    - explanation (Key Idea + Approach + Complexity from comment block)
    - code (everything after the comment block)
    """
    filename = os.path.basename(filepath)

    # Extract problem number and slug from filename like "0217-contains-duplicate.rs"
    fname_match = re.match(r"^(\d+)-(.+)\.rs$", filename)
    if not fname_match:
        return None
    problem_number = int(fname_match.group(1))
    leetcode_slug = fname_match.group(2)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Extract the comment block (first /* ... */ block)
    comment_match = re.match(r"\s*/\*(.*?)\*/\s*", content, re.DOTALL)
    if not comment_match:
        # No comment block found; use entire file as code
        return {
            "problem_number": problem_number,
            "leetcode_slug": leetcode_slug,
            "problem_name": leetcode_slug.replace("-", " ").title(),
            "explanation": "",
            "code": content.strip(),
        }

    comment_block = comment_match.group(1)
    code = content[comment_match.end():].strip()

    # Extract problem name from "Problem: LeetCode XXX - Name Here"
    name_match = re.search(r"Problem:\s*LeetCode\s+\d+\s*-\s*(.+)", comment_block)
    if name_match:
        problem_name = name_match.group(1).strip()
    else:
        # Fallback: derive from slug
        problem_name = leetcode_slug.replace("-", " ").title()

    # Extract explanation: everything after the "Problem:" line
    # We want Key Idea, Approach, Time/Space Complexity
    explanation_lines = []
    found_key_idea = False
    for line in comment_block.split("\n"):
        stripped = line.strip()
        # Skip the "Problem:" header line
        if stripped.startswith("Problem:"):
            continue
        # Start capturing from "Key Idea:" onwards
        if stripped.startswith("Key Idea"):
            found_key_idea = True
        if found_key_idea:
            explanation_lines.append(stripped)

    explanation = "\n".join(explanation_lines).strip()

    return {
        "problem_number": problem_number,
        "leetcode_slug": leetcode_slug,
        "problem_name": problem_name,
        "explanation": explanation,
        "code": code,
    }


def build_data():
    """Walk the NeetCode-Solutions directory and build the JSON data structure."""
    categories = []

    # List category directories (sorted to maintain order)
    try:
        entries = sorted(os.listdir(SOLUTIONS_DIR))
    except FileNotFoundError:
        print(f"Error: Directory not found: {SOLUTIONS_DIR}")
        return

    for cat_entry in entries:
        cat_path = os.path.join(SOLUTIONS_DIR, cat_entry)
        if not os.path.isdir(cat_path):
            continue

        cat_num, cat_name = parse_category_dir(cat_entry)
        if cat_num is None:
            continue

        category = {
            "id": cat_num,
            "name": cat_name,
            "problems": [],
        }

        # List problem directories within the category (sorted)
        problem_dirs = sorted(os.listdir(cat_path))
        for prob_entry in problem_dirs:
            prob_path = os.path.join(cat_path, prob_entry)
            if not os.path.isdir(prob_path):
                continue

            problem_order = parse_problem_dir(prob_entry)
            if problem_order is None:
                continue

            # Find .rs files in this problem directory
            for fname in os.listdir(prob_path):
                if not fname.endswith(".rs"):
                    continue

                rs_path = os.path.join(prob_path, fname)
                parsed = parse_rs_file(rs_path)
                if parsed is None:
                    continue

                problem = {
                    "id": parsed["problem_number"],
                    "order": problem_order,
                    "name": parsed["problem_name"],
                    "difficulty": get_difficulty(parsed["problem_number"]),
                    "explanation": parsed["explanation"],
                    "code": parsed["code"],
                    "leetcode_url": f"https://leetcode.com/problems/{parsed['leetcode_slug']}/",
                }
                category["problems"].append(problem)

        # Sort problems by their order within the category
        category["problems"].sort(key=lambda p: p["order"])
        categories.append(category)

    # Sort categories by id
    categories.sort(key=lambda c: c["id"])

    output = {"categories": categories}

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    # Print summary
    total_problems = sum(len(c["problems"]) for c in categories)
    print(f"Generated {OUTPUT_FILE}")
    print(f"  Categories: {len(categories)}")
    print(f"  Total problems: {total_problems}")
    for cat in categories:
        print(f"    {cat['id']:2d}. {cat['name']}: {len(cat['problems'])} problems")


if __name__ == "__main__":
    build_data()
