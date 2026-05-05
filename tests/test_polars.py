"""
Polars 예시 코드 테스트 (Python 3.11 + Polars 1.x 환경)
실행: venv_polars/bin/pytest tests/test_polars.py -v
"""

import pytest
import polars as pl


@pytest.fixture
def sample_data():
    return {
        "name": ["김민준", "이서연", "박도현", "최유진", "정하윤"],
        "age": [28, 34, 41, 26, 30],
        "city": ["서울", "부산", "서울", "인천", "서울"],
        "salary": [3500000, 4800000, 6200000, None, 3800000],
        "department": ["개발", "기획", "관리", "개발", "개발"],
    }


@pytest.fixture
def df(sample_data):
    return pl.DataFrame(sample_data)


class TestBasic:
    def test_shape(self, df):
        assert df.shape == (5, 5)

    def test_columns(self, df):
        assert df.columns == ["name", "age", "city", "salary", "department"]

    def test_csv_roundtrip(self, df, tmp_path):
        path = str(tmp_path / "test.csv")
        df.write_csv(path)
        df2 = pl.read_csv(path, null_values=[""])
        assert df2.shape == df.shape


class TestSelect:
    def test_filter_city_seoul(self, df):
        result = df.filter(pl.col("city") == "서울")
        assert len(result) == 3

    def test_filter_isin(self, df):
        result = df.filter(pl.col("department").is_in(["개발", "기획"]))
        assert len(result) == 4

    def test_multi_column_select(self, df):
        result = df.select(["name", "age"])
        assert result.columns == ["name", "age"]


class TestTransform:
    def test_add_column(self, df):
        df2 = df.with_columns((pl.col("salary") / 10000).alias("salary_만원"))
        assert "salary_만원" in df2.columns

    def test_rename(self, df):
        df2 = df.rename({"name": "이름"})
        assert "이름" in df2.columns
        assert "name" not in df2.columns

    def test_conditional_column(self, df):
        df2 = df.with_columns(
            pl.when(pl.col("age") >= 40)
            .then(pl.lit("시니어"))
            .otherwise(pl.lit("주니어"))
            .alias("is_senior")
        )
        senior_row = df2.filter(pl.col("age") >= 40)["is_senior"][0]
        assert senior_row == "시니어"


class TestGroupBy:
    def test_groupby_count(self, df):
        result = df.group_by("department").agg(pl.len().alias("count"))
        assert result["count"].sum() == 5

    def test_groupby_mean_salary(self, df):
        mean_val = df["salary"].mean()
        assert mean_val > 0


class TestNull:
    def test_null_count(self, df):
        assert df["salary"].null_count() == 1

    def test_drop_null_rows(self, df):
        result = df.drop_nulls(subset=["salary"])
        assert len(result) == 4

    def test_fill_null(self, df):
        mean_salary = df["salary"].mean()
        df2 = df.with_columns(pl.col("salary").fill_null(mean_salary))
        assert df2["salary"].null_count() == 0


class TestSort:
    def test_sort_ascending(self, df):
        result = df.sort("age")
        assert result[0]["name"][0] == "최유진"

    def test_sort_descending(self, df):
        result = df.sort("age", descending=True)
        assert result[0]["name"][0] == "박도현"
