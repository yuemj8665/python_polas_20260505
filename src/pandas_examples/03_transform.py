"""
[Pandas] 03. 데이터 변환 - 컬럼 추가/삭제, 타입 변환, rename
"""

import pandas as pd

df = pd.read_csv("data/sample.csv")

# ─────────────────────────────────────────────
# 1. 컬럼 추가
# - df["새컬럼"] = 값  으로 직접 추가한다.
# - 기존 컬럼을 기반으로 계산할 수 있다.
# ─────────────────────────────────────────────
print("=== [1] 컬럼 추가: 연봉을 만원 단위로 변환 ===")
df["salary_만원"] = df["salary"] / 10000
print(df[["name", "salary", "salary_만원"]].head())
print()

# ─────────────────────────────────────────────
# 2. 컬럼 삭제
# - drop(columns=["컬럼명"])을 사용한다.
# - inplace=True를 쓰거나, 반환값을 다시 받아야 적용된다.
# ─────────────────────────────────────────────
print("=== [2] 컬럼 삭제: salary_만원 제거 ===")
df_dropped = df.drop(columns=["salary_만원"])
print(df_dropped.columns.tolist())
print()

# ─────────────────────────────────────────────
# 3. 컬럼명 변경 (rename)
# - rename(columns={"기존명": "새이름"}) 딕셔너리로 지정한다.
# ─────────────────────────────────────────────
print("=== [3] 컬럼 rename ===")
df_renamed = df.rename(columns={"name": "이름", "age": "나이", "city": "도시"})
print(df_renamed.head(3))
print()

# ─────────────────────────────────────────────
# 4. 타입 변환 (astype)
# - astype()으로 원하는 타입으로 변환한다.
# - NaN이 포함된 컬럼은 int로 바로 변환할 수 없어 float을 거친다.
# ─────────────────────────────────────────────
print("=== [4] 타입 변환 ===")
print(f"변환 전 age 타입: {df['age'].dtype}")
df["age_float"] = df["age"].astype(float)
print(f"변환 후 age_float 타입: {df['age_float'].dtype}")
print()

# ─────────────────────────────────────────────
# 5. 조건부 값 할당 (np.where / apply)
# - 조건에 따라 새로운 값을 계산해 컬럼에 할당한다.
# ─────────────────────────────────────────────
import numpy as np

print("=== [5] 조건부 컬럼 추가: 시니어 여부 ===")
df["is_senior"] = np.where(df["age"] >= 40, "시니어", "주니어")
print(df[["name", "age", "is_senior"]].head(6))
