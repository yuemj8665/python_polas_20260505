"""
[Polars] 06. 정렬 - sort
Pandas 대응 파일: src/pandas_examples/06_sort.py

[핵심 차이점]
- Polars는 sort()를 사용한다. (Pandas의 sort_values() 대신)
- descending 파라미터: True=내림차순 (Pandas의 ascending=False와 반대 논리)
- nulls_last 파라미터로 null 위치를 명시한다.
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])

# ─────────────────────────────────────────────
# 1. 단일 컬럼 정렬
# [Pandas]  df.sort_values("salary", ascending=False)
# [Polars]  df.sort("salary", descending=True)
# → ascending=False → descending=True (논리가 반전됨에 주의)
# ─────────────────────────────────────────────
print("=== [1] 연봉 내림차순 정렬 ===")
print(df.sort("salary", descending=True).select(["name", "salary"]))
print()

# ─────────────────────────────────────────────
# 2. 다중 컬럼 정렬
# [Pandas]  sort_values(["department","salary"], ascending=[True, False])
# [Polars]  sort(["department","salary"], descending=[False, True])
# → 리스트로 각 컬럼별 정렬 방향을 지정하는 방식은 동일하다.
# ─────────────────────────────────────────────
print("=== [2] 부서 오름차순, 연봉 내림차순 ===")
print(
    df.sort(["department", "salary"], descending=[False, True])
    .select(["name", "department", "salary"])
)
print()

# ─────────────────────────────────────────────
# 3. null 처리 옵션
# [Pandas]  sort_values("salary", na_position="first")
# [Polars]  sort("salary", nulls_last=False)
# → nulls_last=False → null을 맨 앞에 배치
# → nulls_last=True  → null을 맨 뒤에 배치 (기본값)
# ─────────────────────────────────────────────
print("=== [3] null을 맨 앞에 두고 연봉 정렬 ===")
print(df.sort("salary", descending=False, nulls_last=False).select(["name", "salary"]))
