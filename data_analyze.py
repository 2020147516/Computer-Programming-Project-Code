import pandas as pd
import numpy as np
from scipy.stats import pearsonr, spearmanr
import matplotlib.pyplot as plt
import seaborn as sns

# 최종 데이터 로드
df = pd.read_csv("merged_final.csv")

# 컬럼 목록 설정
# MBTI 축 인덱스
MBTI_COLS = [
    "Extroverted", "Introverted",   # E - I
    "Intuitive", "Observant",   # N - S
    "Thinking", "Feeling",   # T - F
    "Judging", "Prospecting",   # J - P
    "Assertive", "Turbulent"   # -A - -T
]

# Hofstede 6차원 지표
HOF_COLS = [
    "pdi",  # Power Distance
    "idv",  # Individualism
    "mas",  # Masculinity
    "uai",  # Uncertainty Avoidance
    "lto",  # Long-Term Orientation
    "ivr"  # Indulgence
]

# 행복 지표
HAPPY_COLS = [
    "Ladder score",  # 전체 행복 점수
    "Freedom to make life choices"   # 자기결정권, 자율성
]

# 경제 지표
GDP_COL = "GDP per capita"  # 1인당 GDP

# 전체 상관행렬 (Pearson, Spearman)
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()

corr_pearson = df[numeric_cols].corr(method="pearson")
corr_spearman = df[numeric_cols].corr(method="spearman")

corr_pearson  = corr_pearson.loc[MBTI_COLS, HOF_COLS+HAPPY_COLS+[GDP_COL]]
corr_spearman = corr_spearman.loc[MBTI_COLS, HOF_COLS+HAPPY_COLS+[GDP_COL]]

# Pearson p-value
pvals_pearson = pd.DataFrame(index=MBTI_COLS, columns=HOF_COLS+HAPPY_COLS+[GDP_COL], dtype=float)
# Spearman p-value
pvals_spearman = pd.DataFrame(index=MBTI_COLS, columns=HOF_COLS+HAPPY_COLS+[GDP_COL], dtype=float)

for mbti in MBTI_COLS:
    for tgt in HOF_COLS+HAPPY_COLS+[GDP_COL]:
        x = df[mbti]
        y = df[tgt]
        mask = x.notna() & y.notna()
        if mask.sum() < 3:
            pvals_pearson.loc[mbti, tgt] = np.nan
            pvals_spearman.loc[mbti, tgt] = np.nan
            continue

        # Pearson
        r, p_p = pearsonr(x[mask], y[mask])
        pvals_pearson.loc[mbti, tgt] = p_p

        # Spearman
        rho, p_s = spearmanr(x[mask], y[mask])
        pvals_spearman.loc[mbti, tgt] = p_s

# 히트맵 생성, 저장
plt.figure(figsize=(8, 6))
sns.heatmap(corr_pearson, cmap="coolwarm", annot=True)
plt.title("Correlation matrix (Pearson)")
plt.tight_layout()
plt.savefig("corr_all_pearson_heatmap.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(corr_spearman, cmap="coolwarm", annot=True)
plt.title("Correlation matrix (Spearman)")
plt.tight_layout()
plt.savefig("corr_all_spearman_heatmap.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(pvals_pearson, cmap="coolwarm", annot=True)
plt.title("P-values (Pearson)")
plt.tight_layout()
plt.savefig("corr_all_pearson_pvals_heatmap.png", dpi=300, bbox_inches="tight")
plt.show()

plt.figure(figsize=(8, 6))
sns.heatmap(pvals_spearman, cmap="coolwarm", annot=True)
plt.title("P-values (Spearman)")
plt.tight_layout()
plt.savefig("corr_all_spearman_pvals_heatmap.png", dpi=300, bbox_inches="tight")
plt.show()