# algorithm-study

코딩테스트를 준비하면서, 막힌 개념과 풀이 코드를 남겨 두는 저장소입니다.

## 성장

### 2026.10 시작
출력과 입출력부터 시작했습니다.  
Python으로 Trail 1을 완료했고, Trail 2에서는 함수, 정렬, 격자 시뮬레이션을 진행했습니다.  
같은 범위를 Java로 다시 풀고 있습니다.  
막힌 개념은 노트에 남기고, 다음날 다시 풀어 확인합니다.  
취업과 개발 실력은 이 기록을 쌓은 결과로 봅니다.

### 2026.12
Python Trail 1은 완료한 상태입니다.  
Trail 2는 함수와 격자 시뮬레이션을 진행 중입니다.  
Java는 Trail 1 조건문까지 마쳤고, 지금은 반복문을 풀고 있습니다.  
SQL과 프로그래머스 문제도 함께 진행합니다.

## 진행률

> 진행률은 각 체크리스트의 `[x]` 개수입니다. 분모는 코드트리 커리큘럼·SQL 고득점 Kit 문제 수입니다.  
> [Python Trail 1](codetree/python/meta/Python_Trail1_체크리스트.md) · [Python Trail 2](codetree/python/meta/Python_Trail2_체크리스트.md) · [Java Trail 1](codetree/java/meta/Java_Trail1_체크리스트.md) · [SQL](sql/meta/SQL_체크리스트.md)  
> 체크한 뒤 `python3 update_progress.py`를 실행하면 아래 숫자가 맞춰집니다.

### Python

**Trail 1** `████████████████████` **396/396** (100%)  
[체크리스트](codetree/python/meta/Python_Trail1_체크리스트.md) 기준 · 전체 완료

<progress value="396" max="396"></progress>

**Trail 2** `█████████░░░░░░░░░░░` **105/241** (44%)  
[체크리스트](codetree/python/meta/Python_Trail2_체크리스트.md) 기준 · Ch1 · Ch2 · Ch3 · Ch4 · Ch5 진행

<progress value="105" max="241"></progress>

### Java

**Trail 1** `███████░░░░░░░░░░░░░` **147/396** (37%)  
[체크리스트](codetree/java/meta/Java_Trail1_체크리스트.md) 기준 · Ch1~Ch4 완료 · Ch5 진행

<progress value="147" max="396"></progress>

### SQL

**고득점 Kit** `███░░░░░░░░░░░░░░░░░` **15/106** (14%)  
[체크리스트](sql/meta/SQL_체크리스트.md) 기준 · SELECT 진행

<progress value="15" max="106"></progress>

| 트랙 | 상태 | 비고 |
|---|---|---|
| Python Trail 1 | 396/396 (100%) | 전체 완료 |
| Python Trail 2 | 105/241 (44%) | Ch1 · Ch2 · Ch3 · Ch4 · Ch5 진행 |
| Python Trail 3~5 | 맛보기 | 풀이 일부만 |
| Java Trail 1 | 147/396 (37%) | Ch1~Ch4 완료 · Ch5 진행 |
| SQL 고득점 Kit | 15/106 (14%) | SELECT 진행 |
| 프로그래머스 | 병행 | `프로그래머스/` |

## 디렉터리

```text
codetree/
  Trail_map.md             코드트리 Trail 전체 맵
  python/                  Python 노트·풀이
    meta/                  Trail 체크리스트
    trail1_notes/ …        챕터별 개념 노트
    trail1/ …              문제별 풀이 (.py + README)
  java/                    Java 노트·풀이
    meta/                  학습 계획 · 오늘 할 일 · 체크인 프롬프트
    trail1_notes/ …        챕터별 개념 노트
    trail1/ …              문제별 풀이 (.java + README)
프로그래머스/               프로그래머스 문제 풀이
sql/
  SQL_문법.md              MySQL 조회 문법 정리
  meta/                    SQL 체크리스트
  programmers/             프로그래머스 SQL 고득점 Kit
update_progress.py         Python · Java · SQL 진행률 갱신
assets/                    README 이미지
```

> `company_coding_test/` · `STUDY_RETRO.md` 는 로컬 전용입니다.

### 코드트리 · Python

- 노트: [codetree/python](codetree/python)
- 진행률 원본: [Trail 1](codetree/python/meta/Python_Trail1_체크리스트.md) · [Trail 2](codetree/python/meta/Python_Trail2_체크리스트.md)
- Trail 1 개념: [trail1_notes](codetree/python/trail1_notes) · 풀이: [trail1](codetree/python/trail1)
- Trail 2 개념: [trail2_notes](codetree/python/trail2_notes) · 풀이: [trail2](codetree/python/trail2)
- 아침 정리: [아침정리_trail1-2.md](codetree/python/아침정리_trail1-2.md)

### 코드트리 · Java

- 노트·풀이: [codetree/java](codetree/java) · 운영 문서: [meta](codetree/java/meta)
- Trail 1 개념: [trail1_notes](codetree/java/trail1_notes) · 풀이: [trail1](codetree/java/trail1)
- 진행률 원본: [Java_Trail1_체크리스트.md](codetree/java/meta/Java_Trail1_체크리스트.md)

### SQL 노트

- 문법: [sql/SQL_문법.md](sql/SQL_문법.md)
- 체크리스트: [sql/meta/SQL_체크리스트.md](sql/meta/SQL_체크리스트.md)
- 문제 풀이: [sql/programmers](sql/programmers)
