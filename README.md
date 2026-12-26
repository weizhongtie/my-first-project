# List Chinese Universities by Province

A small Python command-line program that finds Chinese universities in a selected province using a CSV file.

## Run

Requires Python 3. Run with a province name:

```bash
python3 list_universities.py Zhejiang
```

You can also enter the province interactively:

```bash
python3 list_universities.py
```

The included `universities.csv` is a small example dataset, not a complete university directory. Replace or extend it with your full list. The CSV must have `name` and `province` columns; an optional `country` column is used to exclude entries outside China.

```csv
name,province,country
Zhejiang University,Zhejiang,China
```

Use Chinese or English province names, as long as they match the values in the CSV. Common administrative suffixes such as `省` and `市` are ignored.

To use a different CSV file:

```bash
python3 list_universities.py Zhejiang --csv /path/to/universities.csv
```
