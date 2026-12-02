# Write User Stories

[English](README.md)

Write User Stories는 거친 제품 아이디어를 사용자 여정, 얇은 릴리스
슬라이스, 테스트 가능한 사용자 스토리, 명시적인 미확정 사항으로 바꿉니다.
확인된 정보는 보존하고 가정과 후보 결정을 구분하며, 존재하지 않는 사용자
조사 결과나 제품 정책을 만들어내지 않습니다.

## 이런 사람과 상황에 적합합니다

다음 작업을 해야 하는 제품 관리자, 창업자, 디자이너, 엔지니어, 제품 개발
팀을 위한 스킬입니다.

- 제품 또는 웹앱 아이디어를 사용자 여정과 범위가 분명한 백로그로 바꾸기
- 납작한 기능 목록을 얇은 수직 릴리스 후보로 재구성하기
- 사용자 가치를 잃지 않고 너무 크거나 기술 계층 중심인 스토리 나누기
- 미정 정책은 그대로 드러내면서 관찰 가능한 인수 예시 만들기
- 3Cs, INVEST, Story Mapping, Example Mapping, Gherkin, QUS로 개별 스토리와
  스토리 묶음 검토하기

## 만들어 주는 결과

요청 범위에 따라 다음 결과를 만듭니다.

1. 제품이 만들어야 할 결과와 근거 수준을 표시한 사용자와 목표
2. 시간 순서로 정리한 스토리 맵
3. 얇은 릴리스 후보와 명시적인 MVP 경계
4. 간결한 사용자 스토리 카드
5. 관찰 가능한 인수 예시
6. 확인된 사실, 가정, 후보 결정, 미해결 질문

작업 흐름은 `Frame → Map → Slice → Write → Confirm → Review`입니다. 품질과
근거 처리 규칙은 [상세 작성 규칙](skills/write-user-stories/references/convention.md)을
참고하세요.

## 변환 예시

- [Before: 모호한 예약 웹앱 요청](examples/before.md)
- [After: 범위를 한정한 분석, 행동 목록, 미해결 질문](examples/after.md)

예시는 중복 요청, 선택 도중 닫힌 시간대, 네트워크 복구, 확인 상태, 결제,
취소 정책을 의도적으로 미정 상태로 남깁니다.

## 설치

```sh
git clone https://github.com/robfold/user-stories.git
mkdir -p ~/.agents/skills/
cp -R user-stories/skills/write-user-stories ~/.agents/skills/
```

## 사용

Codex 또는 호환되는 에이전트에서 스킬을 호출합니다.

```text
$write-user-stories 다음 제품 아이디어를 사용자 여정, 얇은 MVP 슬라이스,
테스트 가능한 사용자 스토리, 인수 예시, 명시적인 미확정 사항으로 바꿔줘: ...
```

## 시험

```sh
python3 -m unittest discover -s tests
```

## 선택 가능한 다음 단계: Painless Spec

스토리 맵과 릴리스 슬라이스를 이해한 뒤 더 충실한 기능 명세가 필요하다면
[Painless Spec](https://github.com/robfold/painless-spec)을 보완적인 다음
단계로 선택할 수 있습니다. Painless Spec은 Write User Stories의 의존성이
아니며, 이 스킬은 단독으로 설치하고 사용할 수 있습니다.

## 출처와 독립성

이 스킬은 다음 원출처를 직접 참고했습니다.

- [Jobs to Be Done Theory — Christensen Institute](https://www.christenseninstitute.org/theory/jobs-to-be-done/)
- [User stories and the 3Cs — Ron Jeffries attribution](https://www.mountaingoatsoftware.com/agile/user-stories)
- [INVEST in Good Stories, and SMART Tasks — Bill Wake](https://xp123.com/invest-in-good-stories-and-smart-tasks/)
- [User Stories and User Story Examples — Mike Cohn](https://www.mountaingoatsoftware.com/agile/user-stories)
- [The New User Story Backlog Is a Map — Jeff Patton](https://jpattonassociates.com/the-new-backlog/)
- [Example Mapping — Cucumber](https://cucumber.io/docs/bdd/example-mapping/)
- [Gherkin Reference — Cucumber](https://cucumber.io/docs/gherkin/reference/)
- [Improving agile requirements: the Quality User Story framework and tool — Lucassen et al.](https://link.springer.com/article/10.1007/s00766-016-0250-x)

이 프로젝트는 독립 프로젝트이며, 위 저자나 기관과 제휴 관계가 없고 이들의
보증 또는 인증을 받지 않았습니다.
