# marks-result-cards
Turn a marks CSV (name,obtained,total) into student result cards with percentage + grade. For teachers, Pakistan board scales.
`python3 marks_cards.py marks.csv`

Use numeric marks with a positive total and `0 <= obtained <= total`.
The command stops at the first invalid record and reports its row on stderr
(the header counts as row 1). Cards printed before that row are kept.

Keywords: marks to percentage, result card generator, grade calculator. MIT.
