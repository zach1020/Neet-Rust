# NeetRust — Cyberpunk Code Dojo

An interactive, offline-first practice site for the **NeetCode 150** problem set — written entirely for **Rust**. Think LeetCode meets NeetCode, but in your browser, with no account required.

## Why This Exists

[NeetCode](https://neetcode.io) is one of the best resources for structured algorithm and data structure practice, with curated problem lists, video explanations, and an interactive coding environment. But it doesn't natively support Rust. If you're trying to grind LeetCode-style problems in Rust, you're on your own — jumping between tabs, copying function signatures, and losing track of your progress.

NeetRust fixes that. It takes all 149 Rust solutions from the [NeetCode-Solutions](https://github.com/mdmzfzl/NeetCode-Solutions) community repo and wraps them in a fully interactive single-page app where you can read the problem, write Rust code in a real editor, compile and run it, track your progress, and time yourself — all in one place.

No backend. No accounts. No telemetry. Just you, Rust, and 149 problems.

## Features

### Code Editor
- Full **Monaco Editor** (the same editor that powers VS Code) with syntax highlighting, autocomplete, bracket matching, and a custom cyberpunk color theme
- **Starter templates** auto-generated for every problem — includes the function signature, `struct Solution`, and test cases in `main()`
- Auto-saves your code per problem so you never lose work

### Compile & Run
- Compiles and runs your Rust code via the [Rust Playground](https://play.rust-lang.org/) API — real `rustc` compilation, not a simulation
- **Simple / Full output toggle**: Simple mode strips compiler boilerplate (the `Compiling playground...`, `aborting due to...` noise) and shows just your errors and output. Full mode shows everything
- Keyboard shortcut: `Ctrl+Enter` to run

### Problem Content
- **Detailed problem descriptions** for all 149 problems — problem statement, examples with input/output, and constraints, just like LeetCode
- **Hints** extracted from solution analysis (key idea for each problem)
- **Full reference solutions** with approach explanations, time complexity, and space complexity
- **LeetCode links** — one click to open the problem on LeetCode if you want to submit there too

### Timer
- Optional **start / pause / reset timer** on every problem
- **Personal best tracking** — when you mark a problem complete while the timer is running, it saves your time. Beat it next time
- Best times persist across sessions

### Progress Tracking
- **Mark problems complete** and track your progress across all 18 categories
- Progress bar and per-difficulty counters (Easy / Medium / Hard) in the header
- Category completion counts in the sidebar
- All progress stored in your browser's localStorage — survives page refreshes and browser restarts

### Data Portability
- **Export** all your data (progress, saved code, best times, preferences) as a JSON file
- **Import** from a backup file — merges intelligently (only overwrites best times if the imported time is faster)
- **Settings panel** with granular data clearing:
  - Clear progress only
  - Clear saved code only
  - Clear best times only
  - **Clean Slate** — wipe everything and start fresh

### Search & Navigation
- **Search bar** (`Ctrl+K`) to filter problems by name, number, or category
- Sidebar with collapsible categories and completion indicators
- Problems color-coded by difficulty

## Getting Started

### Prerequisites
- **Python 3** (any recent version) — used only to generate the HTML file
- **A modern web browser** (Chrome, Firefox, Safari, Edge)
- **Internet connection** — required for the Monaco Editor CDN and Rust Playground API

### Setup

```bash
# Clone this repository
git clone https://github.com/YOUR_USERNAME/neet-rust.git
cd neet-rust

# Generate the site
python3 generate_site.py

# Open it
open index.html          # macOS
xdg-open index.html      # Linux
start index.html         # Windows
```

That's it. The entire site is a single `index.html` file (~600KB) with all problem data embedded inline.

### Regenerating

If you modify the template, descriptions, or problem data, just re-run:

```bash
python3 generate_site.py
```

This reads `template.html`, injects the problem data from `problems_data.json` and the description files, and outputs a fresh `index.html`.

## How to Use

1. **Pick a problem** — Browse the sidebar by category, or use `Ctrl+K` to search. Problems show difficulty badges and completion status.

2. **Read the description** — The Description tab shows the full problem statement, examples, and constraints. Below that is the approach analysis with time/space complexity.

3. **Write your solution** — The code editor starts with a template that includes the function signature and test cases. Write your implementation in the body of the function.

4. **Run it** — Click the green **Run** button or press `Ctrl+Enter`. Your code is sent to the Rust Playground, compiled, and executed. Results appear in the output panel.
   - **Simple mode** (default): Shows only your errors and program output
   - **Full mode**: Shows the complete compiler output including warnings

5. **Use the timer** (optional) — Click **Start** to begin timing yourself. Pause, resume, or reset as needed. Your best time is saved when you mark the problem complete.

6. **Mark complete** — Click **Mark Complete** when you've solved it. Your progress is tracked across sessions.

7. **Check the hint** — Stuck? The Hint tab gives you the key idea without spoiling the full solution.

8. **View the solution** — The Solution tab shows the complete reference implementation.

9. **Export your progress** — Click **Export** in the header to download a JSON backup. Use **Import** to restore on another machine.

10. **Clean slate** — Click **Settings** and choose what to clear, or nuke everything with **Clear All Data**.

## Project Structure

```
neet-rust/
├── README.md                 # This file
├── generate_site.py          # Build script — generates index.html from template + data
├── template.html             # HTML/CSS/JS template with __PLACEHOLDER__ markers
├── problems_data.json        # Extracted problem data (149 problems, 18 categories)
├── build_data.py             # Script that extracts data from NeetCode-Solutions repo
├── descriptions.py           # Problem descriptions (categories 1–6)
├── descriptions_part2.py     # Problem descriptions (categories 7–12)
├── descriptions_part3.py     # Problem descriptions (categories 13–18)
├── index.html                # Generated output — open this in your browser
└── NeetCode-Solutions/       # Cloned source repo with Rust solutions
```

### How the Build Works

1. `build_data.py` walks the `NeetCode-Solutions/` directory, parses each `.rs` file (extracts the problem name, code, explanation from comments, LeetCode URL), and outputs `problems_data.json`
2. `generate_site.py` reads the JSON, generates starter code templates (function signatures + test cases), merges problem descriptions from the three description files, reads `template.html`, replaces `__DATA_JSON__` and other placeholders, and writes `index.html`
3. `index.html` is a fully self-contained single-page app — no build tools, no npm, no bundler

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Code Editor | [Monaco Editor](https://microsoft.github.io/monaco-editor/) via CDN |
| Rust Compilation | [Rust Playground API](https://play.rust-lang.org/) |
| Data Persistence | Browser localStorage |
| Build System | Python 3 (string replacement, no dependencies) |
| Output | Single HTML file, zero runtime dependencies |

## Privacy

NeetRust is fully client-side. Your data never leaves your browser:

- **No backend** — there is no server, no database, no API (other than the Rust Playground for compilation)
- **No accounts** — nothing to sign up for
- **No analytics** — no tracking, no telemetry, no cookies
- **localStorage only** — all progress, saved code, and best times are stored in your browser's localStorage, keyed to the file's origin
- **Portable** — export your data as JSON anytime and import it elsewhere

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Enter` | Compile and run code |
| `Ctrl+K` | Focus search bar |
| `Escape` | Close settings modal |

## Credits

- Problem solutions from [mdmzfzl/NeetCode-Solutions](https://github.com/mdmzfzl/NeetCode-Solutions)
- Problem set curated by [NeetCode](https://neetcode.io)
- Code compilation powered by the [Rust Playground](https://play.rust-lang.org/)
- Editor powered by [Monaco Editor](https://microsoft.github.io/monaco-editor/)

## License

This project is for educational and personal use. The problem descriptions are based on LeetCode problems. The Rust solutions are from the community-maintained NeetCode-Solutions repository.
