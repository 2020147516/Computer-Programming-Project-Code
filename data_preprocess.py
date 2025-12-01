import pandas as pd

# 새로 추가할 열의 헤더 이름
col_name = ["Extroverted", "Introverted", "Intuitive", "Observant", "Thinking", "Feeling", "Judging", "Prospecting", "Assertive", "Turbulent"]

# 인덱스
index_name = ["E", "I", "N", "S", "T", "F", "J", "P", "A", "T"]

# DB 로드
df = pd.read_csv("countries.csv")

for i in range(10):
    # 인덱스 값을 포함한 열들을 저장
    if i < 8:
        cols = [col for col in df.columns if isinstance(col, str) and col[i//2]==index_name[i]]

    else:
        cols = [col for col in df.columns if isinstance(col, str) and col[i//2+1]==index_name[i]]

    # 저장한 열들의 값의 합을 새로운 열로 추가
    numeric = df[cols].apply(pd.to_numeric, errors="coerce").fillna(0)
    df[col_name[i]] = numeric.sum(axis=1)

# 전처리 완료 후 파일 저장
df.to_csv("countries_preprocess.csv", index=False)