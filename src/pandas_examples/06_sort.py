"""
[Pandas] 06. 정렬 - sort_values
"""

import pandas as pd

df = pd.read_csv("data/sample.csv")

# ─────────────────────────────────────────────
# 1. 단일 컬럼 정렬
# - ascending=True: 오름차순 (기본값), False: 내림차순
# ─────────────────────────────────────────────
print("=== [1] 연봉 내림차순 정렬 ===")
print(df.sort_values("salary", ascending=False)[["name", "salary"]])
print()

# ─────────────────────────────────────────────
# 2. 다중 컬럼 정렬
# - 리스트로 컬럼 지정, ascending도 리스트로 각각 지정
# ─────────────────────────────────────────────
print("=== [2] 부서 오름차순, 연봉 내림차순 ===")
print(df.sort_values(["department", "salary"], ascending=[True, False])[["name", "department", "salary"]])
print()

# ─────────────────────────────────────────────
# 3. null 처리 옵션
# - na_position: 'last'(기본), 'first'
# ─────────────────────────────────────────────
print("=== [3] null을 맨 앞에 두고 연봉 정렬 ===")
print(df.sort_values("salary", ascending=True, na_position="first")[["name", "salary"]])
