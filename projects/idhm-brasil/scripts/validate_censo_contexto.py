"""Checks the separate IBGE census literacy context (national, not municipal IDHM).

Run: python projects/idhm-brasil/scripts/validate_censo_contexto.py
The three observations are transcribed from the IBGE source URLs in the CSV.
"""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
FILE = BASE / "data" / "censo_analfabetismo_brasil_2000_2010_2022.csv"


def validate():
    df = pd.read_csv(FILE)
    assert set(df.columns) == {"ano", "escala", "indicador", "taxa_pct", "fonte"}
    assert df["ano"].tolist() == [2000, 2010, 2022], "Unexpected census years"
    assert len(df) == 3 and df["ano"].is_unique, "Missing or duplicated observations"
    assert df["escala"].eq("Brasil").all(), "This is a national comparison"
    assert df["indicador"].eq("analfabetismo_pessoas_15_anos_ou_mais").all()
    assert df["fonte"].notna().all() and df["fonte"].str.startswith("https://").all()
    assert df["taxa_pct"].notna().all() and df["taxa_pct"].between(0, 100).all()
    assert df["taxa_pct"].tolist() == [13.6, 9.6, 7.0], "Recheck the IBGE sources"
    return df


if __name__ == "__main__":
    data = validate()
    print("IBGE census context validated:", data[["ano", "taxa_pct"]].to_dict("records"))
