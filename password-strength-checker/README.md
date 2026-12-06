# Elementary Password Strength Checker

A password strength checking tool with a browser frontend (`index.html`), an updated Python script (`password_checker_v2.py`), and the original elementary Python script preserved intact.

## Password Rules
A password is marked **strong** only when it satisfies all four conditions:
1. At least **8 characters** long.
2. At least **one capitalized alphabet** (`A–Z`).
3. At least **one numerical character** (`0–9`).
4. At least **one special character** (e.g. `!`, `@`, `#`, `$`, `%`, etc.).

Anything missing one or more rules is marked **weak**, with a live strength bar showing the percentage of rules met.

## Project Files
* `index.html` — Standalone browser UI with show/hide password toggle, live strength bar, status feedback, and rules box.
* `password_checker_v2.py` — Updated CLI version aligned with the 4-rule evaluation and percentage score.
* Original `.py` script — Kept untouched as the initial elementary implementation.

## Usage

### Browser Frontend
Open `index.html` directly in any web browser (or serve it via GitHub Pages) and type into the password field.

### Python CLI
Run the updated script:

```bash
python password_checker_v2.py