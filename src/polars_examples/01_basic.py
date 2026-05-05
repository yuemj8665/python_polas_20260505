"""
[Polars] 01. 기본 조작 - DataFrame 생성, CSV 읽기/쓰기
Pandas 대응 파일: src/pandas_examples/01_basic.py

[핵심 차이점]
- Polars는 import 시 'pl' 약어를 주로 사용한다. (Pandas는 'pd')
- Polars DataFrame은 불변(immutable)이 기본이다.
  → 변환 결과는 항상 새 DataFrame으로 반환된다.
- read_csv / write_csv 메서드명이 약간 다르다.
"""

import polars as pl

# ─────────────────────────────────────────────
# 1. DataFrame 직접 생성
# [Pandas]  pd.DataFrame({"key": [...]})
# [Polars]  pl.DataFrame({"key": [...]})
# → 문법이 거의 동일하다.
# ─────────────────────────────────────────────
df = pl.DataFrame({
    "name": ["김민준", "이서연", "박도현"],
    "age": [28, 34, 41],
    "city": ["서울", "부산", "서울"],
})

print("=== [1] DataFrame 직접 생성 ===")
print(df)
print()

# ─────────────────────────────────────────────
# 2. CSV 파일 읽기
# [Pandas]  pd.read_csv("파일")
# [Polars]  pl.read_csv("파일")
# → 함수 위치가 모듈 최상위로 동일하다.
# ─────────────────────────────────────────────
df_csv = pl.read_csv("data/sample.csv", null_values=[""])
# null_values: 빈 문자열을 null로 처리하도록 명시적으로 지정한다.
# Pandas는 자동으로 NaN 처리하지만, Polars는 명시적으로 지정하는 것이 권장된다.

print("=== [2] CSV 읽기 ===")
print(df_csv)
print()

# ─────────────────────────────────────────────
# 3. 기본 정보 확인
# [Pandas]  df.shape, df.dtypes, df.head()
# [Polars]  df.shape, df.dtypes, df.head()
# → shape, head()는 동일하다.
# → dtypes는 Polars 고유 타입(Int64, Utf8, Float64 등)으로 표시된다.
# ─────────────────────────────────────────────
print("=== [3] 기본 정보 ===")
print(f"shape: {df_csv.shape}")
print(f"columns: {df_csv.columns}")
print()
print("schema (dtypes):")
print(df_csv.schema)
print()

# ─────────────────────────────────────────────
# 4. CSV 파일로 저장
# [Pandas]  df.to_csv("파일", index=False)
# [Polars]  df.write_csv("파일")
# → Polars는 index 개념이 없어 index=False 옵션이 필요 없다.
# ─────────────────────────────────────────────
df_csv.write_csv("data/output_polars.csv")
print("=== [4] CSV 저장 완료: data/output_polars.csv ===")
