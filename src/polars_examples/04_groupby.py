"""
[Polars] 04. 집계 연산 - groupby, agg, sum/mean/count
Pandas 대응 파일: src/pandas_examples/04_groupby.py

[핵심 차이점]
- Polars는 group_by()를 사용한다. (Pandas는 groupby() - 언더스코어 없음)
- Polars의 집계 결과는 항상 DataFrame이며, reset_index()가 필요 없다.
  → Polars는 index 개념이 없기 때문이다.
- agg() 내부에서 pl.col() 표현식을 사용한다.
- 집계 함수: .mean(), .max(), .min(), .sum(), .count(), .len() 등
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])

# ─────────────────────────────────────────────
# 1. 단순 group_by + 집계
# [Pandas]  df.groupby("department")["salary"].mean().reset_index()
# [Polars]  df.group_by("department").agg(pl.col("salary").mean())
# → reset_index() 불필요. 결과가 바로 DataFrame이다.
# ─────────────────────────────────────────────
print("=== [1] 부서별 평균 연봉 ===")
dept_salary = df.group_by("department").agg(
    pl.col("salary").mean().alias("평균연봉")
)
print(dept_salary)
print()

# ─────────────────────────────────────────────
# 2. 여러 컬럼 동시 집계 (agg)
# [Pandas]  agg(평균연봉=("salary","mean"), 인원수=("name","count"), ...)
# [Polars]  agg(pl.col("salary").mean().alias("평균연봉"), pl.len().alias("인원수"), ...)
# → Polars는 표현식 리스트로 agg()에 전달한다.
# → 인원수는 pl.len() 또는 pl.col("name").count() 사용 (null 제외)
# ─────────────────────────────────────────────
print("=== [2] 부서별 다중 집계 ===")
dept_agg = df.group_by("department").agg([
    pl.col("salary").mean().alias("평균연봉"),
    pl.col("salary").max().alias("최대연봉"),
    pl.len().alias("인원수"),          # 전체 행 수 (null 포함)
    pl.col("age").mean().alias("평균나이"),
])
print(dept_agg)
print()

# ─────────────────────────────────────────────
# 3. 여러 기준으로 group_by
# [Pandas]  df.groupby(["department", "city"])
# [Polars]  df.group_by(["department", "city"])
# → 리스트 전달 방식은 동일하다.
# ─────────────────────────────────────────────
print("=== [3] 부서 + 도시별 인원수 ===")
dept_city = df.group_by(["department", "city"]).agg(
    pl.len().alias("인원수")
).sort(["department", "city"])   # 정렬: Polars group_by는 순서를 보장하지 않으므로 명시적 정렬 필요
print(dept_city)
