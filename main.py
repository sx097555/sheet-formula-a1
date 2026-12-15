import os

ENTRY = """The Auto-Updating Pivot (Google Sheets)
Paste in E1:
=QUERY(A2:C,"select A,sum(C) where A<>'' group by A order by sum(C) desc label A 'Rep',sum(C) 'Total'",0)

Example A:C (headers Rep,Item,Amount in row 1):
Ana,Pen,10
Ben,Pad,5
Ana,Ink,7
Ben,Pen,20
Result spilling from E1:
Rep,Total
Ben,25
Ana,17

When: weekly/monthly totals by person, product or category from a growing log — no pivot to rebuild, no SUMIF per name; new rows join automatically.

Error checklist:
- #REF!: cells below/right of E1 are not empty — clear the spill area. Keep the formula outside A:C, or it references itself.
- A total is short: some Amounts are text (left-aligned) and QUERY skips them — reformat those cells as numbers.
- Header shows as a group: start at row 2 (A2:C) with the final 0, not at A1.
- Blank reps are filtered by where A<>''; blank Amounts count as 0, so fill or delete those rows.
- Semicolon locale: change only the commas outside the quotes to semicolons.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
