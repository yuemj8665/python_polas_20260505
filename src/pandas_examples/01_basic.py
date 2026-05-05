"""
[Pandas] 01. 기본 조작 - DataFrame 생성, CSV 읽기/쓰기
"""

import pandas as pd

# ─────────────────────────────────────────────
# 1. DataFrame 직접 생성
# - 딕셔너리의 키가 컬럼명, 값(리스트)이 각 행의 데이터가 된다.
# ─────────────────────────────────────────────
df = pd.DataFrame({
    "name": ["김민준", "이서연", "박도현"],
    "age": [28, 34, 41],
    "city": ["서울", "부산", "서울"],
})

print("=== [1] DataFrame 직접 생성 ===")
print(df)
print()

# ─────────────────────────────────────────────
# 2. CSV 파일 읽기
# - read_csv()로 파일을 읽어 DataFrame으로 변환한다.
# - encoding 지정 없이도 한글이 정상 처리된다. (Python 3 기본 UTF-8)
# ─────────────────────────────────────────────
df_csv = pd.read_csv("data/sample.csv")

print("=== [2] CSV 읽기 ===")
print(df_csv)
print()

# ─────────────────────────────────────────────
# 3. 기본 정보 확인
# - shape: (행 수, 열 수) 튜플
# - dtypes: 각 컬럼의 데이터 타입
# - head(): 상위 N개 행 (기본 5개)
# ─────────────────────────────────────────────
print("=== [3] 기본 정보 ===")
print(f"shape: {df_csv.shape}")
print(f"columns: {list(df_csv.columns)}")
print()
print("dtypes:")
print(df_csv.dtypes)
print()

# ─────────────────────────────────────────────
# 4. CSV 파일로 저장
# - index=False: 행 번호(index)를 파일에 쓰지 않는다. (권장)
# ─────────────────────────────────────────────
df_csv.to_csv("data/output_pandas.csv", index=False)
print("=== [4] CSV 저장 완료: data/output_pandas.csv ===")
