"""
[Polars] 06. 정렬 - sort
Pandas 대응 파일: src/pandas_examples/06_sort.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/06_sort.py

■ Pandas와 다른 점 (핵심 요약)
    - sort_values()  →  sort()  (메서드명 변경)
    - ascending=False  →  descending=True  (논리가 반전됨! 주의)
    - na_position="first"  →  nulls_last=False
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])


# =====================================================
# 1. 단일 컬럼 정렬
# =====================================================

# Pandas: df.sort_values("salary", ascending=False)
# Polars: df.sort("salary", descending=True)
#
# ⚠️ 주의: ascending(올라가는) ↔ descending(내려가는) 은 반대 개념입니다.
#   Pandas ascending=False  = 내림차순
#   Polars descending=True  = 내림차순
# 둘 다 같은 결과지만 파라미터 이름과 값이 반대라서 헷갈리기 쉽습니다.

print("=== [1] 연봉 내림차순 정렬 ===")
print(df.sort("salary", descending=True).select(["name", "salary"]))
print()


# =====================================================
# 2. 다중 컬럼 정렬
# =====================================================

# Pandas: sort_values(["col1","col2"], ascending=[True, False])
# Polars: sort(["col1","col2"], descending=[False, True])
#
# 리스트로 각 컬럼의 정렬 방향을 지정하는 방식은 동일합니다.
# ascending → descending 으로 값만 반전하면 됩니다.

print("=== [2] 부서 오름차순, 연봉 내림차순 ===")
print(
    df.sort(["department", "salary"], descending=[False, True])
    .select(["name", "department", "salary"])
)
print()


# =====================================================
# 3. null 위치 지정
# =====================================================

# Pandas: na_position="first"  → null을 맨 앞
# Polars: nulls_last=False     → null을 맨 앞 (False = 마지막이 아님 = 맨 앞)
#
# nulls_last 파라미터:
#   True  → null을 맨 뒤 (기본값)
#   False → null을 맨 앞

print("=== [3] null을 맨 앞에 두고 연봉 오름차순 정렬 ===")
print(df.sort("salary", descending=False, nulls_last=False).select(["name", "salary"]))
