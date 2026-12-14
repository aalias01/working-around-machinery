"""Apply the saved search rule and reproduce the two narrative-review draws."""

import re

import pandas as pd


PRACTICE_IDS = ("2024087822", "2024087950")


def search_matches(reports: pd.DataFrame, rule: dict) -> tuple[pd.Series, pd.Series]:
    """Return separate flags for word-start matches and the OSHA event code."""
    word_starts = "|".join(re.escape(stem) + r"\w*" for stem in rule["stems"])
    keywords = reports["Final Narrative"].str.contains(
        rf"\b(?:{word_starts})\b", case=rule["case_sensitive"], regex=True
    )
    events = reports["Event"].isin(rule["event_codes"])
    return keywords, events


def draw_review_sample(reports: pd.DataFrame, search_flag: pd.Series) -> pd.DataFrame:
    """Return reports in draw order after removing the two practice cases."""
    pool = (
        reports.assign(search_flag=search_flag)
        .loc[lambda frame: ~frame["ID"].isin(PRACTICE_IDS)]
        .sort_values("ID")
    )
    flagged = pool.loc[pool["search_flag"]].sample(n=120, random_state=512)
    unflagged = pool.loc[~pool["search_flag"]].sample(n=30, random_state=513)
    return pd.concat([flagged, unflagged], ignore_index=True)
