"""
[Polars] 05. 결측값 처리 - null 탐지, 채우기, 제거
Pandas 대응 파일: src/pandas_examples/05_null.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/05_null.py

■ Pandas와 다른 점 (핵심 요약)
    - NaN(Pandas) → null(Polars)  (용어가 다릅니다)
    - isna().sum()  →  null_count()
    - df["x"].isna()  →  pl.col("x").is_null()
    - fillna()  →  fill_null()  (with_columns 안에서 사용)
    - dropna()  →  drop_nulls()
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])
# null_values=[""] → CSV의 빈 값("")을 null로 처리합니다.


# =====================================================
# 1. 결측값 탐지
# =====================================================

# Pandas: df.isna().sum()     → 컬럼별 NaN 개수
# Polars: df.null_count()     → 컬럼별 null 개수
# null_count()은 결과를 DataFrame 형태로 반환합니다.

print("=== [1] 컬럼별 결측값 개수 ===")
print(df.null_count())
print()

# 특정 컬럼이 null인 행 필터링
# Pandas: df[df["salary"].isna()]
# Polars: df.filter(pl.col("salary").is_null())
# isna() → is_null()  (메서드명이 다릅니다)
print("=== [1-b] salary가 null인 행 확인 ===")
print(df.filter(pl.col("salary").is_null()))
print()


# =====================================================
# 2. 결측값 채우기 (fill_null)
# =====================================================

# Polars에서 값을 채우려면:
# 1) with_columns() 메서드 안에서
# 2) pl.col("컬럼").fill_null(채울값) 표현식을 사용합니다.
#
# df["salary"].mean() → Polars에서도 동일하게 평균을 구합니다.
# 반환값은 파이썬 float(소수) 입니다.

print("=== [2] salary 결측값을 평균으로 채우기 ===")
mean_salary = df["salary"].mean()
print(f"salary 평균: {mean_salary:.0f}원")
df_filled = df.with_columns(
    pl.col("salary").fill_null(mean_salary)
    # fill_null(값) → null 자리를 해당 값으로 채웁니다.
    # alias()를 생략하면 기존 "salary" 컬럼을 덮어씁니다.
)
print(df_filled.select(["name", "salary"]).tail(5))
print()


# =====================================================
# 3. 결측값이 있는 행 제거 (drop_nulls)
# =====================================================

# Pandas: df.dropna(subset=["salary"])
# Polars: df.drop_nulls(subset=["salary"])
# 메서드 이름만 다르고 사용법은 동일합니다.
# dropna → drop_nulls

print("=== [3] salary 결측값 행 제거 ===")
df_dropped = df.drop_nulls(subset=["salary"])
print(f"제거 전: {len(df)}행, 제거 후: {len(df_dropped)}행")
print(df_dropped)
