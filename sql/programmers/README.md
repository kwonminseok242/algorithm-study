# 프로그래머스 SQL 고득점 Kit

문법은 [SQL 문법 정리](../SQL_문법.md)에 모아 두었다.

푼 문제는 [SQL 체크리스트](../meta/SQL_체크리스트.md)에서 `[x]`로 표시한다. 그다음 저장소 루트에서 `python3 update_progress.py`를 실행하면 체크리스트·파트 README·루트 README 진행률이 맞춰진다.

문제마다 해당 파트 안에 문제 이름 폴더를 두고, `solution.sql`에 내 풀이와 메모(틀린 이유, 접근 방법)를 함께 적는다. 문제 이름의 `/`는 폴더 이름에서 `_`로 바꾼다. 목록의 번호는 파트 안에서 매긴 순서이고(푸는 순서다), 폴더 이름에는 넣지 않는다.

```text
select/문제 이름/solution.sql
```

| 파트 | 출제 빈도 | 평균 점수 | 문제 수 |
|---|---|---|---|
| [SELECT](select/README.md) | 낮음 | 높음 | 33 |
| [SUM, MAX, MIN](sum_max_min/README.md) | 보통 | 높음 | 10 |
| [GROUP BY](group_by/README.md) | 보통 | 보통 | 24 |
| [IS NULL](is_null/README.md) | 낮음 | 보통 | 8 |
| [JOIN](join/README.md) | 높음 | 낮음 | 12 |
| [String, Date](string_date/README.md) | 낮음 | 낮음 | 19 |

JOIN이 출제 빈도가 높고 평균 점수가 낮다. SELECT로 쿼리 작성 순서에 익숙해진 뒤, GROUP BY와 JOIN에 시간을 더 둔다.
