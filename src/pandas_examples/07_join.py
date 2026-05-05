"""
[Pandas] 07. 조인 연산 - merge (inner/left/right/outer)
"""

import pandas as pd

# 직원 데이터
employees = pd.DataFrame({
    "emp_id": [1, 2, 3, 4, 5],
    "name": ["김민준", "이서연", "박도현", "최유진", "정하윤"],
    "dept_id": [10, 20, 10, 30, 20],
})

# 부서 데이터 (부서 30은 없음 → right에만 있는 케이스 생성)
departments = pd.DataFrame({
    "dept_id": [10, 20, 40],
    "dept_name": ["개발", "기획", "마케팅"],
})

# ─────────────────────────────────────────────
# 1. inner join
# - 양쪽에 모두 있는 키만 포함된다.
# ─────────────────────────────────────────────
print("=== [1] inner join ===")
inner = pd.merge(employees, departments, on="dept_id", how="inner")
print(inner)
print()

# ─────────────────────────────────────────────
# 2. left join
# - 왼쪽(employees) 전체 + 오른쪽에서 매칭된 것만 포함
# - 매칭 안 된 오른쪽 컬럼은 NaN
# ─────────────────────────────────────────────
print("=== [2] left join ===")
left = pd.merge(employees, departments, on="dept_id", how="left")
print(left)
print()

# ─────────────────────────────────────────────
# 3. outer join (full outer)
# - 양쪽 모두 포함, 없는 쪽은 NaN
# ─────────────────────────────────────────────
print("=== [3] outer join ===")
outer = pd.merge(employees, departments, on="dept_id", how="outer")
print(outer)
