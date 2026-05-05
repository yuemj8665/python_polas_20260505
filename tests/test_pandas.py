"""
Pandas 예시 코드 테스트 (Python 3.7 + Pandas 1.3.x 환경)
실행: venv_pandas/bin/pytest tests/test_pandas.py -v
"""

import pytest
import pandas as pd
import numpy as np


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
    return pd.DataFrame(sample_data)


class TestBasic:
    def test_shape(self, df):
        assert df.shape == (5, 5)

    def test_columns(self, df):
        assert list(df.columns) == ["name", "age", "city", "salary", "department"]

    def test_csv_roundtrip(self, df, tmp_path):
        path = tmp_path / "test.csv"
        df.to_csv(path, index=False)
        df2 = pd.read_csv(path)
        assert df2.shape == df.shape


class TestSelect:
    def test_filter_city_seoul(self, df):
        result = df[df["city"] == "서울"]
        assert len(result) == 3

    def test_filter_isin(self, df):
        result = df[df["department"].isin(["개발", "기획"])]
        assert len(result) == 4

    def test_multi_column_select(self, df):
        result = df[["name", "age"]]
        assert list(result.columns) == ["name", "age"]


class TestTransform:
    def test_add_column(self, df):
        df2 = df.copy()
        df2["salary_만원"] = df2["salary"] / 10000
        assert "salary_만원" in df2.columns

    def test_rename(self, df):
        df2 = df.rename(columns={"name": "이름"})
        assert "이름" in df2.columns
        assert "name" not in df2.columns

    def test_conditional_column(self, df):
        df2 = df.copy()
        df2["is_senior"] = np.where(df2["age"] >= 40, "시니어", "주니어")
        assert df2[df2["age"] >= 40]["is_senior"].iloc[0] == "시니어"


class TestGroupBy:
    def test_groupby_count(self, df):
        result = df.groupby("department")["name"].count()
        assert result.sum() == 5

    def test_groupby_mean_salary(self, df):
        mean_val = df["salary"].mean()
        assert mean_val > 0


class TestNull:
    def test_null_count(self, df):
        assert df["salary"].isna().sum() == 1

    def test_drop_null_rows(self, df):
        result = df.dropna(subset=["salary"])
        assert len(result) == 4

    def test_fill_null(self, df):
        mean_salary = df["salary"].mean()
        df2 = df.fillna({"salary": mean_salary})
        assert df2["salary"].isna().sum() == 0


class TestSort:
    def test_sort_ascending(self, df):
        result = df.sort_values("age")
        assert result.iloc[0]["name"] == "최유진"

    def test_sort_descending(self, df):
        result = df.sort_values("age", ascending=False)
        assert result.iloc[0]["name"] == "박도현"
