# 프로젝트 기획서 - Python Pandas → Polars 마이그레이션 가이드

작성일: 2026-05-05
작성자: 프로젝트 기획자

---

## 1. 프로젝트 개요

### 배경
- Pandas는 Python 데이터 분석의 표준 라이브러리이지만, 대용량 데이터 처리 시 성능 한계가 존재한다.
- Polars는 Rust 기반으로 설계된 고성능 데이터프레임 라이브러리로, Pandas 대비 최대 10~100배 빠른 처리 속도를 제공한다.
- 실무에서 Pandas → Polars 전환 시 문법 차이로 인한 학습 비용이 발생한다.

### 목표
- Pandas의 주요 기능을 Polars로 1:1 대응하는 예시 코드를 제공한다.
- 각 예시에 상세한 주석을 달아 신입/주니어 개발자도 이해할 수 있도록 한다.
- 실제 데이터를 활용한 실습 예제를 제공한다.

---

## 2. 기능 목록 (예시 코드 주제)

| 번호 | 카테고리 | 내용 | 난이도 |
|------|----------|------|--------|
| 01 | 기본 조작 | DataFrame 생성, 읽기/쓰기 (CSV, JSON) | 초급 |
| 02 | 데이터 선택 | 컬럼 선택, 행 필터링, 조건 검색 | 초급 |
| 03 | 데이터 변환 | 컬럼 추가/삭제, 타입 변환, rename | 초급 |
| 04 | 집계 연산 | groupby, agg, sum/mean/count | 중급 |
| 05 | 결측값 처리 | null 탐지, 채우기, 제거 | 중급 |
| 06 | 정렬 및 순위 | sort, rank | 중급 |
| 07 | 조인 연산 | inner/left/right/outer join | 중급 |
| 08 | 문자열 처리 | str 메서드, 정규식 | 고급 |
| 09 | 날짜/시간 처리 | datetime 파싱, 연산, 포맷 | 고급 |
| 10 | 성능 비교 | Pandas vs Polars 처리 시간 벤치마크 | 고급 |

---

## 3. 기술 스택

| 구분 | 기술 | 선택 이유 |
|------|------|-----------|
| 언어 | Python 3.11+ | 안정적인 버전, 타입힌트 개선 |
| 데이터 처리 (기존) | Pandas 2.x | 마이그레이션 대상 |
| 데이터 처리 (신규) | Polars 1.x | 고성능, Rust 기반 |
| 실행 환경 | venv | 가상환경 격리 |
| 테스트 | pytest | Python 표준 테스트 프레임워크 |
| 데이터 | CSV / 직접 생성 | 예시 데이터 |

---

## 4. 프로젝트 구조

```
python_polas_20260505/
├── src/
│   ├── pandas_examples/     # Pandas 기존 코드 예시
│   │   ├── 01_basic.py
│   │   ├── 02_select.py
│   │   ├── ...
│   ├── polars_examples/     # Polars 전환 코드 예시
│   │   ├── 01_basic.py
│   │   ├── 02_select.py
│   │   ├── ...
│   └── benchmark/           # 성능 비교
│       └── 10_benchmark.py
├── data/                    # 예시 데이터
│   └── sample.csv
├── tests/                   # pytest 테스트
│   └── test_examples.py
├── docs/
│   ├── planning.md          # 이 파일
│   ├── errors/              # 에러 기록
│   ├── test_results/        # 테스트 결과
│   └── changelog.md         # 변경 이력
├── README.md
├── process_personal.md
├── requirements.txt
└── .gitignore
```

---

## 5. 마일스톤

| 단계 | 내용 | 산출물 |
|------|------|--------|
| 1단계 | 기획 완성 | planning.md |
| 2단계 | 환경 구성 + 기본 예시 (01~03) | src/, requirements.txt |
| 3단계 | 중급 예시 (04~07) | src/ 추가 |
| 4단계 | 고급 예시 (08~10) + 벤치마크 | benchmark/ |
| 5단계 | 테스트 + 문서화 | tests/, README.md |

---

## 6. 성공 기준

- 각 예시 코드가 오류 없이 실행된다.
- Pandas 코드와 Polars 코드가 동일한 결과를 반환한다.
- 주석만 읽어도 코드 흐름을 이해할 수 있다.
- 벤치마크에서 Polars가 Pandas 대비 성능 향상을 수치로 확인한다.
