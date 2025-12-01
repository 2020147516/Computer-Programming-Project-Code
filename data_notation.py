import pandas as pd

# DB 로드
with open("world_happiness_2024.csv", "r", encoding="utf-8") as f:
    text = f.read()

# 소수점 표기 ',' -> '.'
text = text.replace(",", ".")
# 구분자 표기 ';' -> ','
text = text.replace(";", ",")

# 변환 후 저장
with open("world_happiness_converted.csv", "w", encoding="utf-8", newline="") as f:
    f.write(text)