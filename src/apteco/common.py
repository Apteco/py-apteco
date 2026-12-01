from enum import StrEnum


class VariableType(StrEnum):
    SELECTOR = "Selector"
    # COMBINED_CATEGORIES = "CombinedCategories"
    NUMERIC = "Numeric"
    TEXT = "Text"
    ARRAY = "Array"
    FLAG_ARRAY = "FlagArray"
    DATE = "Date"
    DATETIME = "DateTime"
    BANDED_DATE = "BandedDate"
    REFERENCE = "Reference"
