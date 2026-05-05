"""
[Polars] 03. 데이터 변환 - 컬럼 추가/삭제, 타입 변환, rename
Pandas 대응 파일: src/pandas_examples/03_transform.py

[핵심 차이점]
- Polars는 with_columns()으로 컬럼을 추가/변환한다. (Pandas의 df["새컬럼"] = ... 대신)
- Polars DataFrame은 불변(immutable)이라 항상 새 DataFrame을 반환한다.
  → 원본이 변경되지 않으므로 버그가 줄어든다.
- 조건부 값: pl.when().then().otherwise() 사용 (numpy.where 대신)
- 타입 변환: .cast(pl.타입) 사용 (astype() 대신)
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])

# ─────────────────────────────────────────────
# 1. 컬럼 추가
# [Pandas]  df["salary_만원"] = df["salary"] / 10000
# [Polars]  df.with_columns((pl.col("salary") / 10000).alias("salary_만원"))
# → with_columns()는 기존 컬럼을 유지하면서 새 컬럼을 추가한 DataFrame을 반환한다.
# → alias()로 새 컬럼의 이름을 지정한다.
# ─────────────────────────────────────────────
print("=== [1] 컬럼 추가: 연봉을 만원 단위로 변환 ===")
df_with_col = df.with_columns(
    (pl.col("salary") / 10000).alias("salary_만원")
)
print(df_with_col.select(["name", "salary", "salary_만원"]).head())
print()

# ─────────────────────────────────────────────
# 2. 컬럼 삭제
# [Pandas]  df.drop(columns=["컬럼명"])
# [Polars]  df.drop(["컬럼명"])
# → Pandas처럼 columns= 키워드 없이 리스트를 바로 전달한다.
# ─────────────────────────────────────────────
print("=== [2] 컬럼 삭제: join_date 제거 ===")
df_dropped = df.drop(["join_date"])
print(df_dropped.columns)
print()

# ─────────────────────────────────────────────
# 3. 컬럼명 변경 (rename)
# [Pandas]  df.rename(columns={"기존": "새이름"})
# [Polars]  df.rename({"기존": "새이름"})
# → Polars는 columns= 없이 딕셔너리를 바로 전달한다.
# ─────────────────────────────────────────────
print("=== [3] 컬럼 rename ===")
df_renamed = df.rename({"name": "이름", "age": "나이", "city": "도시"})
print(df_renamed.head(3))
print()

# ─────────────────────────────────────────────
# 4. 타입 변환 (cast)
# [Pandas]  df["age"].astype(float)
# [Polars]  pl.col("age").cast(pl.Float64)
# → Polars 고유 타입: pl.Int64, pl.Float64, pl.Utf8(문자열), pl.Boolean 등
# ─────────────────────────────────────────────
print("=== [4] 타입 변환 ===")
print(f"변환 전 age 타입: {df['age'].dtype}")
df_casted = df.with_columns(
    pl.col("age").cast(pl.Float64).alias("age_float")
)
print(f"변환 후 age_float 타입: {df_casted['age_float'].dtype}")
print()

# ─────────────────────────────────────────────
# 5. 조건부 값 할당
# [Pandas]  np.where(df["age"] >= 40, "시니어", "주니어")
# [Polars]  pl.when(조건).then(참값).otherwise(거짓값)
# → Polars 고유 문법. numpy 없이 순수 Polars 표현식으로 처리한다.
# ─────────────────────────────────────────────
print("=== [5] 조건부 컬럼 추가: 시니어 여부 ===")
df_senior = df.with_columns(
    pl.when(pl.col("age") >= 40)
    .then(pl.lit("시니어"))   # pl.lit(): 리터럴(고정) 값을 표현식으로 변환
    .otherwise(pl.lit("주니어"))
    .alias("is_senior")
)
print(df_senior.select(["name", "age", "is_senior"]).head(6))
