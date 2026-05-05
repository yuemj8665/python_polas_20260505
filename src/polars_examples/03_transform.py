"""
[Polars] 03. 데이터 변환 - 컬럼 추가/삭제, 타입 변환, rename
Pandas 대응 파일: src/pandas_examples/03_transform.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/03_transform.py

■ Pandas와 다른 점 (핵심 요약)
    - 컬럼 추가: df["새컬럼"] = ...  →  df.with_columns(표현식.alias("새컬럼"))
    - 컬럼 삭제: df.drop(columns=["x"])  →  df.drop(["x"])
    - 컬럼 rename: df.rename(columns={...})  →  df.rename({...})
    - 타입 변환: .astype(float)  →  .cast(pl.Float64)
    - 조건부 값: np.where(조건, 참, 거짓)  →  pl.when(조건).then(참).otherwise(거짓)
    - Polars DataFrame은 불변(immutable) → 변환 결과는 항상 새 DataFrame 반환
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])


# =====================================================
# 1. 컬럼 추가
# =====================================================

# Polars는 .with_columns() 메서드로 컬럼을 추가합니다.
# Pandas처럼 df["새컬럼"] = ... 방식으로 직접 대입할 수 없습니다.
# 이유: Polars DataFrame은 '불변(immutable)' 입니다.
#       한 번 만들어진 DataFrame은 수정되지 않습니다.
#       모든 변환은 새 DataFrame을 반환합니다.
#       → 원본 데이터를 실수로 망가뜨릴 위험이 없어집니다.

# .alias("이름") 은 계산 결과에 새 컬럼명을 붙이는 메서드입니다.
# (alias = 별명)
print("=== [1] 컬럼 추가: 연봉을 만원 단위로 변환 ===")
df_with_col = df.with_columns(
    (pl.col("salary") / 10000).alias("salary_만원")
    # pl.col("salary") / 10000  → salary 컬럼 전체를 10000으로 나눔
    # .alias("salary_만원")      → 결과 컬럼의 이름을 "salary_만원" 으로 지정
)
print(df_with_col.select(["name", "salary", "salary_만원"]).head())
print()


# =====================================================
# 2. 컬럼 삭제
# =====================================================

# Pandas: df.drop(columns=["컬럼명"])  ← columns= 키워드 필요
# Polars: df.drop(["컬럼명"])          ← 리스트를 바로 전달
print("=== [2] 컬럼 삭제: join_date 제거 ===")
df_dropped = df.drop(["join_date"])
print(df_dropped.columns)
print()


# =====================================================
# 3. 컬럼명 변경 (rename)
# =====================================================

# Pandas: df.rename(columns={"기존": "새이름"})  ← columns= 키워드 필요
# Polars: df.rename({"기존": "새이름"})           ← 딕셔너리를 바로 전달
print("=== [3] 컬럼 rename ===")
df_renamed = df.rename({"name": "이름", "age": "나이", "city": "도시"})
print(df_renamed.head(3))
print()


# =====================================================
# 4. 타입 변환 (cast)
# =====================================================

# Pandas: df["age"].astype(float)
# Polars: pl.col("age").cast(pl.Float64)
#
# Polars 주요 타입:
#   pl.Int64   → 64비트 정수 (기본 정수 타입)
#   pl.Float64 → 64비트 소수
#   pl.Utf8 또는 pl.String → 문자열
#   pl.Boolean → 참/거짓 (True/False)
print("=== [4] 타입 변환 ===")
print(f"변환 전 age 타입: {df['age'].dtype}")
df_casted = df.with_columns(
    pl.col("age").cast(pl.Float64).alias("age_float")
)
print(f"변환 후 age_float 타입: {df_casted['age_float'].dtype}")
print()


# =====================================================
# 5. 조건부 값 할당 (when/then/otherwise)
# =====================================================

# Pandas: np.where(조건, 참값, 거짓값)  ← numpy 라이브러리 필요
# Polars: pl.when(조건).then(참값).otherwise(거짓값)  ← Polars 자체 문법

# 읽는 법:
#   pl.when(나이가 40 이상이면)
#   .then("시니어" 값을 넣고)
#   .otherwise("주니어" 값을 넣어라)

# pl.lit("시니어") 란?
# lit = literal(리터럴) = 고정된 값
# "시니어" 라는 텍스트를 표현식으로 감싸서 Polars가 이해할 수 있게 합니다.
print("=== [5] 조건부 컬럼 추가: 시니어 여부 ===")
df_senior = df.with_columns(
    pl.when(pl.col("age") >= 40)
    .then(pl.lit("시니어"))
    .otherwise(pl.lit("주니어"))
    .alias("is_senior")
)
print(df_senior.select(["name", "age", "is_senior"]).head(6))
