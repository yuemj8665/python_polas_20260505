"""
[Polars] 01. 기본 조작 - DataFrame 생성, CSV 읽기/쓰기
Pandas 대응 파일: src/pandas_examples/01_basic.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/01_basic.py

■ Pandas와 다른 점 (핵심 요약)
    - import 시 'pl' 약어 사용 (pandas는 'pd')
    - CSV 저장 메서드: to_csv() → write_csv()
    - Polars는 index(행 번호) 개념이 없어서 index=False 불필요
"""

# =====================================================
# import 란?
# 다른 사람이 만들어 놓은 코드 묶음(라이브러리)을 내 코드로 가져오는 명령입니다.
# 'as pl' 는 polars를 앞으로 'pl' 이라는 짧은 이름으로 부르겠다는 뜻입니다.
# =====================================================
import polars as pl


# =====================================================
# 1. DataFrame 직접 생성
# =====================================================

# Pandas와 문법이 거의 똑같습니다.
# pd.DataFrame({...})  →  pl.DataFrame({...})
# 앞의 'pd' 가 'pl' 로 바뀐 것뿐입니다.

# 딕셔너리 {} 안에 "컬럼명": [데이터 리스트] 형태로 작성합니다.
df = pl.DataFrame({
    "name": ["김민준", "이서연", "박도현"],   # 문자열(str)
    "age":  [28,       34,       41],         # 정수(int)
    "city": ["서울",   "부산",   "서울"],
})

print("=== [1] DataFrame 직접 생성 ===")
print(df)
# Polars의 출력 형태는 Pandas와 다릅니다.
# ┌────────┬─────┬──────┐ 같은 테두리가 붙고,
# 컬럼 아래에 str, i64 같은 타입 정보가 표시됩니다.
# i64 = 64비트 정수(integer),  str = 문자열(string)
print()


# =====================================================
# 2. CSV 파일 읽기
# =====================================================

# pl.read_csv("파일경로") 로 CSV 파일을 읽습니다.
# Pandas: pd.read_csv("파일") → Polars: pl.read_csv("파일")
# 함수 이름은 같고 앞의 약어만 다릅니다.

# null_values=[""]  란?
# CSV 파일에서 빈 칸("") 을 null(없는 값)로 처리하라는 뜻입니다.
# Pandas는 빈 칸을 자동으로 NaN으로 처리하지만,
# Polars는 명시적으로 알려줘야 합니다.
df_csv = pl.read_csv("data/sample.csv", null_values=[""])

print("=== [2] CSV 읽기 ===")
print(df_csv)
print()


# =====================================================
# 3. 기본 정보 확인
# =====================================================

# .shape → Pandas와 동일하게 (행 수, 열 수) 반환합니다.
print("=== [3] 기본 정보 ===")
print(f"shape: {df_csv.shape}")

# .columns → 컬럼명 목록을 리스트로 반환합니다.
# Pandas: df.columns  (Index 객체 반환)
# Polars: df.columns  (파이썬 list 반환) ← 더 단순합니다
print(f"columns: {df_csv.columns}")
print()

# .schema → 각 컬럼의 이름과 타입을 보여줍니다.
# Pandas의 .dtypes 에 해당합니다.
# Polars 고유 타입:
#   String  → 문자열 (Pandas의 object)
#   Int64   → 64비트 정수
#   Float64 → 64비트 소수
print("schema (dtypes):")
print(df_csv.schema)
print()


# =====================================================
# 4. CSV 파일로 저장
# =====================================================

# Pandas: df.to_csv("파일", index=False)
# Polars: df.write_csv("파일")
# 메서드 이름이 다릅니다: to_csv → write_csv
# Polars는 index 개념 자체가 없어서 index=False 를 쓸 필요가 없습니다.
df_csv.write_csv("data/output_polars.csv")
print("=== [4] CSV 저장 완료: data/output_polars.csv ===")
