# 에러 기록

---

## [2026-05-05] ModuleNotFoundError: No module named 'polars'

### 상황
Python 3.7 전용 환경(`venv_pandas`)에서 기존 `tests/test_examples.py`를 실행하려 할 때 발생.

### 에러 메시지
```
ImportError while importing test module 'tests/test_examples.py'
ModuleNotFoundError: No module named 'polars'
```

### 원인
`test_examples.py`가 `pandas`와 `polars`를 동시에 import하도록 작성되어 있었다.
`venv_pandas` 환경에는 `polars`가 설치되어 있지 않아 import 단계에서 실패.

### 해결 방법
테스트 파일을 환경별로 분리:
- `tests/test_pandas.py` → `venv_pandas`(Python 3.7)에서만 실행
- `tests/test_polars.py` → `venv_polars`(Python 3.11)에서만 실행
- 기존 `tests/test_examples.py` 삭제

### 교훈
두 라이브러리를 비교하는 테스트는 환경 분리 시 반드시 테스트 파일도 함께 분리해야 한다.
하나의 테스트 파일이 여러 라이브러리를 혼용하면 단일 환경에서 실행 불가.
