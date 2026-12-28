# Java — 코드트리 개념·풀이

코드트리로 Java를 공부하면서 몰랐던 개념과 문제 풀이를 정리합니다.
파트 구분은 [Trail_map.md](../Trail_map.md)의 Trail / Chapter 순서를 그대로 따릅니다.
파이썬으로 이미 푼 내용이 많아서, 필요한 곳에는 **파이썬과 비교**를 같이 적었습니다.
섹션마다 확인 문제가 있습니다 (해설은 접혀 있음).

문제 풀이는 Python과 같은 문제 폴더 이름(`trailN/문제이름/`)으로 미러합니다.

## 진행 계획 (`meta/`)

- [Java 학습 계획 v1.md](meta/Java%20학습%20계획%20v1.md) — Trail1부터 · **평일 1시간** · 주말 쉼
- [오늘 할 일.md](meta/오늘%20할%20일.md)
- [데일리 체크인 프롬프트.md](meta/데일리%20체크인%20프롬프트.md)
- [Java_Trail1_체크리스트.md](meta/Java_Trail1_체크리스트.md)
- 진행률 갱신: 저장소 루트에서 `python3 update_progress.py`

## Trail 1. 프로그래밍 기초

- [Ch1. 출력](trail1_notes/ch1_출력.md) — 코드 기본 틀(`class Main`, `main`, `import`), 타입(`int`/`Integer`, `char`/`String`, `==`/`.equals()`), 이스케이프 문자, `printf` 형식 출력
- [Ch2. 입출력](trail1_notes/ch2_입출력.md) — `Scanner`, `nextInt()` / `next()` / `nextLine()`, 토큰·커서, `Integer.parseInt`
- [Ch5. 단순 반복문](trail1_notes/ch5_단순반복문.md) — 향상된 for문 `for (int x : arr)`, Python ↔ Java 대응표
- [Ch7. 1차원 배열](trail1_notes/ch7_1차원배열.md) — 배열 선언·생성 `new int[n]`, `static` / `final`, `Math.max`, 1-based `n + 1`, `length` vs `size()`
- [Ch9. 문자열](trail1_notes/ch9_문자열.md) — `charAt`, `Character.isDigit` / `isLetter`

풀이: [trail1](trail1)

## Trail 2. 프로그래밍 연습

- [Ch1. 함수](trail2_notes/ch1_함수.md) — 변수의 위치와 스코프

풀이: [trail2](trail2)

## Trail 5. 알고리즘 기본

- [Ch1. 중급 자료구조](trail5_notes/ch1_중급자료구조.md) — `HashMap` 메서드 총정리, 역방향 맵, `map.values()`, 풀어본 문제 패턴

풀이: [trail5](trail5)
