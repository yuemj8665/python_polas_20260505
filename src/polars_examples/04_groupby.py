"""
[Polars] 04. 집계 연산 - group_by, agg
Pandas 대응 파일: src/pandas_examples/04_groupby.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/04_groupby.py

■ Pandas와 다른 점 (핵심 요약)
    - groupby()  →  group_by()  (언더스코어 _ 추가)
    - reset_index() 불필요  (Polars는 index 개념 없음)
    - agg() 안에서 pl.col() 표현식 사용
    - group_by 결과는 순서가 보장되지 않으므로 .sort() 필요
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])


# =====================================================
# 1. 단순 group_by + 집계
# =====================================================

# Pandas: df.groupby("department")["salary"].mean().reset_index()
# Polars: df.group_by("department").agg(pl.col("salary").mean().alias("평균연봉"))
#
# 차이점:
# 1) groupby → group_by (언더스코어)
# 2) Polars는 agg() 안에 표현식을 넣습니다.
# 3) reset_index() 필요 없음 (Polars엔 index가 없어서 처음부터 컬럼입니다)

print("=== [1] 부서별 평균 연봉 ===")
dept_salary = df.group_by("department").agg(
    pl.col("salary").mean().alias("평균연봉")
    # pl.col("salary")  → salary 컬럼을 가리키는 표현식
    # .mean()           → 평균 계산
    # .alias("평균연봉") → 결과 컬럼명을 "평균연봉"으로 지정
)
print(dept_salary)
print()


# =====================================================
# 2. 여러 컬럼 동시 집계 (agg)
# =====================================================

# .agg([표현식1, 표현식2, ...]) 리스트로 여러 집계를 한 번에 처리합니다.
#
# pl.len() 이란?
# 전체 행 수를 세는 함수입니다. (null 포함)
# Pandas의 "count" 는 null을 제외하지만,
# pl.len() 은 null을 포함해서 셉니다.

print("=== [2] 부서별 다중 집계 ===")
dept_agg = df.group_by("department").agg([
    pl.col("salary").mean().alias("평균연봉"),
    pl.col("salary").max().alias("최대연봉"),
    pl.len().alias("인원수"),        # 전체 행 수 (null 포함)
    pl.col("age").mean().alias("평균나이"),
])
print(dept_agg)
print()


# =====================================================
# 3. 여러 기준으로 group_by
# =====================================================

# Pandas: df.groupby(["department", "city"])
# Polars: df.group_by(["department", "city"])
# 리스트로 여러 컬럼을 지정하는 방식은 동일합니다.

# 주의!
# Polars의 group_by는 결과 행 순서를 보장하지 않습니다.
# Pandas의 groupby도 순서가 달라질 수 있지만, 보통 입력 순서와 비슷합니다.
# Polars는 빠른 처리를 위해 순서를 신경 쓰지 않습니다.
# → 일관된 결과를 보려면 .sort()를 명시적으로 붙여야 합니다.

print("=== [3] 부서 + 도시별 인원수 ===")
dept_city = df.group_by(["department", "city"]).agg(
    pl.len().alias("인원수")
).sort(["department", "city"])
# .sort(["컬럼1", "컬럼2"]) → 여러 컬럼 기준으로 오름차순 정렬
print(dept_city)
