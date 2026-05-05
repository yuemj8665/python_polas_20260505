"""
[Pandas] 04. 집계 연산 - groupby, agg, sum/mean/count
"""

import pandas as pd

df = pd.read_csv("data/sample.csv")

# ─────────────────────────────────────────────
# 1. 단순 groupby + 집계
# - groupby("기준컬럼")[집계컬럼].집계함수()
# ─────────────────────────────────────────────
print("=== [1] 부서별 평균 연봉 ===")
dept_salary = df.groupby("department")["salary"].mean().reset_index()
# reset_index(): groupby 후 department가 index로 설정되는데, 일반 컬럼으로 되돌린다.
print(dept_salary)
print()

# ─────────────────────────────────────────────
# 2. 여러 컬럼 동시 집계 (agg)
# - agg()에 딕셔너리로 {컬럼: 함수} 형태로 지정한다.
# ─────────────────────────────────────────────
print("=== [2] 부서별 다중 집계 ===")
dept_agg = df.groupby("department").agg(
    평균연봉=("salary", "mean"),
    최대연봉=("salary", "max"),
    인원수=("name", "count"),
    평균나이=("age", "mean"),
).reset_index()
print(dept_agg)
print()

# ─────────────────────────────────────────────
# 3. 여러 기준으로 groupby
# - 리스트로 여러 컬럼을 지정한다.
# ─────────────────────────────────────────────
print("=== [3] 부서 + 도시별 인원수 ===")
dept_city = df.groupby(["department", "city"])["name"].count().reset_index()
dept_city.columns = ["department", "city", "인원수"]
print(dept_city)
