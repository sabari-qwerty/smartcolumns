# smartcolumns

[![PyPI](https://img.shields.io/pypi/v/smartcolumns.svg)](https://pypi.org/project/smartcolumns/) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Detect and normalize column names in messy CSV and Excel tables. It understands French, Arabic and English headers, for example `Nom_FR`, `Moy Bac` or `الاسم الكامل`.

It has no dependencies and works on any list of column names, so you can use it with pandas, csv or openpyxl.

## Install

```bash
pip install smartcolumns
```

## Usage

```python
from smartcolumns import detect_columns, clean_col_name

detect_columns(["Nom_FR", "Moy Bac", "Decision"])
# {'name_fr': 'Nom_FR', 'score': 'Moy Bac', 'decision': 'Decision'}

clean_col_name("  Nom_FR ")
# 'nom fr'
```

With pandas:

```python
import pandas as pd
from smartcolumns import detect_columns

df = pd.read_csv("results.csv")
cols = detect_columns(df.columns)
df = df.rename(columns={v: k for k, v in cols.items()})
```


## Example

Suppose your CSV file has messy column names:

```python
from smartcolumns import detect_columns, clean_col_name

columns = [" Nom_FR ", "Moy Bac", "Decision!!!"]

# Detect the meaning of each column
result = detect_columns(columns)
print(result)

# Output:
#
# {
#     'name_fr': ' Nom_FR ',
#     'score': 'Moy Bac',
#     'decision': 'Decision!!!'
# }
#

# Clean individual column names
cleaned = [clean_col_name(col) for col in columns]
print(cleaned)

# Output:
# ['nom fr', 'moy bac', 'decision']
```

`detect_columns()` identifies what each column represents, while `clean_col_name()` removes unnecessary spaces and special characters.

## Canonical names

`student_id`, `name_fr`, `name_ar`, `score`, `decision`, `wilaya_fr`, `wilaya_ar`, `school`, `series`, `birth_date`, `birth_place_fr`, `birth_place_ar`. The keyword lists are in `smartcolumns.COLUMN_PATTERNS`.

Matching is by keyword: the first column whose cleaned name contains a keyword wins. Short keywords like `id` can match inside longer names, so check the result on unusual files.

## Tests

```bash
python -m unittest discover tests
```

## License

MIT, see [LICENSE](LICENSE).
