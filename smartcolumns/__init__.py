"""smartcolumns: detect canonical columns in messy tables.

Header names in real-world spreadsheets are inconsistent: "Nom_FR", "NOM FR",
"Moy Bac", "الاسم الكامل". This module maps such headers to canonical names
(for example ``name_fr`` or ``score``) using simple keyword matching.
"""
import re

__version__ = "0.1.0"
__all__ = ["COLUMN_PATTERNS", "clean_col_name", "detect_columns"]

COLUMN_PATTERNS = {
    "student_id": ["nodoss", "numero", "number", "id", "matricule", "code"],
    "name_fr": ["nom_fr", "nom", "name_fr", "full_name_fr", "nom et prenom"],
    "name_ar": ["nom_ar", "الاسم", "الاسم الكامل", "name_ar"],
    "score": ["my bac", "moy bac", "moyenne", "score", "resultat", "note", "mark", "average"],
    "decision": ["decision", "result", "status", "admission"],
    "wilaya_fr": ["wilaya_fr", "wilaya", "state", "region"],
    "wilaya_ar": ["wilaya_ar", "الولاية"],
    "school": ["etablissement", "school", "lycee", "ecole", "institution"],
    "series": ["serie", "filiere", "type", "section", "branch"],
    "birth_date": ["datn", "date naissance", "birth", "birth_date", "dob"],
    "birth_place_fr": ["lieun_fr", "birth_place", "place_fr"],
    "birth_place_ar": ["lieunn_a", "place_ar"],
}


def clean_col_name(col):
    """Lowercase, trim, turn underscores into spaces and collapse whitespace."""
    col = str(col).strip().lower()
    col = col.replace("_", " ")
    col = re.sub(r"\s+", " ", col)
    return col


def detect_columns(columns):
    """Map canonical names to the original column names found in ``columns``.

    Returns a dict such as ``{"name_fr": "Nom_FR", "score": "Moy Bac"}``.
    The first matching column wins for each canonical name.
    """
    detected = {}
    cleaned = {col: clean_col_name(col) for col in columns}
    for canonical_name, patterns in COLUMN_PATTERNS.items():
        for original_col, cleaned_col in cleaned.items():
            if any(pat in cleaned_col for pat in patterns):
                detected[canonical_name] = original_col
                break
    return detected
