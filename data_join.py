import pandas as pd

# DB 로드
df1 = pd.read_csv("countries_preprocess.csv")
df2 = pd.read_csv("hofstede_country_scores.csv")
df3 = pd.read_csv("world_happiness_converted.csv")

country_col = df1.columns[0]
df2 = df2.rename(columns={"country": "Country"})

dfs = [df1, df2, df3]

for df in dfs:
    df["Country"] = (
        df["Country"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

df1_use = df1[["Country", "Extroverted", "Introverted", "Intuitive", "Observant", "Thinking", "Feeling", "Judging", "Prospecting", "Assertive", "Turbulent"]].copy()
df2_use = df2[["Country", "pdi", "idv", "mas", "uai", "lto", "ivr"]].copy()
df3_use = df3[["Country", "Ladder score", "GDP per capita", "Freedom to make life choices"]].copy()

merged = (
    df1_use
    .merge(df2_use, on="Country", how="outer")
    .merge(df3_use, on="Country", how="outer")
)
merged.to_csv("merged.csv", index=False)