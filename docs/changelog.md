# 변경 이력 (Changelog)

---

## [2026-05-05] 프로젝트 초기화

### 추가
- 프로젝트 디렉토리 구조 생성
- `docs/planning.md` - 기획서 작성
- `README.md` - 프로젝트 문서 작성
- `docs/changelog.md` - 변경 이력 파일 생성
- `process_personal.md` - 신입/주니어 개발자 설명서 생성

### 다음 단계
- Python 가상환경(venv) 구성
- requirements.txt 작성
- 예시 코드 작성 시작 (01_basic.py)

---

## [2026-05-05] 프로젝트 1차 완성

### 추가
- `venv/` - Python 3.12.1 가상환경 생성
- `requirements.txt` - Pandas 2.2.3, Polars 1.29.0, pytest 8.3.5, pyarrow 19.0.1
- `data/sample.csv` - 직원 예시 데이터 12행
- `src/pandas_examples/` - 01~07 예시 코드 (기본, 선택, 변환, groupby, null, 정렬, 조인)
- `src/polars_examples/` - 01~07 대응 예시 코드 (상세 주석 포함)
- `src/benchmark/10_benchmark.py` - 100만 행 Pandas vs Polars 벤치마크
- `tests/test_examples.py` - pytest 테스트 9개
- `process_personal.md` - 신입/주니어 개발자 상세 설명서
- `.gitignore` - venv, 캐시, CLAUDE.md, process_personal.md 제외

### 테스트 결과
- pytest 9개 전부 PASSED (0.54초)
- 벤치마크: 필터링 4.1배, 다중 groupby 4.7배 Polars 우위

---

## [2026-05-05] Python 버전 분리 환경 구성

### 변경
- 단일 `venv/` (Python 3.12) → `venv_pandas/` (Python 3.7) + `venv_polars/` (Python 3.11) 분리
- `requirements.txt` → `requirements_pandas.txt` + `requirements_polars.txt` 분리
- Pandas 버전: 2.2.3 → **1.3.5** (Python 3.7 호환 최신 버전)
- `tests/test_examples.py` → `tests/test_pandas.py` + `tests/test_polars.py` 분리

### 추가
- Python 3.7.17, 3.11.13 pyenv 설치

### 테스트 결과
- Pandas 환경 (Python 3.7): 16 PASSED / 0.23초
- Polars 환경 (Python 3.11): 16 PASSED / 0.16초
