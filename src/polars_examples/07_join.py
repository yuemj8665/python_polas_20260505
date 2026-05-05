"""
[Polars] 07. 조인 연산 - join (inner/left/full)
Pandas 대응 파일: src/pandas_examples/07_join.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/07_join.py

■ Pandas와 다른 점 (핵심 요약)
    - pd.merge(left, right, ...)  →  left.join(right, ...)  (메서드 방식으로 변경)
    - how="outer"  →  how="full"  (이름이 다름! 가장 자주 실수하는 부분)
    - inner, left, right 는 동일
"""

import polars as pl

employees = pl.DataFrame({
    "emp_id":  [1,      2,      3,      4,      5],
    "name":    ["김민준", "이서연", "박도현", "최유진", "정하윤"],
    "dept_id": [10,     20,     10,     30,     20],
})

departments = pl.DataFrame({
    "dept_id":   [10,   20,   40],
    "dept_name": ["개발", "기획", "마케팅"],
})


# =====================================================
# 1. inner join
# =====================================================

# Pandas: pd.merge(employees, departments, on="dept_id", how="inner")
# Polars: employees.join(departments, on="dept_id", how="inner")
#
# 가장 큰 차이:
# Pandas → 함수(pd.merge)에 두 표를 인수로 전달
# Polars → 왼쪽 표의 메서드(.join)로 호출하고 오른쪽 표를 전달
# (메서드: 특정 객체에 속한 함수. 점(.) 뒤에 붙는 함수입니다.)

print("=== [1] inner join ===")
inner = employees.join(departments, on="dept_id", how="inner")
print(inner)
print()


# =====================================================
# 2. left join
# =====================================================

# Pandas: how="left"
# Polars: how="left"  → 동일합니다.

print("=== [2] left join ===")
left = employees.join(departments, on="dept_id", how="left")
print(left)
print()


# =====================================================
# 3. full outer join
# =====================================================

# ⚠️ 가장 자주 실수하는 부분!
# Pandas: how="outer"
# Polars: how="full"   ← "outer" 라고 쓰면 오류가 납니다!
#
# coalesce=True 란?
# full join 시 양쪽 표에 모두 있는 기준 컬럼(dept_id)을
# 하나로 합쳐서 표시합니다. (중복 방지)
# coalesce=False 로 하면 dept_id, dept_id_right 처럼 양쪽이 다 나옵니다.

print("=== [3] full outer join ===")
full = employees.join(departments, on="dept_id", how="full", coalesce=True)
print(full)
