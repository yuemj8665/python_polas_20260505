"""
[Pandas] 07. 조인 연산 - merge (inner/left/outer)

■ 이 파일을 실행하려면:
    venv_pandas/bin/python src/pandas_examples/07_join.py
"""

import pandas as pd


# =====================================================
# 조인(Join)이란?
# =====================================================
# 두 개의 표를 공통된 값(키)을 기준으로 합치는 연산입니다.
# SQL의 JOIN, 엑셀의 VLOOKUP과 같은 개념입니다.
#
# 예) 직원 테이블과 부서 테이블을 dept_id(부서 번호) 기준으로 합치면
#     직원 이름 + 부서명을 한 표에서 볼 수 있습니다.
# =====================================================

# 직원 데이터: emp_id, name, dept_id
employees = pd.DataFrame({
    "emp_id":  [1,      2,      3,      4,      5],
    "name":    ["김민준", "이서연", "박도현", "최유진", "정하윤"],
    "dept_id": [10,     20,     10,     30,     20],
    # dept_id 30은 departments 테이블에 없습니다. (조인 결과에서 어떻게 처리되는지 확인)
})

# 부서 데이터: dept_id, dept_name
# dept_id 40(마케팅)은 employees에 없습니다.
departments = pd.DataFrame({
    "dept_id":   [10,   20,   40],
    "dept_name": ["개발", "기획", "마케팅"],
})


# =====================================================
# 1. inner join (교집합)
# =====================================================

# 양쪽 표 모두에 있는 키(dept_id)만 결과에 포함됩니다.
# employees의 dept_id=30 → departments에 없음 → 제외
# departments의 dept_id=40 → employees에 없음 → 제외

print("=== [1] inner join ===")
inner = pd.merge(employees, departments, on="dept_id", how="inner")
# pd.merge(왼쪽표, 오른쪽표, on="기준컬럼", how="조인방식")
# on="dept_id" → 두 표에서 dept_id 컬럼을 기준으로 합침
print(inner)
print()


# =====================================================
# 2. left join (왼쪽 기준)
# =====================================================

# 왼쪽 표(employees)의 모든 행을 유지합니다.
# 오른쪽에서 매칭되지 않으면 NaN으로 채웁니다.
# employees의 dept_id=30 → departments에 없음 → dept_name이 NaN

print("=== [2] left join ===")
left = pd.merge(employees, departments, on="dept_id", how="left")
print(left)
print()


# =====================================================
# 3. outer join (합집합)
# =====================================================

# 양쪽 표의 모든 행을 포함합니다.
# 한쪽에만 있는 경우 빠진 쪽은 NaN으로 채웁니다.
# employees의 dept_id=30 → departments에 없음 → dept_name NaN
# departments의 dept_id=40 → employees에 없음 → emp_id, name NaN

print("=== [3] outer join (full outer) ===")
outer = pd.merge(employees, departments, on="dept_id", how="outer")
print(outer)
