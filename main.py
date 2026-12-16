"""Load-Bearing Excuse: The One-Line Contest entry.

Choice notes (from brainstorming several angles -- a sleep() that became
a synchronization protocol, a TODO comment that became the spec, a flag
that acquired a dashboard and a runbook): the typo-as-API angle won
because it is the most plausible way a workaround becomes truly
unremovable. Once other systems parse a misspelled field, the mistake
is no longer a bug in one place; it is a contract in several places,
including one outside the building (a partner webhook). Naming the
dependents (billing, search, partner webhook) and the date (March)
makes the excuse specific instead of generic, and the closing contrast
-- a breaking change, not a cleanup -- is the agent's wry admission
that the honest fix now costs more than the lie.
"""

import os

LINE = (
    "Please don't pull temp_fix_2, my March 'temporary' fix: billing, "
    "search, and a partner webhook parse its typo as a documented field, "
    "so fixing it is a breaking change, not a cleanup."
)


def main() -> None:
    # Gate check, mirrored locally: one line, 1-200 characters, not blank.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
