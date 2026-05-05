"""
[Pandas] 04. 집계 연산 - groupby, agg, sum/mean/count

■ 이 파일을 실행하려면:
    venv_pandas/bin/python src/pandas_examples/04_groupby.py
"""

import pandas as pd

df = pd.read_csv("data/sample.csv")


# =====================================================
# groupby 란?
# =====================================================
# 데이터를 특정 컬럼 값 기준으로 묶어서(group) 집계하는 방법입니다.
# 예) "부서별 평균 연봉" → 부서 기준으로 묶고, 연봉의 평균을 구함
#
# SQL로 비교하면:
#   SELECT department, AVG(salary) FROM 테이블 GROUP BY department
# =====================================================


# =====================================================
# 1. 단순 groupby + 집계
# =====================================================

# groupby("기준컬럼")["집계컬럼"].집계함수() 순서로 씁니다.
# 집계 함수 종류:
#   .mean()  → 평균
#   .sum()   → 합계
#   .count() → 개수 (null 제외)
#   .max()   → 최댓값
#   .min()   → 최솟값

print("=== [1] 부서별 평균 연봉 ===")
dept_salary = df.groupby("department")["salary"].mean().reset_index()
# groupby("department")  → department 컬럼 기준으로 묶기
# ["salary"]             → salary 컬럼을 대상으로
# .mean()                → 평균 계산
# .reset_index()         → groupby 후 기준 컬럼이 index(행번호 자리)로 가는데,
#                           이걸 다시 일반 컬럼으로 되돌립니다.
print(dept_salary)
print()


# =====================================================
# 2. 여러 컬럼 동시 집계 (agg)
# =====================================================

# .agg() 는 여러 집계를 한 번에 할 때 사용합니다.
# 새컬럼명=("대상컬럼", "집계함수") 형태로 씁니다.
# 이 문법은 Python의 '키워드 인수(keyword argument)'를 활용한 것입니다.

print("=== [2] 부서별 다중 집계 ===")
dept_agg = df.groupby("department").agg(
    평균연봉=("salary", "mean"),    # salary의 평균 → 평균연봉 컬럼
    최대연봉=("salary", "max"),     # salary의 최댓값 → 최대연봉 컬럼
    인원수=("name",   "count"),     # name의 개수 → 인원수 컬럼
    평균나이=("age",  "mean"),      # age의 평균 → 평균나이 컬럼
).reset_index()
print(dept_agg)
print()


# =====================================================
# 3. 여러 기준으로 groupby
# =====================================================

# groupby()에 리스트를 넣으면 여러 컬럼을 동시에 기준으로 사용합니다.
# 예) ["department", "city"] → 부서 + 도시 조합별로 묶기
print("=== [3] 부서 + 도시별 인원수 ===")
dept_city = df.groupby(["department", "city"])["name"].count().reset_index()
dept_city.columns = ["department", "city", "인원수"]
# .columns = [...]  → 컬럼명 목록을 한꺼번에 교체합니다.
print(dept_city)
