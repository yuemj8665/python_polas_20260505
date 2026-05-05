"""
[Pandas] 05. 결측값 처리 - null 탐지, 채우기, 제거

■ 이 파일을 실행하려면:
    venv_pandas/bin/python src/pandas_examples/05_null.py
"""

import pandas as pd

df = pd.read_csv("data/sample.csv")


# =====================================================
# 결측값이란?
# =====================================================
# 데이터가 없는 상태입니다.
# 설문에서 응답을 안 했거나, DB에서 값이 없는 경우가 결측값입니다.
# Pandas는 결측값을 NaN (Not a Number) 이라고 표현합니다.
# sample.csv에서 오세진의 salary가 비어 있어 NaN으로 읽힙니다.
# =====================================================


# =====================================================
# 1. 결측값 탐지
# =====================================================

# .isna() 는 각 셀이 NaN이면 True, 아니면 False 를 반환합니다.
# .sum() 을 붙이면 True(=1)의 합계로 결측값 개수를 셉니다.

print("=== [1] 컬럼별 결측값 개수 ===")
print(df.isna().sum())
# 결과 예시:
#   name          0   ← 결측 없음
#   salary        1   ← 결측 1개 (오세진)
print()

# 특정 컬럼에 결측값이 있는 행만 보려면 필터링합니다.
print("=== [1-b] salary가 빈 행 확인 ===")
print(df[df["salary"].isna()])
# df["salary"].isna()  → salary 컬럼의 각 값이 NaN이면 True
# df[True/False 배열]  → True인 행만 추출
print()


# =====================================================
# 2. 결측값 채우기 (fillna)
# =====================================================

# .fillna(값) 으로 NaN 자리를 특정 값으로 채웁니다.
# 딕셔너리로 {"컬럼명": 채울값} 형태로 지정하면 컬럼별로 다른 값을 채울 수 있습니다.

# df["salary"].mean() → salary 컬럼의 평균값을 구합니다. (NaN 자동 제외)
print("=== [2] salary 결측값을 평균으로 채우기 ===")
mean_salary = df["salary"].mean()
print(f"salary 평균: {mean_salary:.0f}원")  # :.0f → 소수점 없이 출력
df_filled = df.fillna({"salary": mean_salary})
print(df_filled[["name", "salary"]].tail(5))
# .tail(5) → 마지막 5행 출력 (head의 반대)
print()


# =====================================================
# 3. 결측값이 있는 행 제거 (dropna)
# =====================================================

# .dropna(subset=["컬럼명"]) 은 해당 컬럼에 결측값이 있는 행을 제거합니다.
# subset 없이 쓰면 어느 컬럼이든 결측값이 있으면 모두 제거합니다.

print("=== [3] salary 결측값 행 제거 ===")
df_dropped = df.dropna(subset=["salary"])
print(f"제거 전: {len(df)}행, 제거 후: {len(df_dropped)}행")
# len(df) → DataFrame의 행 수를 반환합니다.
print(df_dropped)
