"""
[Polars] 05. 결측값 처리 - null 탐지, 채우기, 제거
Pandas 대응 파일: src/pandas_examples/05_null.py

[핵심 차이점]
- Polars는 NaN 대신 null을 사용한다.
  → is_null() / is_nan()이 구별된다. (float의 NaN과 진짜 null은 다름)
- 결측값 채우기: fill_null() 사용 (Pandas의 fillna() 대신)
- 결측값 제거: drop_nulls() 사용 (Pandas의 dropna() 대신)
- null_count()로 컬럼별 결측 개수를 한 번에 확인한다.
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])

# ─────────────────────────────────────────────
# 1. 결측값 탐지
# [Pandas]  df.isna().sum()
# [Polars]  df.null_count()
# → null_count()는 컬럼별 null 개수를 DataFrame으로 반환한다.
# ─────────────────────────────────────────────
print("=== [1] 컬럼별 결측값 개수 ===")
print(df.null_count())
print()

print("=== [1-b] 결측값이 있는 행 확인 ===")
print(df.filter(pl.col("salary").is_null()))
print()

# ─────────────────────────────────────────────
# 2. 결측값 채우기 (fill_null)
# [Pandas]  df.fillna({"salary": mean_salary})
# [Polars]  df.with_columns(pl.col("salary").fill_null(mean_val))
# → fill_null()은 표현식 안에서 사용하며, with_columns()로 적용한다.
# ─────────────────────────────────────────────
print("=== [2] salary 결측값을 평균으로 채우기 ===")
mean_salary = df["salary"].mean()  # float 값 반환
df_filled = df.with_columns(
    pl.col("salary").fill_null(mean_salary)
)
print(df_filled.select(["name", "salary"]).tail(5))
print()

# ─────────────────────────────────────────────
# 3. 결측값이 있는 행 제거 (drop_nulls)
# [Pandas]  df.dropna(subset=["salary"])
# [Polars]  df.drop_nulls(subset=["salary"])
# → 메서드명만 다르고 사용법은 동일하다.
# ─────────────────────────────────────────────
print("=== [3] salary 결측값 행 제거 ===")
df_dropped = df.drop_nulls(subset=["salary"])
print(f"제거 전: {len(df)}행, 제거 후: {len(df_dropped)}행")
print(df_dropped)
