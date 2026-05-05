"""
[Pandas] 05. 결측값 처리 - null 탐지, 채우기, 제거
"""

import pandas as pd

df = pd.read_csv("data/sample.csv")

# ─────────────────────────────────────────────
# 1. 결측값 탐지
# - isna() / isnull() : NaN 여부를 True/False로 반환
# - sum()으로 컬럼별 결측 개수를 확인한다.
# ─────────────────────────────────────────────
print("=== [1] 컬럼별 결측값 개수 ===")
print(df.isna().sum())
print()

print("=== [1-b] 결측값이 있는 행 확인 ===")
print(df[df["salary"].isna()])
print()

# ─────────────────────────────────────────────
# 2. 결측값 채우기 (fillna)
# - 고정 값, 평균, 앞/뒤 값으로 채울 수 있다.
# ─────────────────────────────────────────────
print("=== [2] salary 결측값을 평균으로 채우기 ===")
mean_salary = df["salary"].mean()
df_filled = df.fillna({"salary": mean_salary})
print(df_filled[["name", "salary"]].tail(5))
print()

# ─────────────────────────────────────────────
# 3. 결측값이 있는 행 제거 (dropna)
# - subset: 특정 컬럼에 결측값이 있을 때만 제거
# ─────────────────────────────────────────────
print("=== [3] salary 결측값 행 제거 ===")
df_dropped = df.dropna(subset=["salary"])
print(f"제거 전: {len(df)}행, 제거 후: {len(df_dropped)}행")
print(df_dropped)
