# Redline mechanics

Read before producing a redlined .docx.

## Method

- Work on the counterparty's own .docx. Insertions are `w:ins`, deletions are `w:del` with `w:delText`, inside the existing paragraphs and runs.
- Split runs at the change boundary so formatting survives.
- A whole new paragraph needs the paragraph mark itself tracked (`w:rPr/w:ins` on the paragraph mark), or Word shows it as untracked.
- Every change carries `w:author` and `w:date`.
- Scanned PDFs and chop-stamped copies cannot be redlined. Say so and offer a clause table with proposed wording instead.

## The three checks (run `scripts/redline_check.py`)

1. **Revision count**: at least one tracked change, and the count matches the changes you meant to make.
2. **All accepted**: the text with every change accepted reads as the version you propose.
3. **All rejected**: the text with every change rejected is identical to the original. Any difference means an untracked edit, the most dangerous defect before sending.

Source: Legal Room `redline-docx`.
