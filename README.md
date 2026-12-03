# 👖 BLUE JEANS SERIES ENGINE v2.3.8

**Netflix 미니시리즈/시리즈(시즌 1) 시나리오 집필 엔진**

> BLUE JEANS PICTURES · Series Writing Pipeline
> Creator Engine → **Series Engine** → Writer Engine / Rewrite Engine

---

## 한 줄 정의

시즌 아크 → 시리즈 확장(캐릭터·사건 보강) → 에피소드 씬 플랜 → 비트 단위 집필 구조 위에 **OPENING/MIDSEASON TWIST/LOWEST POINT/FINALE MASTERY 4종, 9장르 GENRE BOOSTER, INSERT 시스템, PROP 연속성 추적, 시즌 표현 누적 차단, 회별 사건/시즌 비중 자동 조정, 한국 시나리오 표준 양식 DOCX 빌더**를 중첩 제어하여 "매 회 끝에 다음 회를 안 볼 수 없는 시리즈 시나리오"를 쓰는 집필 엔진.

---

## 파일 구조

```
series-engine/
├── main.py              (3,583줄) — Streamlit 메인 앱 + DOCX 양식 빌더
├── prompt.py            (3,480줄) — 시리즈 작법 원칙 + 빌더 함수 + v2.0 모듈
├── jobs.py              — 생성 작업 서버 측 실행기 (v2.3.2)
├── profession_pack.py   (2,586줄) — 직업 디테일 자동 주입
├── period_pack.py       (1,605줄) — 시대 디테일 자동 주입
├── requirements.txt     — streamlit, anthropic, python-docx
└── .streamlit/
    └── config.toml      — 라이트모드 (Creator Engine 통일)
```

## 실행 환경

| 항목 | 값 |
|------|------|
| Python | 3.9+ |
| streamlit | ≥1.30 |
| anthropic | ≥0.40 |
| python-docx | ≥1.0 |
| 집필 모델 | claude-opus-4-6 (Opus = WRITE) |
| 구조 모델 | claude-sonnet-4-6 (Sonnet = ANALYZE) |
| API KEY | ANTHROPIC_API_KEY (Streamlit Secrets) |

## 배포

1. GitHub `cinepark-1974/series-engine` 레포 main 브랜치에 푸시
2. Streamlit Cloud 자동 재배포 (1~2분)
3. Secrets에 `ANTHROPIC_API_KEY` 설정 (한 번만)

## 파이프라인 (5단계)

```
STEP 1: 자료 입력
  Creator Engine 9칸 붙여넣기 또는 Creator JSON 업로드 자동 채우기
  + 에피소드 수(6/8) + 분량(40/50/60분) + 장르 + LOCKED/OPEN 설정 잠금
     ↓
STEP 2: 시즌 아크 설계 (Sonnet) ← 1회 클릭
  → 시즌 비트 / 시즌 질문 / Secret Map / 클리프행어 / 멀티라인 / 서사동력
  → Plant-Payoff 시리즈 맵 (6쌍 이상)
  → ★ v2.0 — 회별 마스터리 사전 인지 (EP1/EP4/EP6/EP8)
  → ★ v2.0 — 회별 사건/시즌 비중 가이드 자동 주입
     ↓
STEP 2.5: 시리즈 확장 (Sonnet) ← 3회 클릭
  2.5a 캐릭터 확장 / 2.5b 사건 보강 / 2.5c 핵심 요소 + Plant-Payoff 맵
     ↓
STEP 3: 에피소드별 씬 플랜 (Sonnet) ← 에피소드당 1회 클릭
  → Cold Opening + 8비트 + 클리프행어 + 5종 씬 타입
  → ★ v2.0 — EP 단위 씬 번호 연속 채번 강제
  → ★ v2.0 — "(연속)" 표기 금지, CUT TO / CLOSE UP / INSERT 가이드
  → ★ v2.0 — EP1/EP4/EP6/EP8 마스터리 힌트 자동 주입
     ↓
STEP 4: 비트별 집필 (Opus) ← 에피소드당 8비트 = 8회 클릭
  → SCOPE MANDATE + 5단계 서술 구조 + 빌런 추적 + LOCKED 검증
  → Genre Drive 5점 + AI Escape A1~A17 + 비트 구조 변주
  → ★ v2.0 — 같은 EP 안에서 직전 비트 마지막 씬 번호 자동 추출 → S#(N+1)부터 강제
  → ★ v2.0.8 — 새 EP의 첫 비트(Beat 0)는 S#1부터 리셋 (시즌 통산 채번 차단)
  → ★ v2.1.0 — 세계관 전문(inputs.world) 비트 주입 + 스케일 환기 강제 + 다중 빌런 EP당 현존 (글로벌 스케일 축소 차단)
  → ★ v2.1.0 — 씬 플랜: 시즌 아크 A-Story 핵심 사건 장면화 강제 + EP 구간 별도 전달 (피의 밤 같은 도입 사건 누락 차단)
  → ★ v2.0 — INSERT 시스템 + PROP 연속성 + GENRE BOOSTER + HELPER 룰 자동 주입
  → ★ v2.0 — 회별 마스터리 모듈 자동 분기 (EP1·EP4·EP6·EP8)
  → ★ v2.0 — 시즌 표현 누적 DB 자동 추출·차단 (AI Escape A17 해결)
     ↓
STEP 5: 다운로드
  → ★ v2.0 — 한국 시나리오 표준 양식 DOCX (Writer Engine 양식 정합)
  → ★ v2.0.3 — 출력 모드 토글
       · 집필 모드: 비트 헤더 포함 + 표지 페이지 (작가 검토용)
       · 최종 모드: 비트 헤더 제거 + 표지 없음 (제작·연출·투자 전달용)
  → ★ v2.0.7 — 최종 모드는 시나리오 본문 1페이지 S#1부터 바로 시작 (엔진 메타 노출 차단)
  → 시즌 표지 + EP 분리 페이지 + 씬번호/대사/지문/INSERT 자동 양식화
  → 에피소드별 TXT/DOCX + 시즌 전체 TXT/DOCX
```

## v2.3.0 — 파이프라인 무결성 (2026-12-02)

### 배경 — 실측 (「왕게임」 6월 백업, v2.1.9, 8플랜·16비트)

| 단계 | 실제 상태 |
|---|---|
| 시즌 아크 | EP6 중간에서 끊김. EP7·EP8과 4~12번 항목(캐릭터 아크, Secret Map, Plant-Payoff 등) 전부 없음 |
| 시리즈 확장 | 핵심 요소·사건 보강 모두 문장 중간에서 끊김 |
| 씬 플랜 8편 | 전부 S#15~21에서 끊김. Beat 5~7 구간 없음. 설계가 아니라 대사 달린 대본으로 쓰임 (회당 대사 59~103줄) |
| 비트 집필 | EP1은 S#55까지 썼으나 S#22 이후는 플랜 없이 쓰임 |
| 캐릭터 바이블 | 집필 프롬프트에 앞 4,000자만 전달 |

원인은 세 가지다. ① 출력 한도 8,000토큰에서 끊겨도 엔진이 알지 못했다. ② 설계 단계에 집필용 시스템 프롬프트를 그대로 써서 모델이 대본을 썼다. ③ 입력을 글자 수로 잘라 전달했다.

### 패치 5건

| 패치 | 내용 |
|---|---|
| Y | `stream_response` — `stop_reason` 확인. 한도에서 끊기면 자동 이어쓰기(최대 4회), 연결 끊김·과부하 재시도(최대 2회, 받은 부분 보존). 출력 한도 상향: 아크 32,000 / 확장 16,000 / 씬 플랜 16,000 |
| Z | 설계 단계 전용 `PLAN_SYSTEM_PROMPT`. 씬 플랜 출력 계약(씬당 헤딩 1줄 + 요약 2~3줄, 대사 줄 금지, 8비트 필수). `check_season_arc` / `check_episode_plan` 완결성 검사와 다시 생성 버튼. 비트의 플랜 구간이 없으면 집필 버튼 차단 |
| AA | 입력 무손실 전달 — 캐릭터 바이블·시즌 아크·세계관·톤·트리트먼트를 글자 수로 자르지 않는다. 작가가 쓴 회별 스토리라인(구조 칸)을 씬 플랜·집필 프롬프트에 전문 전달. 확장 인물·직업팩·시대팩은 `character_extras`로 분리 |
| AB | 입력 칸 ⑩ 기준 원고(`inputs.style_reference`) — 작가가 직접 쓴 문장을 집필 프롬프트에 싣는다 |
| AC | 사이드바 모델 선택(기본값은 기존 모델) + 호출별 토큰·추정 비용 누적 표시. 백업에 `usage_log` 저장 |

부수 수정: 에피소드 분량 55분 지원. 백업에 목록 밖의 분량이 있으면 앱이 멈추던 문제 수정.

### v2.3.1 — 진행 중 출력 보관 (패치 AD)

배포 직후 실제 시즌 아크 생성이 10분을 넘긴 시점에 화면 재실행으로 받던 출력이 사라졌다. `stream_response`가 받는 즉시 출력을 세션(`_inflight`)에 보관하고, 실행이 끊기면 화면 상단에 **이어서 완성 / 버리기**를 띄운다. 이어서 완성하면 끊긴 지점부터 다시 받아 원래 자리에 저장한다. 함께 수정: Python 3.12 미만에서 SyntaxError를 내던 중첩 f-string.

### v2.3.2 — 생성을 화면과 분리 (패치 AE)

v2.3.1 배포 후에도 약 10분 시점에 브라우저 연결이 끊기며 세션 전체가 초기화됐다(서버 로그에 오류 없음). 세션 보관으로는 막을 수 없어 구조를 바꿨다. `jobs.py`가 API 호출을 백그라운드 스레드에서 끝까지 돌리고, 화면은 진행 상황을 들여다보기만 한다. 작업 ID가 주소(`?job=ID`)에 남으므로, 화면이 끊기거나 새로 고쳐져도 같은 주소로 다시 붙으면 생성 시작 시점의 작업 상태와 결과를 되찾는다. 서버가 재시작되면 진행 중이던 작업은 사라진다.

### 하위호환

구버전 백업은 그대로 복원된다. `style_reference`, `usage_log`가 없으면 빈 값으로 시작한다.
6월 백업처럼 끊긴 아크·플랜을 복원하면 STEP 2·3에 미완성 경고가 표시된다.

---

## v2.2.1 — 〈거래〉 [문체 기준] 정합 (2026-08-04)

| ID | 패치 | 내용 |
|---|---|---|
| **U** | 작품별 표현 면제 문구 | 계량 표기는 기본 차단이지만, 작품에 따라 물증으로 정확히 표기해야 하는 수치가 있다(〈거래〉 정산서 규격 '가로 8센티, 세로 12센티', 요정 신장 '120센티'). `expression_exemptions`에 등록하면 일반 계량 카운터·C4 검증에서 빠지고, `면제:{문구}` 키로 **EP당 1회** 상한이 따로 걸린다. 2회째부터 "'같은 규격'으로 받아라"가 프롬프트에 주입된다. 하드코딩 없음 — STEP 4에서 작가가 등록 |
| **V** | 카운터 지시문 교정 | v2.2.0은 "다른 표현으로 대체하라"였다. [문체 기준] 13항은 정반대 — 유의어 대체는 회피다. "그 이미지를 아예 쓰지 마라 / '서랍'이 막혔다고 '수납장'으로 쓰지 마라 / 다른 행동으로 같은 목적을 달성하라"로 교체 |
| **W** | DOCX 씬 번호 자동 재채번 | [문체 기준] 19항. `auto_scene_number` 옵션(기본 ON). 헤딩의 기존 S#번호를 떼고 엔진이 EP 단위로 다시 채번, `EPISODE N` 마커에서 S#1 리셋. 원고에 S#가 아예 없어도 자동 부여됨 |
| **X** | 다어절 인물명 제외 | 시드 `_names`의 '강 상무', '친구 B'처럼 공백 표기를 어절로 쪼개 한글 조각(2~4자)까지 제외 집합에 포함. `rebuild_expression_db`도 시드 인물명 보존 |

### 패치 W 범위 결정

[문체 기준] 19항은 "본문에 S# 표기를 넣지 않는다"이지만, **집필 프롬프트의 S# 채번 강제(v2.0.8)는 유지**했다.
S#는 비트 간 씬 연속성 통제, 중복 장면 검출, PROP 위치 추적의 기준점이다. 집필 층에서 걷어내면
연속성을 붙잡을 수단이 사라진다. "본문에 S# 미표기"는 출력 층에서 해결하는 것이 안전하고,
실제로 자동 재채번이 켜지면 모델이 매긴 번호는 최종 문서에 남지 않는다.

### 백업 스키마

`_BACKUP_KEYS`에 `expression_exemptions` 1건 추가 (19 → 20).
구버전 백업은 해당 키가 없으면 빈 목록으로 시작하므로 하위호환된다.

---

## v2.2.0 — 표현 누적 차단 3층 확장 (2026-08-04)

### 배경 — 실측

〈거래〉 계열 8부작 64비트(638,946자) 전량 실측 결과:

| 반복 단위 | 시즌 총합 | 비고 |
|---|---|---|
| 서랍 | 1,042회 | 단일 명사 (2자) |
| 수첩 | 466회 | 단일 명사 (2자) |
| 'X가 아니다. Y다' 대구 구문 | 217회 | 구문 골격 |
| 'N초' 계량 표기 | 444회 | EP7에서 80회로 시즌 최대 |

v2.0 누적 차단은 **18자 이상 문장**만 추출했기 때문에 위 네 층위가 전부
그물을 통과했다. 게다가 뒤로 갈수록 악화되는 곡선이 나왔다 — 누적 차단이
작동했다면 반대 방향이어야 한다.

### 패치 3건

| ID | 패치 | 내용 |
|---|---|---|
| **R** | 추출 층위 하강 | `extract_expression_layers` 신설. 문장 / 명사 / 구문 골격 3층 동시 추출. 명사는 조사 제거 후 어간 빈도 — 형태소 분석기 미도입(의존성 동결). 등장인물 이름은 대사 화자·첫 등장 표기에서 자동 수집해 카운트 제외 |
| **S** | 비트 간 누적 카운터 주입 | `season_expression_db` 2층 스키마화 + `per_episode` 카운터. `build_expression_counter_block`이 "서랍 9회 (상한 12)" 형태의 **실측치**를 집필 프롬프트에 주입. 모델에게 세라고 시키지 않고 세어서 알려준다 |
| **T** | 집필 직후 자동 검증 | `validate_beat_output` — C1~C8 검출. **차단하지 않는다.** 자동 치환·자동 재생성도 없다. 검출 결과만 표시하고 재생성 여부는 작가가 판단 |

### 검출 항목 (C1~C8)

| ID | 항목 | 등급 |
|---|---|---|
| C1 | 비트 헤더 유출 (`\| [INV] \|`) | error |
| C2 | 엔진 메타 유출 (SCOPE / AI ESCAPE / Plant / Payoff) | error |
| C3 | 카메라 지시 (탑다운·버즈아이·카메라가·줌인·패닝) | warning |
| C4 | 계량 시간 표기 (`N초`) | warning |
| C5 | 대구 구문 초과 (비트당 1회 초과) | warning |
| C6 | 이중 씬번호 (`S#12. S#13`) | error |
| C7 | 시간 표기 비표준 (새벽/오전/오후/저녁/밤 5단계 외) | warning |
| C8 | 명사·골격 누적 상한 도달 | info |

### 층위별 상한 (prompt.py `EXPRESSION_LIMITS` / `SKELETON_LIMITS` 단일 관리)

- 문장 — 시즌 누적 3회
- 명사 — EP 단위 12회
- 구문 골격 — 골격별 개별 (계량 표기 0 = 금지 / 대구 구문 3 / 부사 2~3)

### 하위호환

v2.0·v2.1 백업 JSON의 평면 `season_expression_db`는 로드 시
`migrate_expression_db`가 자동으로 층위 스키마로 승격한다.
문장 누적값은 보존되고 명사·골격 층만 빈 값으로 시작한다.
`_BACKUP_KEYS` 19개 구조는 변경 없다.

### 다시 쓰기 정합

비트를 다시 쓰면 옛 원고의 어휘가 DB에 남아 카운터가 어긋난다.
리라이트 직후 `rebuild_expression_db`로 `episode_beats` 전체를 재계산한다.
(64비트 기준 1초 이내)

---

## v2.0 본 작업 — 신규 기능 전체 목록

### prompt.py 신규 (10개)

| # | 기능 | 설명 |
|---|------|------|
| 1 | **INSERT_SYSTEM_MODULE** | 카톡·문자·SNS·뉴스 화면 텍스트 자동 양식화 |
| 2 | **PROP_CONTINUITY_MODULE** | 소품 연속성 추적 + 시즌 누적 추적 |
| 3 | **GENRE_BOOSTER 9장르** | 스릴러/호러/액션/로맨스/코미디/드라마/SF/판타지/미스터리 — 각 10필수장치 |
| 4 | **HELPER_CHARACTER_RULE** | 조력자 5씬 연속 등장 금지 + 4역할 검증 |
| 5 | **EPISODE_FOCUS_RATIO** | 회별 사건/시즌 비중 자동 조정 (EP1=30/70, EP4=40/60, EP6=50/50, EP8=20/80) |
| 6 | **FINALE_MASTERY_MODULE** | EP8 — EP1 수미상관 + Plant 회수 + 시즌 질문 답 강제 |
| 7 | **MIDSEASON_TWIST_MASTERY_MODULE** | EP4(8부작)/EP3(6부작) — 시즌 전제 뒤집기 + EP1~3 단서 재해석 |
| 8 | **LOWEST_POINT_MASTERY_MODULE** | EP6(8부작)/EP4(6부작) — 진짜 상실 + 빌런 시즌 최고 우위 |
| 9 | **get_opening_mastery_v2** | Writer Engine 풀버전 + EP1 분량 2500-4000자 + 빌런 15회 강제 |
| 10 | **SCENE RULES 강화** | 씬 분할 룰 4종 + 씬 번호 연속 채번 + 대사 형식 ❌/✅ 예시 3종 |

### main.py 신규 (6개)

| # | 기능 | 설명 |
|---|------|------|
| 11 | **extract_signature_expressions** | 비트 집필 결과에서 18~80자 시그니처 표현 자동 추출 |
| 12 | **update_season_expression_db** | 시즌 단위 표현 누적 DB 갱신 |
| 13 | **get_overused_expressions** | 3회 이상 누적된 표현 추출 → 다음 비트 집필 시 차단 |
| 14 | **사이드바 v2.0 누적 현황** | 시즌 표현 추적 상태 실시간 표시 |
| 15 | **DOCX 양식 빌더 (v1.9 패치본 유지)** | Writer Engine 양식 정합 — 씬번호/대사/지문/INSERT 자동 분리 |
| 16 | **백업 JSON에 season_expression_db 추가** | 세션 재개 시 표현 누적 유지 |

### v1.x 기능 유지 (v2.0에도 전부 작동)

- Planting & Payoff 시리즈 맵
- AI Escape A1~A17 자가 점검
- Genre Drive 5-point Check
- 비트 구조 변주 6유형 (INV/CON/REV/EMO/ACT/SIL)
- Genre Rule Pack 9장르 × 12필드
- Villain 4 Questions
- 기능적 조연 규칙 4역할
- 서사동력 비트별 추적
- 프로듀서 노트 집필모드
- 컨텍스트 오버플로 대응 (적응형 컨텍스트)
- 비트 간 중복 방지 (에피소드 내)
- Profession Pack (캐릭터 직업 디테일)
- Period Pack (시대 디테일)
- LOCKED/OPEN 시스템
- 리라이트 모드 (독립)
- Creator Engine JSON 자동 로더

## 디자인 시스템

Creator Engine / Writer Engine과 완전 통일:
- CSS 변수: `--navy: #191970`, `--y: #FFCB05`, `--bg: #F7F7F5`
- 폰트: Pretendard + Paperlogy + Playfair Display
- 사이드바 ENGINE INFO 박스 + v2.0 시즌 표현 누적 현황 박스
- 브랜드 헤더: `BLUE JEANS PICTURES → SERIES ENGINE → YOUNG·VINTAGE·FREE·INNOVATIVE`

## 버전 히스토리

| 버전 | 주요 변경 |
|------|----------|
| v2.3.7 | [패치 AJ] 집필 — 씬 플랜의 뒤 비트에 배치된 대사를 당겨 쓰지 않는다, 서술자의 짐작·예고와 플랜에 없는 떡밥 금지 |
| v2.3.8 | [패치 AK~AP] 극화 — 사실(작가 몫, 빈칸으로 알림)과 극화(엔진 몫)의 구분, 에피소드 목표·씬 설계 카드·사건 유형, 빈칸 작가 결정 칸, 확정 사실 표, 씬 유형별 분량과 측정 표, 통독 점검과 걸린 씬 고쳐 쓰기, docx INSERT 순서·대사 둘째 줄 서식 수정 |
| v2.3.6 | [패치 AI] 집필 — 씬은 씬 플랜 요약에서 끝난다(다음 비트 첫 씬 제시), 지문에는 카메라에 찍히는 것만 쓴다 |
| v2.3.5 | [패치 AH] 5.x 모델의 추론 토큰 몫 — 본문 한도 위에 32,000 추가, 본문 없이 한도에 걸리면 재시도. Beat 7 구간 추출 수정 |
| v2.3.4 | [패치 AG] 씬 플랜 — 작가 스토리라인 사건 배분표 선행, 충실도 검수 6항목, 구조 모델 기본값 claude-opus-5-5 |
| v2.3.3 | [패치 AF] 씬 플랜 충실도 규칙 — 목표 씬 수는 상한, 가공 씬 금지, 정보 소유·공개 순서·횟수 규약·연표 준수, 작가 스토리라인 대응표 |
| v2.3.2 | [패치 AE] jobs.py — 생성을 서버 측 작업으로 분리, 새로 고침 후 `?job=ID`로 결과·작업 상태 복구 |
| v2.3.1 | [패치 AD] 진행 중 출력 보관 + 끊긴 지점에서 이어 완성. Python 3.11 이하 SyntaxError 수정 |
| v2.3.0 | [패치 Y~AC] 출력 끊김 자동 이어쓰기·재시도, 설계 전용 시스템 프롬프트와 완결성 검사, 입력 무손실 전달, 기준 원고 칸, 모델 선택·사용량 표시, 55분 분량 |
| v1.0 | 초기 빌드 — 5단계 파이프라인 |
| v1.1 | Writer Engine v2.2 통합 |
| v1.2 | Creator Engine v1.4 통합 |
| v1.3 | SCOPE MANDATE, B-Story 시간축 |
| v1.4 | Creator Engine 캐릭터 구조 통합 |
| v1.5 | 모델 분리 (Opus=집필, Sonnet=구조) |
| v1.6 | LOCKED/OPEN, 빌런 추적, 서사동력, 리라이트 모드 |
| v1.7 | 18개 기능 업그레이드 — P&P 시리즈맵, AI Escape, Genre Drive, 비트변주, 9장르×12필드, Villain 4Q |
| v1.8 | Profession/Period Pack, 적응형 컨텍스트, 비트 간 중복 방지, Streamlit 안티패턴 안정화 |
| v1.9 | 한국 시나리오 표준 양식 DOCX 빌더 이식 (Writer Engine 양식 정합) |
| v2.0 | 완전한 엔진 — 회별 마스터리 4종, GENRE BOOSTER 9장르, INSERT/PROP 시스템, 시즌 표현 누적 차단, 회별 비중 자동 조정, SCENE RULES 강화 |
| v2.0.1 | [패치 E] 캐릭터+대사 분리 복구 강화 · [패치 F] DOCX/TXT 파일명 규칙 갱신 (각본_제목_v1.0_날짜_시간) |
| v2.0.2 | [패치 G] 씬 헤딩 시간 표기 5단계 표준 강제 (새벽/오전/오후/저녁/밤) |
| v2.0.3 | [패치 H] DOCX 출력 모드 토글 — 최종 모드(기본): 비트 헤더 제거 / 집필 모드: 비트 헤더 포함 |
| v2.0.4 | [패치 I] 외부 모니터링 / 쇼러너 노트 입력 (STEP 2 시즌 아크 영역 + 백업 JSON 스키마 확장) · [Hotfix 1] build_locked_block NameError 수정 |
| v2.0.5 | [패치 J] 작품 제목 입력 + 백업 파일명/사이드바/PDF 푸터 자동 주입 · [패치 K] 리라이트 모드 자동 로더 (Creator JSON + Series JSON) |
| v2.0.6 | [Hotfix 2] 백업 복원 시 monitoring_feedback / showrunner_notes 위젯 instantiate 후 직접 수정 오류 해소 (_pending_widget_sync 경로 통과) |
| v2.0.7 | [패치 L] 최종 모드 DOCX 표지 메타정보 제거 — 시나리오/EPISODE N/장르/기획·제작/엔진버전 5줄 + 끝 © 페이지 + 푸터 자동 스킵 (제작·연출·투자 전달용) |
| v2.0.8 | [패치 M] 씬 번호 회별 리셋 — 새 EP의 첫 비트(Beat 0)는 S#1부터 시작. 시즌 통산 채번 차단. build_write_episode_beat_prompt에 is_first_beat_of_episode 인자 추가 |
| **v2.1.0** | **[패치 N] 세계관/스케일 비트 주입 — build_write_episode_beat_prompt에 world_setting 인자 추가. inputs.world 전문을 [🌐 세계관] 블록으로 주입 + 스케일 환기 강제 + 다중 빌런 EP당 현존 강제 · [패치 O] 씬 플랜 A-Story 핵심 사건 장면화 강제 — build_episode_plan_prompt에 EP 구간 별도 추출 + 핵심 사건→S#번호 대응 점검. 피의 밤 같은 도입 사건이 전사로 요약 처리되어 누락되는 패턴 차단** |

---

© 2026 BLUE JEANS PICTURES · Series Engine v2.1.0
