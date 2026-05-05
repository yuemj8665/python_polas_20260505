"""
[Polars] 02. 데이터 선택 - 컬럼 선택, 행 필터링, 조건 검색
Pandas 대응 파일: src/pandas_examples/02_select.py

■ 이 파일을 실행하려면:
    venv_polars/bin/python src/polars_examples/02_select.py

■ Pandas와 다른 점 (핵심 요약)
    - 컬럼 선택: df[["컬럼"]]  →  df.select(["컬럼"])
    - 행 필터링: df[조건]       →  df.filter(pl.col("컬럼") 조건)
    - 컬럼 참조: df["컬럼"]     →  pl.col("컬럼")  (표현식 방식)
    - loc/iloc 없음             →  filter + select + head 조합으로 대체
"""

import polars as pl

df = pl.read_csv("data/sample.csv", null_values=[""])


# =====================================================
# 1. 단일 컬럼 선택
# =====================================================

# Polars도 df["컬럼명"] 으로 단일 컬럼을 꺼낼 수 있습니다.
# 결과는 Series 입니다. (Pandas와 동일한 개념)
print("=== [1] 단일 컬럼 선택 (Series 반환) ===")
print(df["name"])
print()

# Polars 고유 방법: df.select("컬럼명")
# select() 는 항상 DataFrame을 반환합니다.
# Pandas에서 df[["컬럼명"]] (이중 대괄호) 과 같은 결과입니다.
print("=== [1-b] 단일 컬럼 선택 (DataFrame 유지) ===")
print(df.select("name"))
print()


# =====================================================
# 2. 다중 컬럼 선택
# =====================================================

# df.select(["컬럼1", "컬럼2", "컬럼3"]) 로 여러 컬럼을 선택합니다.
# Pandas: df[["name", "age", "salary"]]
# Polars: df.select(["name", "age", "salary"])
print("=== [2] 다중 컬럼 선택 ===")
print(df.select(["name", "age", "salary"]))
print()


# =====================================================
# 3. 행 필터링 (조건 검색)
# =====================================================

# Polars에서 행 필터링은 df.filter() 메서드를 사용합니다.
# 그리고 컬럼을 참조할 때 pl.col("컬럼명") 이라는 표현식을 씁니다.

# pl.col("city") 란?
# "city 컬럼을 가리키는 표현식 객체"를 만드는 것입니다.
# Pandas의 df["city"] 와 비슷하지만,
# 실제 데이터가 아닌 '어떤 컬럼을 어떻게 처리할지'를 기술하는 설계도입니다.
# Polars는 이 설계도를 받아 내부적으로 최적화해서 실행합니다.

print("=== [3] 서울 거주자 필터링 ===")
# Pandas: df[df["city"] == "서울"]
# Polars: df.filter(pl.col("city") == "서울")
seoul_df = df.filter(pl.col("city") == "서울")
print(seoul_df)
print()

# 여러 조건: & (AND), | (OR), ~ (NOT) 사용 방법은 Pandas와 동일합니다.
# 각 조건을 괄호 () 로 감싸야 합니다.
print("=== [3-b] 연봉 400만원 이상 + 서울 거주자 ===")
high_salary_seoul = df.filter(
    (pl.col("salary") >= 4000000) & (pl.col("city") == "서울")
)
print(high_salary_seoul)
print()


# =====================================================
# 4. 위치 기반 선택 (Polars에는 iloc 없음)
# =====================================================

# Pandas의 iloc[:3, :3] 대신, head() 와 select() 를 조합합니다.
# df.head(3)  → 처음 3행 선택
# df.columns[:3]  → 컬럼 목록에서 처음 3개 선택 (슬라이싱)
print("=== [4] 처음 3행, 처음 3열 ===")
print(df.head(3).select(df.columns[:3]))
print()


# =====================================================
# 5. is_in() - 특정 값 목록에 포함되는 행 선택
# =====================================================

# Pandas: df["department"].isin(["개발", "기획"])
# Polars: pl.col("department").is_in(["개발", "기획"])
# 차이: isin → is_in (언더스코어 _ 추가됨)
print("=== [5] 개발 또는 기획 부서 ===")
dev_plan = df.filter(pl.col("department").is_in(["개발", "기획"]))
print(dev_plan)
