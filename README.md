# Python Pandas → Polars 마이그레이션 가이드

## 4-1. 프로젝트 개요

Pandas로 작성된 Python 데이터 처리 코드를 **Polars**로 전환하는 방법을 예시 코드와 상세 주석으로 설명하는 학습용 프로젝트입니다.

Polars는 Rust 기반의 고성능 데이터프레임 라이브러리로, 대용량 데이터 처리 시 Pandas 대비 최대 10~100배 빠른 성능을 제공합니다.

이 프로젝트는 실무 마이그레이션 시나리오를 반영하여 **Python 버전까지 함께 업그레이드**하는 상황을 전제합니다.

| 구분 | 기존 (Pandas) | 신규 (Polars) |
|------|--------------|--------------|
| Python 버전 | **3.7** | **3.11** |
| 라이브러리 | Pandas 1.3.5 | Polars 1.29.0 |
| 가상환경 | `venv_pandas/` | `venv_polars/` |
| 요구사항 파일 | `requirements_pandas.txt` | `requirements_polars.txt` |

---

## 4-2. 프로젝트 구조

```
python_polas_20260505/
├── src/
│   ├── pandas_examples/     # Pandas 예시 코드 (Python 3.7 기준)
│   │   ├── 01_basic.py      # DataFrame 생성, CSV 읽기/쓰기
│   │   ├── 02_select.py     # 컬럼 선택, 행 필터링
│   │   ├── 03_transform.py  # 컬럼 추가/삭제/변환
│   │   ├── 04_groupby.py    # 집계 연산
│   │   ├── 05_null.py       # 결측값 처리
│   │   ├── 06_sort.py       # 정렬
│   │   └── 07_join.py       # 조인
│   ├── polars_examples/     # Polars 대응 코드 (Python 3.11 기준)
│   │   └── (01~07 동일 구성)
│   └── benchmark/
│       └── 10_benchmark.py  # Pandas vs Polars 성능 비교
├── data/
│   └── sample.csv           # 예시 직원 데이터 (12행)
├── tests/
│   ├── test_pandas.py       # Pandas 테스트 (venv_pandas로 실행)
│   └── test_polars.py       # Polars 테스트 (venv_polars로 실행)
├── docs/
│   ├── planning.md          # 기획서
│   ├── errors/              # 에러 및 해결 기록
│   ├── test_results/        # 테스트 결과 누적
│   └── changelog.md         # 변경 이력
├── venv_pandas/             # Python 3.7 가상환경 (Pandas용)
├── venv_polars/             # Python 3.11 가상환경 (Polars용)
├── requirements_pandas.txt
├── requirements_polars.txt
├── README.md
└── .gitignore
```

---

## 4-3. 데이터베이스 구조

본 프로젝트는 DB를 사용하지 않습니다. 데이터는 `data/` 폴더의 CSV 파일 또는 코드 내 직접 생성 방식으로 제공됩니다.

---

## 4-4. 사용 기술 및 선택 이유

| 기술 | 버전 | 선택 이유 |
|------|------|-----------|
| Python (Pandas 환경) | **3.7** | 레거시 환경 재현 (EOL이지만 실무 레거시 코드베이스 기준) |
| Python (Polars 환경) | **3.11** | 안정적인 LTS 버전, 타입힌트/성능 개선 |
| Pandas | 1.3.5 | Python 3.7을 지원하는 마지막 안정 버전 |
| Polars | 1.29.0 | Rust 기반 고성능, 멀티스레드, Lazy 평가 |
| pytest | 7.4.4 (pandas) / 8.3.5 (polars) | 각 Python 버전에 호환되는 최신 버전 |
| pyenv | - | 여러 Python 버전 관리 |

---

## 4-5. 설치 및 실행 방법

> 사전 요구사항: `pyenv` 설치 필요

### 1. Python 버전 설치 (pyenv)

```bash
pyenv install 3.7.17
pyenv install 3.11.13
```

### 2. 가상환경 생성

```bash
# Pandas용 (Python 3.7)
~/.pyenv/versions/3.7.17/bin/python3 -m venv venv_pandas

# Polars용 (Python 3.11)
~/.pyenv/versions/3.11.13/bin/python3 -m venv venv_polars
```

### 3. 의존성 설치

```bash
venv_pandas/bin/pip install -r requirements_pandas.txt
venv_polars/bin/pip install -r requirements_polars.txt
```

### 4. 예시 코드 실행

```bash
# Pandas 예시 (Python 3.7)
venv_pandas/bin/python src/pandas_examples/01_basic.py

# Polars 예시 (Python 3.11)
venv_polars/bin/python src/polars_examples/01_basic.py
```

### 5. 테스트 실행

```bash
# Pandas 테스트 (Python 3.7)
venv_pandas/bin/pytest tests/test_pandas.py -v

# Polars 테스트 (Python 3.11)
venv_polars/bin/pytest tests/test_polars.py -v
```

### 6. 벤치마크 실행

```bash
# 벤치마크는 두 라이브러리를 모두 필요로 하므로 별도 환경 필요
# 또는 하나의 환경에 두 패키지 설치 후 실행
venv_polars/bin/pip install pandas==1.3.5 numpy==1.21.6
venv_polars/bin/python src/benchmark/10_benchmark.py
```

---

## 4-6. 에러 모음

> 발생한 에러는 `docs/errors/` 폴더에 기록됩니다.

| 날짜 | 에러 | 해결 방법 | 링크 |
|------|------|-----------|------|
| 2026-05-05 | `ModuleNotFoundError: No module named 'polars'` (pandas 환경에서 통합 테스트 실행 시) | 테스트 파일을 `test_pandas.py` / `test_polars.py` 로 분리 | [상세](docs/errors/error_log.md) |
