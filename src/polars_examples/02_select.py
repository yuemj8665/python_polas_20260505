"""
[Polars] 02. 데이터 선택 - 컬럼 선택, 행 필터링, 조건 검색
Pandas 대응 파일: src/pandas_examples/02_select.py

[핵심 차이점]
- Polars는 표현식(Expression) 기반으로 동작한다.
  → pl.col("컬럼명")을 사용해서 컬럼을 참조한다.
- 행 필터링은 df.filter()를 사용한다. (Pandas의 df[조건] 대신)
- 컬럼 선택은 df.select()를 사용한다. (Pandas의 df[[...]] 대신)
- Polars에는 loc/iloc가 없다. → filter + select 조합으로 처리한다.
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])

# ─────────────────────────────────────────────
# 1. 단일 컬럼 선택
# [Pandas]  df["name"]          → Series 반환
# [Polars]  df.select("name")   → DataFrame 반환 (항상 DataFrame)
#           df["name"]           → Series 반환 (Polars도 지원)
# ─────────────────────────────────────────────
print("=== [1] 단일 컬럼 선택 (Series) ===")
print(df["name"])
print()

print("=== [1-b] 단일 컬럼 선택 (DataFrame 유지) ===")
print(df.select("name"))
print()

# ─────────────────────────────────────────────
# 2. 다중 컬럼 선택
# [Pandas]  df[["name", "age", "salary"]]
# [Polars]  df.select(["name", "age", "salary"])
#        또는 df.select(pl.col("name"), pl.col("age"), pl.col("salary"))
# ─────────────────────────────────────────────
print("=== [2] 다중 컬럼 선택 ===")
print(df.select(["name", "age", "salary"]))
print()

# ─────────────────────────────────────────────
# 3. 행 필터링 (조건 검색)
# [Pandas]  df[df["city"] == "서울"]
# [Polars]  df.filter(pl.col("city") == "서울")
# → Polars는 filter() 메서드를 사용하고, pl.col()로 컬럼을 참조한다.
# → 조건 결합: & (and), | (or), ~ (not)  - Pandas와 동일한 연산자
# ─────────────────────────────────────────────
print("=== [3] 서울 거주자 필터링 ===")
seoul_df = df.filter(pl.col("city") == "서울")
print(seoul_df)
print()

print("=== [3-b] 연봉 400만원 이상 + 서울 거주자 ===")
high_salary_seoul = df.filter(
    (pl.col("salary") >= 4000000) & (pl.col("city") == "서울")
)
print(high_salary_seoul)
print()

# ─────────────────────────────────────────────
# 4. 위치 기반 선택
# [Pandas]  df.iloc[:3, :3]
# [Polars]  df.head(3).select(df.columns[:3])
# → Polars에는 iloc가 없으므로 head/slice + select 조합을 사용한다.
# ─────────────────────────────────────────────
print("=== [4] 처음 3행, 처음 3열 ===")
print(df.head(3).select(df.columns[:3]))
print()

# ─────────────────────────────────────────────
# 5. is_in() - 특정 값 목록에 포함되는 행 선택
# [Pandas]  df[df["department"].isin(["개발", "기획"])]
# [Polars]  df.filter(pl.col("department").is_in(["개발", "기획"]))
# → isin → is_in (언더스코어 추가)
# ─────────────────────────────────────────────
print("=== [5] 개발 또는 기획 부서 ===")
dev_plan = df.filter(pl.col("department").is_in(["개발", "기획"]))
print(dev_plan)
