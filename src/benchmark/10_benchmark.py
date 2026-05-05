"""
[벤치마크] 10. Pandas vs Polars 처리 시간 비교

대용량 데이터를 직접 생성하여 동일 작업의 처리 시간을 측정한다.
- 테스트 작업: groupby 집계, 필터링, 조인
"""

import time
import pandas as pd
import polars as pl
import random

# ─────────────────────────────────────────────
# 테스트 데이터 생성 (100만 행)
# ─────────────────────────────────────────────
N = 1_000_000
random.seed(42)

data = {
    "id": list(range(N)),
    "name": [f"user_{i}" for i in range(N)],
    "age": [random.randint(20, 60) for _ in range(N)],
    "salary": [random.randint(2000000, 10000000) for _ in range(N)],
    "department": [random.choice(["개발", "기획", "관리", "마케팅"]) for _ in range(N)],
    "city": [random.choice(["서울", "부산", "대전", "인천", "광주"]) for _ in range(N)],
}

print(f"테스트 데이터: {N:,}행")
print()

# ─────────────────────────────────────────────
# Pandas DataFrame 생성
# ─────────────────────────────────────────────
df_pd = pd.DataFrame(data)
df_pl = pl.DataFrame(data)

# ─────────────────────────────────────────────
# 벤치마크 1: groupby 집계
# ─────────────────────────────────────────────
print("=== 벤치마크 1: 부서별 평균 연봉 집계 ===")

start = time.time()
result_pd = df_pd.groupby("department")["salary"].mean().reset_index()
pd_time = time.time() - start
print(f"Pandas:  {pd_time:.4f}초")

start = time.time()
result_pl = df_pl.group_by("department").agg(pl.col("salary").mean())
pl_time = time.time() - start
print(f"Polars:  {pl_time:.4f}초")
print(f"속도 향상: {pd_time / pl_time:.1f}배")
print()

# ─────────────────────────────────────────────
# 벤치마크 2: 필터링
# ─────────────────────────────────────────────
print("=== 벤치마크 2: 서울 거주 + 연봉 500만원 이상 필터링 ===")

start = time.time()
result_pd = df_pd[(df_pd["city"] == "서울") & (df_pd["salary"] >= 5000000)]
pd_time = time.time() - start
print(f"Pandas:  {pd_time:.4f}초  ({len(result_pd):,}행)")

start = time.time()
result_pl = df_pl.filter((pl.col("city") == "서울") & (pl.col("salary") >= 5000000))
pl_time = time.time() - start
print(f"Polars:  {pl_time:.4f}초  ({len(result_pl):,}행)")
print(f"속도 향상: {pd_time / pl_time:.1f}배")
print()

# ─────────────────────────────────────────────
# 벤치마크 3: 다중 집계
# ─────────────────────────────────────────────
print("=== 벤치마크 3: 부서+도시 다중 groupby 집계 ===")

start = time.time()
result_pd = df_pd.groupby(["department", "city"]).agg(
    평균연봉=("salary", "mean"),
    인원수=("id", "count"),
    평균나이=("age", "mean"),
).reset_index()
pd_time = time.time() - start
print(f"Pandas:  {pd_time:.4f}초")

start = time.time()
result_pl = df_pl.group_by(["department", "city"]).agg([
    pl.col("salary").mean().alias("평균연봉"),
    pl.len().alias("인원수"),
    pl.col("age").mean().alias("평균나이"),
])
pl_time = time.time() - start
print(f"Polars:  {pl_time:.4f}초")
print(f"속도 향상: {pd_time / pl_time:.1f}배")
print()

print("=" * 40)
print("결론: Polars는 대용량 데이터에서 Pandas보다 빠른 처리 속도를 보인다.")
