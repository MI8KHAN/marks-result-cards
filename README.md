# marks-result-cards
Turn a marks CSV (name,obtained,total) into student result cards with percentage + grade. For teachers, Pakistan board scales.

Try the [sample CSV](sample.csv) from the project directory:

```console
$ python3 marks_cards.py sample.csv
Ayesha: 84/100 = 84.0% Grade A+
Khan, Bilal: 15/20 = 75.0% Grade A
Sara: 17/50 = 34.0% Grade F
```

For your own file, keep the same header and replace `sample.csv` with its path:

`python3 marks_cards.py marks.csv`
Keywords: marks to percentage, result card generator, grade calculator. MIT.
