"""
[Polars] 07. 조인 연산 - join (inner/left/right/full)
Pandas 대응 파일: src/pandas_examples/07_join.py

[핵심 차이점]
- Polars는 df.join()을 사용한다. (Pandas의 pd.merge() 함수 대신 메서드 방식)
- how 파라미터 값이 일부 다르다:
    Pandas: "outer"  → Polars: "full"
    Pandas: "right"  → Polars: "right" (동일)
    Pandas: "inner"  → Polars: "inner" (동일)
    Pandas: "left"   → Polars: "left"  (동일)
- on= 대신 on=, left_on=, right_on= 사용 가능 (동일)
"""

import polars as pl

employees = pl.DataFrame({
    "emp_id": [1, 2, 3, 4, 5],
    "name": ["김민준", "이서연", "박도현", "최유진", "정하윤"],
    "dept_id": [10, 20, 10, 30, 20],
})

departments = pl.DataFrame({
    "dept_id": [10, 20, 40],
    "dept_name": ["개발", "기획", "마케팅"],
})

# ─────────────────────────────────────────────
# 1. inner join
# [Pandas]  pd.merge(left, right, on="dept_id", how="inner")
# [Polars]  left.join(right, on="dept_id", how="inner")
# → Polars는 왼쪽 DataFrame에 메서드로 호출한다.
# ─────────────────────────────────────────────
print("=== [1] inner join ===")
inner = employees.join(departments, on="dept_id", how="inner")
print(inner)
print()

# ─────────────────────────────────────────────
# 2. left join
# [Pandas]  how="left"
# [Polars]  how="left"  (동일)
# ─────────────────────────────────────────────
print("=== [2] left join ===")
left = employees.join(departments, on="dept_id", how="left")
print(left)
print()

# ─────────────────────────────────────────────
# 3. full outer join
# [Pandas]  how="outer"
# [Polars]  how="full"   ← 주의: "outer" 아님!
# → coalesce=False: 조인 키 컬럼을 양쪽 다 보존한다.
# ─────────────────────────────────────────────
print("=== [3] full outer join ===")
full = employees.join(departments, on="dept_id", how="full", coalesce=True)
print(full)
