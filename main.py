"""
👖 BLUE JEANS SERIES ENGINE v2.3.20 — main.py
시즌 아크 → 에피소드 씬 플랜 → 비트 집필 파이프라인
© 2026 BLUE JEANS PICTURES

★ v2.0 본 작업 — 완전한 엔진
  [패치 A] Writer Engine 양식 빌더 이식 (v1.9 패치본 유지)
  [패치 B] 회별 특수 모듈 — OPENING/MIDSEASON TWIST/LOWEST POINT/FINALE MASTERY
  [패치 C] INSERT 시스템 + PROP 연속성 + GENRE BOOSTER 9장르 + HELPER 룰
  [패치 D] 시즌 표현 누적 차단 시스템 (AI Escape A17 해결)
  + SCENE RULES 강화 (씬 분할 / 씬 번호 / 대사 형식)
  + 회별 사건/시즌 비중 룰 (EPISODE_FOCUS_RATIO)

★ v2.0.1 미세 패치
  [패치 E] 캐릭터+대사 분리 복구 강화 — 한국 시나리오 표준 양식 정합
  [패치 F] DOCX/TXT 파일명 규칙 갱신 — 각본_제목_v1.0_날짜_시간

★ v2.0.2 미세 패치
  [패치 G] 씬 헤딩 시간 표기 5단계 표준 강제
    · 5단계: 새벽 / 오전 / 오후 / 저녁 / 밤
    · 시·분 단위·세분화·"낮" 단독 금지

★ v2.0.3 미세 패치
  [패치 H] DOCX 출력 모드 토글 — 비트헤더 선택적 포함
    · 최종 모드 (기본): 비트 헤더 제거
    · 집필 모드: 비트 헤더 포함

★ v2.0.4 미세 패치
  [패치 I] 외부 모니터링 / 쇼러너 노트 입력
    · STEP 2 시즌 아크 영역에 expander 추가
    · build_season_arc_prompt에 monitoring_feedback / showrunner_notes 인자 전달
    · 시즌 아크 설계 시 외부 피드백을 본문에 자동 주입
    · 백업 JSON 스키마 확장 (2개 키 추가)
  [Hotfix 1] build_locked_block NameError 수정 (2026-05-17)
    · prompt.py L61~91에 잘못 박혀 있던 죽은 코드 제거
    · `p`, `core` 변수 미정의 NameError 해소
    · LOCKED 5종 확장 처리는 extract_from_creator_json_series에 정상 존재 (중복 코드였음)
    · 호출부 두 곳(_get_locked_block / rewrite 모드) 모두 정상 동작

★ v2.0.5 미세 패치
  [패치 J] 작품 제목 입력 + 백업 파일명/사이드바/PDF 푸터 자동 주입
  [패치 K] 리라이트 모드 자동 로더 (Creator JSON + Series JSON)

★ v2.0.6 미세 패치 (2026-05-20)
  [Hotfix 2] 백업 복원 시 monitoring_feedback / showrunner_notes
            "cannot be modified after the widget with key ... is instantiated"
            오류 해소
    · 원인: v2.0.4에서 추가된 두 신규 위젯이 _pending_widget_sync 우회 경로에
            등록되지 않은 채 _import_session_backup에서 직접 대입되고 있었음.
            STEP 2 영역에서 이미 instantiate된 text_area라 직접 수정 불가.
    · 수정: _BACKUP_KEYS 순회 중 위젯 key 두 개만 건너뛰고,
            pending dict에 등록 → 페이지 최상단 _pending_sync 처리에서 안전 적용.
    · 효과: 첫 클릭에 바로 복원 성공 (재클릭 불필요), 빨간 오류 박스 사라짐.

★ v2.0.7 미세 패치 (2026-05-23)
  [패치 L] 최종 모드 DOCX 표지 메타정보 제거
    · 원인: 최종 모드(비트 헤더 제거)로 출력해도 첫 페이지에
            "시나리오 / EPISODE N / 장르 / 기획·제작 / Series Engine vN · NN비트"
            5줄 메타가 그대로 박혀 나옴. 제작·연출·투자 전달용 각본에
            엔진 메타가 노출되는 문제.
    · 수정: make_series_docx_bytes 시그니처에 include_cover 인자 추가.
            기본값 True (기존 동작 유지). build_docx_download에서
            include_beat_headers=False(최종 모드)인 경우 자동으로
            include_cover=False 전달 → 표지 페이지 전체 스킵.
    · 효과: 최종 모드 출력 시 본문 1페이지에서 S#1부터 바로 시작.
            집필 모드(비트 헤더 포함)는 종전대로 표지 출력.

★ v2.0.8 미세 패치 (2026-05-23)
  [패치 M] 씬 번호 회별 리셋 — 시즌 통산 채번 차단
    · 원인: 「왕게임」 실측에서 EP2가 S#58, EP6이 S#215, EP8이 S#312로
            시즌 통산 채번이 발생. prompt.py 룰은 "에피소드 단위 연속"으로
            정상 명시되어 있으나, build_write_episode_beat_prompt 함수에
            구조적 결함이 있었음:
            - main.py L3079: 새 EP의 첫 비트(Beat 0) 집필 시 prev_beat_text로
              직전 EP 마지막 비트(EP-1, Beat 7)를 그대로 전달.
            - prompt.py L2655: prev_beat_text에서 마지막 씬 번호 추출 후
              "이 비트는 S#{N+1}부터 시작하라" 강제 블록을 생성.
            - 결과: EP1 Beat 7이 S#57에서 끝나면, EP2 Beat 0이 S#58부터
              시작하도록 모델에게 강제. EP가 진행될수록 통산 채번이 누적.
    · 수정:
            (1) build_write_episode_beat_prompt에 is_first_beat_of_episode
                인자 추가 (기본 False, 하위 호환).
            (2) is_first_beat_of_episode=True면 scene_continuation_block을
                "S#1부터 리셋" 강제 블록으로 대체.
            (3) prev_block 라벨도 "직전 EP{N-1} 마지막 부분 — 정서·상황
                연결용 참조 / 씬 번호는 새 EP에서 S#1부터 다시 시작"으로
                명시화. 모델이 분위기·잔향만 가져오고 씬 번호는 이어받지
                않도록 분리.
            (4) main.py 호출부에서 next_beat==0 조건으로 플래그 전달.
            (5) prompt.py [씬 번호 채번] 룰에 "EP 경계 리셋" 원칙 추가.
                잘못된 예 / 올바른 예 모두 EP 경계 케이스로 보강.
    · 효과: 새 EP의 첫 비트는 무조건 S#1부터 시작. 시즌 통산 채번 차단.
            「왕게임」 같은 누적형 누출 패턴 재발 방지.

★ v2.1.0 미세 패치 (2026-06-01)
  [패치 N] 세계관/스케일 비트 주입 — 글로벌 스케일 축소 차단
    · 원인: 「왕게임」 EP1 각본 실측에서, 기획안이 약속한 글로벌 스케일
            (삼각 경쟁 빌런 · 국제 물류망 · 박철 네 번째 축)이 각본에서
            무안군·서창서·인천항 단위의 로컬 사건으로 축소됨.
            데이터(inputs.world 1940자)와 season_arc는 글로벌 스케일을
            정확히 담고 있으나, 비트 집필 함수가 이를 받지 못하는
            구조적 결함이 있었음:
            - build_write_episode_beat_prompt는 로그라인·시즌아크 요약·
              씬 플랜·캐릭터 바이블·톤·트리트먼트·story_elements를 받지만
              inputs.world(세계관 전문)를 받는 인자 자체가 없었음.
            - 결과: 모델이 로컬 씬 플랜만으로 집필 → 세계의 규모가
              동네 단위로 축소되고, 다중 빌런(하사르·하상)이 단서로만
              암시되어 삼파전 구조가 EP 단위에서 작동하지 않음.
    · 수정:
            (1) build_write_episode_beat_prompt에 world_setting 인자 추가
                (기본 "", 하위 호환).
            (2) 세계관 전문을 [🌐 세계관 — 스케일·규칙·권력구조] 블록으로
                주입 (최대 2500자, 잘림 최소화).
            (3) 스케일 환기 강제 — 로컬 장면에도 더 큰 네트워크를
                환기시키는 디테일 최소 1개 강제.
            (4) 다중 빌런 현존 강제 — 빌런 2인 이상이면 각 빌런을
                흔적·대리인·영향력으로 EP당 최소 1회 현존.
            (5) main.py 호출부에서 inputs.world를 world_setting으로 전달.
    · 효과: 비트 집필 시 세계의 규모·규칙·삼각 권력구조가 항상 컨텍스트에
            포함됨. 로컬 사건이 글로벌 네트워크의 일부로 그려지고,
            등장하지 않는 빌런도 EP 단위로 존재감을 유지.

  [패치 O] A-Story 핵심 사건 장면화 강제 — 도입 사건 누락 차단
    · 원인: 「왕게임」 EP1에서 시즌 아크 A-Story에 명시된 '피의 밤'
            (마약왕 3명 동시 사망 + 증거 창고 화재)이 각본에 장면으로
            생성되지 않음. 단어로만 대사·메모에 참조되고 사건 자체는
            그려지지 않음. 손실 지점이 비트 집필이 아니라 한 단계 앞인
            씬 플랜 생성 단계였음:
            - 시즌 아크 EP1은 피의 밤을 A-Story 60% 핵심으로 명시했으나,
              씬 플랜(build_episode_plan_prompt)에 "아크 A-Story의 핵심
              사건을 빠짐없이 장면화하라"는 강제 규칙이 없었음.
            - 씬 플랜이 피의 밤을 전사(前史)로 요약 처리 → 비트 집필은
              씬 플랜만 따르므로 장면이 생성되지 않음.
            - 추가로 season_arc[:4000] 잘림으로 후반 EP의 A-Story가
              프롬프트에서 사라질 위험도 상존.
    · 수정:
            (1) build_episode_plan_prompt에서 해당 EP 구간을 시즌 아크에서
                "### EP{n}" 헤더 기준으로 추출해 별도 전문 블록으로 전달
                (잘림 보완).
            (2) [A-Story 핵심 사건 장면화 강제] 블록 추가 — 아크 A-Story의
                사건을 전부 씬으로 분해. 요약·회상 대체 금지.
            (3) 도입부 충격 사건(판을 여는 사건)은 Cold Opening 또는
                Beat 1에 실시간 장면으로 배치 강제. 전사 처리 금지.
            (4) 출력 형식 자가 검증에 'A-Story 핵심 사건 → S#번호 대응
                점검' 항목 추가.
    · 효과: 시즌 아크가 약속한 핵심 사건이 씬 플랜에서 누락되지 않음.
            피의 밤 같은 도입 사건이 장면으로 분해되어 각본에 생성됨.

★ v2.1.1 미세 패치 (2026-06-04)
  [패치 P] 비트 자가검증 메모의 최종 산출물 노출 차단
    · 원인: 「왕게임」 EP1 DOCX 실측에서, 각 비트 끝 자가검증 메모
            (비트 요약 / SCOPE / 장르 드라이브 5점 / 표현 변주 점검 /
            소품 상태 / AI ESCAPE 등)가 각본 본문에 그대로 노출됨.
            비트 집필 프롬프트([OUTPUT] 사양)는 의도적으로 본문 종료 후
            '\n---\n' 구분선에 이어 메모를 출력하는데(품질 자가검증 장치),
            get_all_episode_text가 이 메모를 절단하지 않고 비트를 이어붙여
            DOCX·TXT로 전달 → 메모가 씬 사이에 그대로 박힘.
            백업 JSON 8개 비트 전수 검증 결과 메모는 본문 종료 직후
            '\n---\n' 마커로 100% 일관 구분됨을 확인.
    · 수정:
            (1) strip_beat_meta(beat_text) 헬퍼 신설 — '\n---\n' 이후 절단.
                본문 내 '--- TITLE ---'처럼 양끝 텍스트가 붙은 구분선은
                패턴 불일치로 보존.
            (2) get_all_episode_text에서 비트 결합 시 strip_beat_meta 적용.
                단일 진입점이므로 에피소드별/시즌 전체 · DOCX/TXT 전 경로에
                자동 반영.
            (3) episode_beats 원본·백업 JSON은 미변경 — 자가검증 메모는
                화면·백업에 유지되어 집필 품질 장치로 계속 작동.
    · 효과: 최종 산출물(DOCX·TXT)에서 메타 메모 완전 제거, 본문 보존.
            EP1뿐 아니라 EP2~8 및 타 작품도 동일 경로로 일괄 해결.

★ v2.1.2 미세 패치 (2026-06-04)
  [패치 Q] DOCX 표지 정책 분리 — 표지는 출력 단위 기준, 비트 헤더는 모드 기준
    · 원인: v2.0.7에서 표지 유무를 비트 헤더(집필/최종 모드)에 묶음
            (_include_cover = bool(include_beat_headers)). 그 결과 최종
            모드를 고르면 에피소드별 낱장 각본까지 표지가 사라짐.
            에피소드별 DOCX는 그 자체로 독립 전달 문서이므로(작품명·화수·
            장르 식별 필수) 표지가 있어야 한다는 제작 실무 요건과 어긋남.
    · 수정:
            (1) build_docx_download에서 _include_cover = True 로 변경 —
                에피소드별·시즌 전체 모두 표지 1장 유지. 시즌 전체는 맨 앞
                시즌 표지 1장 + EP 사이는 기존 분리 간지(EPISODE N)만이므로
                표지가 중간에 중복 생성되지 않음.
            (2) 표지의 엔진 메타 줄(Series Engine vX · N비트)은 집필 모드
                (include_beat_headers=True)에서만 출력. 최종 전달본 표지는
                '시나리오 / 제목 / 장르 / 기획·제작'까지만 남겨 깔끔하게.
            (3) 비트 헤더는 종전대로 집필/최종 토글이 독립 제어.
    · 효과: 에피소드별 최종본도 표지 유지. 시즌 전체 최종본은 시즌 표지
            1장만. 표지와 비트 헤더의 제어축이 분리되어 '표지 있는 최종본'
            조합이 가능해짐.

★ v2.2.0 (2026-08-04) — 표현 누적 차단 3층 확장
  [패치 R] 추출 층위 하강 — 명사 · 구문 골격 · 계량 표기까지
    · 원인: v2.0 extract_signature_expressions는 18자 이상 '문장'만
            추출했다. 실제 반복 단위는 그보다 훨씬 짧다.
            〈거래〉 계열 64비트 실측: '서랍' 1042회, '수첩' 466회,
            'X가 아니다. Y다' 골격 217회, 'N초' 계량 표기 444회.
            전부 문장 층위 그물을 통과했다. EP7의 'N초'가 80회로
            시즌 최대치 — 뒤로 갈수록 악화되는 곡선.
    · 수정:
            (1) _collect_body_lines 공용 전처리 분리 (기존 동작 보존).
            (2) extract_expression_layers 신설 — 문장/명사/골격 3층 반환.
                명사는 조사 제거 후 어간 빈도. 형태소 분석기 미도입.
                등장인물 이름은 대사 화자·첫 등장 표기에서 자동 수집해
                명사 카운트에서 제외.
            (3) SKELETON_PATTERNS 8종 — 문자열이 아니라 골격을 센다.
            (4) extract_signature_expressions 반환값은 불변 (회귀 없음).

  [패치 S] 비트 간 누적 카운터를 집필 프롬프트에 실측 주입
    · 원인: 비트는 독립 호출로 집필된다. 모델은 앞 비트에서 특정
            어휘를 몇 번 썼는지 알 수 없다. 프롬프트에 "12회 이하"를
            문자로 적는 것은 세라고 시키는 것이지 세어주는 것이 아니다.
    · 수정:
            (1) season_expression_db 스키마 2층화 —
                {'sentences','nouns','skeletons','per_episode','_names'}.
            (2) per_episode 카운터 신설. Beat 0에서 리셋, 시즌 누적은 유지.
            (3) prompt.build_expression_counter_block — EP 단위 실측치를
                "서랍 9회 (상한 12)" 형태로 주입.
            (4) 구버전 평면 백업 JSON은 migrate_expression_db로 자동 승격.

  [패치 T] 집필 직후 금지 패턴 자동 검증 (표시 전용)
    · 수정: validate_beat_output 신설. C1 비트 헤더 유출 / C2 엔진 메타
            유출 / C3 카메라 지시 / C4 계량 시간 표기 / C5 대구 구문 초과 /
            C6 이중 씬번호 / C7 시간 표기 비표준 / C8 누적 상한 도달.
    · 원칙: 차단하지 않는다. 자동 치환·자동 재생성도 하지 않는다.
            검출 결과만 보여주고 재생성 여부는 작가가 판단한다.
    · 리라이트 시 rebuild_expression_db로 DB 전체 재계산 (카운터 정합).

★ v2.2.1 (2026-08-04) — 〈거래〉 [문체 기준] 정합
  [패치 U] 작품별 표현 면제 문구
    · 원인: 계량_센티 상한 0과 작품 설정이 충돌. 〈거래〉는 정산서 규격
            '가로 8센티, 세로 12센티'와 요정 신장 '120센티'가 플롯상
            필수 물증이다. 상한 0이면 매 비트 프롬프트가 "센티 금지"를
            지시하고, tone 문서는 "정확히 표기하라"고 지시한다.
            모델에게 서로 반대되는 명령이 동시에 들어간다.
    · 수정: expression_exemptions 세션 필드 신설 + STEP 4 편집 UI.
            등록 문구는 추출 전 마스킹되어 일반 계량 카운터에서 빠지고,
            '면제:{문구}' 키로 EP당 1회 상한이 따로 걸린다.
            2회째부터 "'같은 규격'으로 받아라"가 프롬프트에 주입된다.
            검증(C4/C4b)에서도 면제 문구는 제외된다.
    · 원칙 유지: 하드코딩 없음. 작품마다 작가가 등록한다.

  [패치 V] 카운터 지시문 교정 — 유의어 대체 차단
    · 원인: v2.2.0 카운터 블록이 "다른 표현으로 대체하라"고 지시했다.
            [문체 기준] 13항은 정반대다 — '서랍'이 막혔다고 '수납장'으로
            바꾸는 것은 회피이며, 그 이미지를 아예 쓰지 말라는 것이다.
            유의어 대체를 허용하면 반복 구조는 그대로 두고 표면 어휘만
            갈아치우는 whack-a-mole이 된다.
    · 수정: "그 이미지를 아예 쓰지 마라 / 유의어로 바꾸는 것은 회피다 /
            다른 행동으로 같은 목적을 달성하라"로 교체.

  [패치 W] DOCX 씬 번호 자동 재채번
    · 원인: [문체 기준] 19항 — "씬 번호는 DOCX 자동 채번이 담당한다."
            비트가 독립 호출이라 모델이 매긴 S# 번호는 어긋날 수 있다.
    · 수정: make_series_docx_bytes에 auto_scene_number 옵션 신설(기본 ON).
            헤딩의 기존 S#번호를 떼고 엔진이 에피소드 단위로 다시 채번.
            EPISODE N 마커에서 1로 리셋. STEP 5에 토글 배치.
    · 범위 결정: 집필 프롬프트의 S# 채번 강제(v2.0.8)는 유지한다.
            S#는 비트 간 씬 연속성·중복 검출·PROP 추적의 기준점이라
            집필 층에서 걷어내면 연속성 통제 수단이 사라진다.
            "본문에 S# 미표기"는 출력 층에서 해결하는 것이 안전하다.

  [패치 X] 다어절 인물명 제외 대응
    · 원인: 백업 시드 _names에 '강 상무', '친구 B'처럼 공백 표기가 있다.
            명사 카운터는 어절 단위라 통짜 문자열이 매칭되지 않아
            '상무'가 일반 명사로 오집계된다.
    · 수정: _expand_name_tokens — 어절로 쪼개 한글 조각(2~4자)까지
            제외 집합에 포함. rebuild 시에도 시드 인물명 보존.

★ v2.3.0 (2026-12-02) — 파이프라인 무결성 (끊긴 설계 위에 집필하던 문제)
  실측: 「왕게임」 6월 백업(v2.1.9, 8플랜·16비트)
    · 시즌 아크가 EP6 중간에서 끊김 (EP7·EP8, 4~12번 항목 전부 없음)
    · 씬 플랜 8편 전부 S#15~21에서 끊김 (Beat 5~7 구간 없음).
      설계가 아니라 대사 달린 대본으로 쓰여 출력 한도를 다 씀 (회당 대사 59~103줄)
    · EP1 집필은 S#55까지 갔으나 S#22 이후는 플랜 없이 쓰임
    · 캐릭터 바이블은 앞 4,000자만 집필 프롬프트에 들어감

  [패치 Y] 출력 끊김 감지 + 자동 이어쓰기 + 연결 끊김 재시도
    · stream_response가 stop_reason을 확인한다. max_tokens로 끊기면
      받은 부분을 살려 이어 쓴다 (최대 4회). 스트리밍 연결이 끊겨도
      받은 부분을 버리지 않고 이어 쓴다 (재시도 최대 2회).
    · 단계별 출력 한도 상향: 아크 8,000→32,000 / 확장 8,000→16,000 /
      씬 플랜 8,000→16,000 토큰.

  [패치 Z] 설계 단계 전용 시스템 프롬프트 + 완결성 검사
    · 시즌 아크·시리즈 확장·씬 플랜은 PLAN_SYSTEM_PROMPT로 호출한다
      (집필용 씬 문법·지문·대사 규칙을 뺀 설계 전용).
    · 씬 플랜 출력 계약: 씬당 헤딩 1줄 + 요약 2~3줄, 대사 줄 금지, 8비트 필수.
    · check_season_arc / check_episode_plan — 빠진 회차·비트, 대본화 여부를
      코드로 검사해 화면에 표시. 다시 생성 버튼 추가.
    · STEP 4: 해당 비트의 씬 플랜 구간이 없으면 집필 버튼을 막는다.

  [패치 AA] 입력 무손실 전달
    · 캐릭터 바이블·시즌 아크·세계관·톤·트리트먼트를 글자 수로 자르지 않는다.
      분량 이내면 전문, 넘으면 해당 회·해당 비트에 필요한 구간을 골라 싣는다.
    · 작가가 쓴 회별 스토리라인(구조 칸)을 씬 플랜·집필 프롬프트에 전문 전달.
    · 확장 인물·직업팩·시대팩은 character_extras로 분리 전달
      (바이블 뒤에 붙였다가 4,000자 절단에 통째로 잘리던 문제).

  [패치 AB] 기준 원고 입력 칸 (⑩) 신설
    · 작가가 직접 쓴 문장을 집필 프롬프트에 싣는다. 금지 규칙이 아니라
      실제 문장이 문체의 기준이 된다. inputs.style_reference.

  [패치 AC] 모델 선택 + 사용량 표시
    · 사이드바에서 집필·구조 모델 선택 (기본값은 기존 모델 유지).
    · 호출별 입력·출력 토큰과 추정 비용 누적 표시. 백업 JSON에 usage_log 저장.

★ v2.3.1 (2026-12-02) — 진행 중 출력 보관
  실측: 배포 직후 「왕게임」 r17 시즌 아크를 실제 생성하던 중, 10분을 넘긴
        시점에 화면이 재실행되면서 받던 출력이 저장되지 않고 사라졌다.
        Streamlit은 실행 도중 재실행이 걸리면 진행 중이던 스크립트를 버린다.
  [패치 AD] stream_response가 받는 즉시 출력을 세션(_inflight)에 보관한다.
        실행이 끊기면 화면 상단에 '이어서 완성 / 버리기'가 뜨고,
        이어서 완성하면 끊긴 지점부터 다시 받아 원래 자리에 저장한다.

★ v2.3.2 (2026-12-02) — 생성을 화면과 분리 (서버 측 작업)
  실측: v2.3.1 배포 후 재시도에서도 약 10분 시점에 브라우저 연결이 끊기며
        세션 전체가 초기화됐다 (서버 로그에 오류 없음). 세션에 보관한
        출력도 세션과 함께 사라졌다. 세션 보관으로는 막을 수 없다.
  [패치 AE] jobs.py 신설. API 호출을 백그라운드 스레드에서 끝까지 돌리고
        화면은 진행 상황을 들여다보기만 한다. 작업 ID를 주소(?job=ID)에 남겨,
        화면이 끊기거나 새로 고쳐져도 같은 주소로 다시 붙으면
        그때의 작업 상태(스냅샷)와 결과를 되찾는다. v2.3.1의 _inflight는 제거.

★ v2.3.3 (2026-12-03) — 씬 플랜 충실도 규칙
  실측: 「왕게임」 r17 EP1 씬 플랜(44씬). 형식 검사는 통과했으나
        작가 스토리라인의 사건 누락(아버지의 문자), 사실 반전(박철 지문 조회),
        횟수 규약 위반(수첩 2회), 연표 오류(2년 전 중수청), 인물이 모르는 정보로
        행동, 공개 순서 위반, 후반 비트의 분량 채우기용 가공 씬이 나왔다.
  [패치 AF] 씬 플랜 출력 계약에 충실도 규칙 추가 — 목표 씬 수는 상한,
        사건을 여덟 비트에 고르게 배분, 가공 씬 금지, 정보 소유·공개 순서·
        횟수 규약·연표 준수, [작가 스토리라인 대응표] 필수.

★ v2.3.4 (2026-12-03) — 씬 플랜: 사건 배분표 선행 + 구조 모델 상향
  실측: v2.3.3 규칙으로 다시 만든 EP1 플랜(32씬). 분량 채우기와 사실 반전은
        사라졌으나, 문자를 받기 전에 결박된 아버지를 먼저 보는 씬, 피의 밤 이전의
        중수청 근무, 비워 둬야 할 진의 얼굴을 EP1에 공개하는 씬이 나왔고
        대응표는 출력되지 않았다.
  [패치 AG] 씬을 쓰기 전에 [작가 스토리라인 사건 배분표]를 먼저 쓰게 한다.
        마지막 점검에 충실도 검수 6항목 추가. 구조 모델 기본값을
        claude-opus-5-5로 변경 (사이드바에서 선택 가능).

★ v2.3.5 (2026-12-03) — 5.x 모델의 추론 토큰 몫
  실측: 구조 모델을 opus-5-5로 올린 첫 호출에서 출력 16,000토큰을 쓰고 본문 0자.
        5.x 계열은 추론이 항상 켜져 있고 추론 토큰이 max_tokens에 포함된다.
  [패치 AH] jobs.py — 5.x 모델은 본문 한도 위에 추론 몫(32,000)을 얹는다.
        본문 없이 한도에 걸리면 한도를 올려 재시도한다 (최대 2회).
        Beat 7 구간 추출에 마지막 점검 목록이 딸려 들어가던 문제도 수정.

★ v2.3.6 (2026-12-03) — 집필: 비트 경계 + 카메라 지문
  실측: 「왕게임」 r17 EP1 Beat 0 초고(opus-4-6). 씬 플랜을 따르고 대사가 짧았으나
        ① 화면에 찍히지 않는 것을 지문이 설명했고(과거·기간·규칙의 작용·사건의 의미),
        ② 씬 플랜 요약을 넘어 다음 비트 첫 씬의 사건(이동·위치 전송)을 미리 썼다.
  [패치 AI] 집필 프롬프트의 출력 지시 바로 앞에 두 규칙을 둔다. 다음 비트의
        첫 씬을 함께 보여 주고 "여기서 일어날 일을 미리 쓰지 않는다"고 지시한다.

★ v2.3.7 (2026-12-03) — 집필: 뒤 비트의 대사를 당겨 쓰지 않는다
  실측: EP1 Beat 1이 S#23(다음 날 회장실)에 배치된 "회장님, 정리됐습니다"를
        S#8(VIP룸)에서 전화 대사로 미리 썼다. 그대로 가면 같은 대사가 두 번 나온다.
  [패치 AJ] 씬 플랜의 뒤 비트에서 따옴표로 인용된 대사를 뽑아 "이번 비트에서
        쓰지 않는다" 목록으로 제시한다. 서술자의 짐작·예고, 플랜에 없는 새 떡밥 금지.

★ v2.3.8 (2026-12-03) — 극화: 받아 적는 엔진에서 장면을 만드는 엔진으로
  실측: 「왕게임」 EP1 v1.0(27씬)은 스토리라인의 사건 25개를 다 썼는데, 피의 밤 이후
        주인공이 얻으려다 막히는 사건이 0개였다. 엔진이 스토리라인의 문장(결과)을
        장면 모양으로 옮겨 적기만 했다. v2.3.3~4의 "기획안에 없는 것을 넣지 않는다"가
        사실을 지어내는 것과 극화하는 것을 구분하지 않고 둘 다 막은 탓도 있다.
  [패치 AK] 사실과 극화의 구분 (씬 플랜)
        · 사실(무슨 일이 있었나)은 작가 몫 — 엔진은 채우지 않고 [빈칸 목록]으로 알린다.
        · 극화(인물이 어떻게 얻으려 하고 무엇에 막히나)는 엔진 몫 — [극화] 씬을 만든다.
        · 머리말: 에피소드 목표 / 막는 힘 / 마지막 씬 전에는 말하지 않는 정보.
        · 사건 배분표에 유형 칸(추구·적대·통보·소개·심기). 소개 단독 씬 금지.
        · 씬 요약 2~3줄 → 씬 설계 카드(원하는 것 / 막는 것 / 수 / 끝에 바뀌는 것).
        · 코드 검사: 추구 씬이 없는 비트가 둘 이상 이어지면 경고.
  [패치 AL] 빈칸 — 작가 결정 칸 (gap_decisions)
        · 플랜의 [빈칸]을 화면에 보여 주고, 작가가 정한 내용을 플랜·집필에 사실로 전달.
        · 정하지 않은 빈칸은 "채우지 않는다, 결과까지만 쓴다"로 집필에 전달.
        · 기존 open_items(<OPEN> = AI에게 위임)와는 반대 의미라 칸을 분리했다.
  [패치 AM] 확정 사실 표 — 비트마다 메모 끝에 누적, 다음 비트가 입력으로 받는다
        (주소·날짜와 시각·부상 부위·차량·누가 무엇을 아는가·숫자).
  [패치 AN] 분량 — 씬 유형별 기준 (추구·적대 1,200~2,000자 / 심기 200~500자).
        "비트당 4,000~6,000자"는 비트당 6씬을 전제한 숫자라 삭제. 씬별 글자 수 측정 표.
  [패치 AO] 통독 점검 — 한 회를 다 쓴 뒤 별도 호출로 원고를 읽고 위반 문장을 옮겨 적는다.
        걸린 씬이 있는 비트만 고쳐 쓴다 (걸리지 않은 씬은 그대로).
  [패치 AP] 출력 오류 — docx에서 [/INSERT]가 내용보다 먼저 찍히던 문제,
        탭으로 시작하는 대사 둘째 줄이 지문 서식으로 나가던 문제, 실제 방송사명 검출.

★ v2.3.9 (2026-12-03) — v2.3.8 실측 보정 (「왕게임」 EP1 플랜 재생성)
  [패치 AQ] 씬 플랜 머리말의 '막는 힘'이 목록으로 적히면 화면에 '(적히지 않음)'으로
        나오던 문제. 빈칸의 후보가 다음 줄에 적히면 화면에서 빠지던 문제.
  [패치 AR] 작가 결정을 일부만 적으면 나머지 빈칸의 '채우지 않는다' 지시가
        빠지던 문제 — 결정과 빈칸 목록을 함께 전달한다.
  [패치 AS] 스토리라인의 서술 순서와 사건 날짜가 다르면 날짜 순서로 배치
        (이튿날 사건을 열흘째 뒤에 두고 자막으로 처리하던 것을 막는다).
  [패치 AT] 세션 보관 — 생성이 끝난 뒤 화면을 새로 고쳐도 주소의 ?sid=ID로
        작업을 되찾는다. (이전에는 생성 '진행 중'일 때만 복구되고, 끝난 뒤
        새로 고치면 집필분이 통째로 사라졌다.) 서버 메모리 보관이라 재배포
        때는 사라진다 — JSON 백업은 계속 필요하다.

★ v2.3.10 (2026-12-03) — v2.3.8/9로 다시 쓴 「왕게임」 EP1 실측 보정
  실측: 주인공 대사 20 → 59마디, 기획안에 없는 총격·감시자 0건. 그러나 본문은
        약 2만 자로 그대로였다. 추구 씬이 500~1,200자에 그쳤다.
  [패치 AU] 분량 — 집필 프롬프트에 씬별 분량을 한 줄씩 지정. 얇은 추구·적대 씬을
        코드가 재서 '고쳐 쓰기' 대상으로 올린다 (통독 점검 없이도).
  [패치 AV] 메모 분리 — 내부 메모가 머리말 없이 시작하면 메모를 본문으로 세던 문제.
        메모는 '**내부 메모**' 줄로 시작하도록 고정.
  [패치 AW] 확정 사실 표를 '이전 비트 그대로'로 줄여 쓰지 못하게 한다 (값이 사라졌다).
        인물이 관객만 아는 것을 말하지 못하게 한다 (통독 점검 항목 '정보 소유', '오타' 추가).
  [패치 AX] docx — 교차 편집으로 같은 씬 번호가 여러 번 나오면 번호를 새로 매기지 않는다.
        대사가 들어 있는 플래시 인서트의 [/INSERT] 위치.
  [패치 AY] Opus 5 계열 설계 호출의 출력 한도를 처음부터 넉넉히 준다
        (추론만 하고 본문 없이 끝나 두 번 다시 호출하던 낭비 제거).
★ v2.3.11 (2026-12-03) — 사람이 고쳐 쓴 EP1 원고를 엔진에 반영 + 비용
  [패치 AZ] 프롬프트 캐시 — 비트 집필 프롬프트의 회 단위 공통부(장르·시즌 아크·작가
        스토리라인·씬 플랜 전체)를 앞으로 모아 1시간 캐시로 보낸다. 같은 회의 두 번째
        비트부터 그 부분은 입력 단가의 10%. 사이드바 비용 계산에 캐시 쓰기·읽기를 반영.
  [패치 BA] 장면 예시 — 고쳐 쓴 EP1의 S#19(안산 경찰서, 시도→막힘→다른 수→작은 결과)를
        비트 집필 프롬프트에 넣었다. 다른 작품에서는 모양만 보게 하고 내용은 가져오지 않게 했다.
★ v2.3.12 (2026-12-04) — 지문 작법 (사람이 지문을 다시 쓴 EP1 원고를 반영)
  [패치 BB] 지문 작법 — 집필 규칙 (8): 한 문단 한 컷, 읽는 시간≈화면 시간, 힘 있는 동사, 부정형 지문 금지,
    정보 전달용 CLOSE UP·INSERT 금지, 씬은 결정의 순간에 끝, 대사 있는 단역에 이름. 고쳐 쓴 EP1 S#2 지문 예시 추가.
  [패치 BC] 통독 점검 항목 5종 추가 — 찍을 수 없는 지문, 약한 지문, 정보 컷, 씬 꼬리, 단역 이름.
★ v2.3.13 (2026-12-04) — 자동 연속 집필
  [패치 BD] 시작 회부터 끝 회까지 씬 플랜 → 비트 8개를 서버에서 차례로 쓴다. 휴대폰 화면이 꺼져도 계속된다.
    단계마다 세션 보관에 저장하고, 비용 상한에 닿거나 중지를 누르면 진행 중인 호출만 마치고 멈춘다.
★ v2.3.14 (2026-12-04) — 자동 연속 집필 보완
  [패치 BE] 진행 표시의 금액이 수식으로 읽혀 깨지던 문제. 자동 집필 중에는 수동 비트 집필·씬 플랜 생성 버튼을 막는다.
  [패치 BF] 내부 메모를 1,500자 안의 다섯 줄로 줄였다 (EP3 실측: 메모가 본문의 2~3배, 출력 비용 대부분).
    확정 사실 표는 비트마다 바뀐 값만 적고 엔진이 합쳐 넘긴다. 직전 비트는 메모를 빼고 본문 끝만 넘긴다
    (이전에는 끝 2,500자를 잘라서 마지막 씬 대신 메모가 들어갔다).
★ v2.3.15 (2026-12-04) — 자동 연속 집필에 통독 점검·고쳐 쓰기
  [패치 BG] 회를 다 쓰면 통독 점검을 돌리고, 걸린 비트만 한 번 고쳐 쓴다. 이미 쓴 회를 범위에 넣으면 점검·고쳐 쓰기만 한다.
★ v2.3.16 (2026-12-04) — 자동 연속 집필 '점검만' 모드
  [패치 BH] 회를 다 쓴 뒤 안 함 / 점검만 / 점검 후 고쳐 쓰기 중에서 고른다. 기본은 점검만 (작가가 직접 고친다).
    EP2 실측: 비트마다 14~17건이 걸려 고쳐 쓰기가 비트당 $0.4~1.3, 회당 약 $8.
★ v2.3.17 (2026-12-04) — 찍을 수 없는 지문을 코드로 잡는다 + 회당 분량 상한
  [패치 BI] 비트를 쓰자마자 '~하지 않는다'로 끝나는 지문을 코드가 찾아, 그 문장만 한 줄씩 고치게 한다 (비트 재집필 없음).
    자동 연속 집필·수동 집필 모두. 이미 쓴 회는 '🧹 지문 손질' 버튼으로 회당 한 번에 고친다.
    통독 점검 실측: 2~8화 회마다 37~75건, 위반 1위. 프롬프트 규칙 (8)만으로는 줄지 않았다.
  [패치 BJ] 회당 분량 상한 — 분당 450자(50분 22,500자), 비트마다 상한을 주고 씬별 기준보다 먼저 지키게 한다.
    2~8화 실측 3만~4만 자, 고쳐 쓴 1화 20,476자. 씬 분량 표에 회 기준 대비 비율을 함께 보인다.
    추구·적대 씬 기준 1,200~2,000자 → 800~1,600자 (1,200이면 고쳐 쓴 1화의 18씬이 얇음으로 걸렸다).
★ v2.3.18 (2026-12-04) — 대사 첫머리 말줄임표 금지
  [패치 BK] '…형.'처럼 말줄임표로 시작하는 대사, '…'만 있는 대사 줄을 쓰지 않게 한다 (집필 규칙 + 코드 삭제).
    새로 쓰거나 고쳐 쓴 비트는 저장 전에, 예전 원고는 TXT·DOCX로 내보낼 때 지운다. 「왕게임」 2~8화 실측 94건.
★ v2.3.19 (2026-12-04) — 기획 자료가 비면 멈춘다
  [패치 BL] 「왕게임」 사고: 자동 집필에 ?run=만으로 다시 붙은 새 세션은 비트·플랜만 옮겨 오고 입력 칸·시즌 아크·LOCKED는
    비어 있었다. 그 세션에서 받은 백업으로 다시 시작해 EP4 Beat 6~7과 EP5~8이 기획 자료 없이 쓰였다.
    다시 붙을 때 세션에 기획 자료가 없으면 자동 집필의 전체 상태를 되돌린다.
  [패치 BM] 시즌 아크·로그라인·캐릭터·스토리라인 가운데 하나라도 비면 씬 플랜 생성·비트 집필·자동 연속 집필을 막고 알린다.
★ v2.3.20 (2026-12-04) — 「왕게임」 EP1~4 완성본 작가 수정 반영
  [패치 BN] DOCX 씬 머리 판별이 S#20A. 처럼 숫자 뒤에 알파벳이 붙은 씬을 받는다. 지문 서식으로 찍히던 문제 수정.
    재채번 때 S#20A·S#20B는 앞 씬 번호에 글자를 붙여 두고 뒤 씬 번호를 밀지 않는다.
  [패치 BO] LOCKED가 비어 있어도 씬 플랜·비트 집필·자동 연속 집필을 막는다 (v2.3.19 점검 항목에 추가).
  [패치 BP] 집필 규칙 추가 — 기준 사건 일수('서른여드레째')는 씬 헤딩에만, 대사·문자·메모·서류·화면에는 요일이나 '내일'.
    화면·서류 문구에 기획상 사건 이름('피의 밤')을 찍지 않는다. 죽은 인물·압수·봉인물·열린 봉투의 상태를 되돌리지 않는다.
    인물 사이 호칭을 회 내내 같게. 지문에 회상 설명을 쓰지 않는다.
  [패치 BQ] 검증 C8 — 씬 헤딩 밖에 쓴 일수 표기를 경고로 보인다.
"""

import streamlit as st
from bj_header import render_header  # 공통 헤더 (Writer Engine 기준)
import anthropic
import io
import re
import json
import uuid
import time
import copy
import threading
from datetime import datetime

import jobs as _jobs  # ★ v2.3.2 — 생성 작업 서버 측 실행기
# ★ v2.3.9 — 배포 직후 서버에 이전 jobs 모듈이 남아 있으면 다시 읽는다 (v2.3.8 ImportError와 같은 원인)
if getattr(_jobs, "MODULE_BUILD", "") != "v2.3.20":
    import importlib as _importlib_jobs
    # 진행 중 작업과 보관된 세션은 모듈을 다시 읽어도 잃지 않게 옮겨 담는다
    _kept_jobs = getattr(_jobs, "JOBS", {})
    _kept_sessions = getattr(_jobs, "SESSIONS", {})
    _kept_autoruns = getattr(_jobs, "AUTORUNS", {})
    _jobs = _importlib_jobs.reload(_jobs)
    _jobs.JOBS.update(_kept_jobs)
    _jobs.SESSIONS.update(_kept_sessions)
    _jobs.AUTORUNS.update(_kept_autoruns)

from profession_pack import build_multi_profession_block, detect_profession_category
from period_pack import build_period_block_auto

# ★ v2.3.8 핫픽스 — 배포 직후 서버에 남아 있던 이전 prompt 모듈 때문에 새 이름을 못 찾는
#   ImportError가 났다. 새 이름이 없으면 모듈을 다시 읽는다.
import importlib as _importlib
import prompt as _prompt_mod
# ★ v2.3.10 핫픽스 — 새 이름 하나를 정해 두고 검사하던 방식은 다음 배포에서 다시 깨졌다.
#   모듈에 적힌 빌드 표기가 이 파일의 표기와 다르면 다시 읽는다.
_EXPECTED_BUILD = "v2.3.20"
if getattr(_prompt_mod, "MODULE_BUILD", "") != _EXPECTED_BUILD:
    _prompt_mod = _importlib.reload(_prompt_mod)

from prompt import (
    SYSTEM_PROMPT,
    # ★ v2.3.0 — 설계 단계 전용 시스템 프롬프트 + 완결성 검사
    PLAN_SYSTEM_PROMPT,
    check_season_arc,
    check_episode_plan,
    extract_beat_plan_section,
    # ★ v2.3.8 — 극화 설계 / 빈칸 / 확정 사실 / 통독 점검
    extract_plan_head,
    parse_plan_gaps,
    plan_scene_types,
    plan_beat_scene_numbers,
    measure_scenes,
    find_banned_names,
    latest_fact_ledger,
    assemble_episode_script,
    review_findings_for_beat,
    length_findings,
    find_negative_action_lines,  # ★ v2.3.17
    build_negative_fix_prompt,
    apply_negative_fixes,
    strip_leading_dialogue_ellipsis,  # ★ v2.3.18
    episode_char_budget,
    build_episode_review_prompt,
    build_fix_beat_prompt,
    select_character_blocks,
    extract_episode_storyline,
    SCENE_LENGTH_BY_TYPE,
    GENRE_RULES,
    SEASON_BEATS_8,
    SEASON_BEATS_6,
    EPISODE_BEATS,
    BEAT_STRUCTURE_TYPES,
    build_locked_block,
    build_season_arc_prompt,
    build_character_expansion_prompt,
    build_episode_character_prompt,
    build_event_expansion_prompt,
    build_extract_elements_prompt,
    build_episode_plan_prompt,
    build_write_episode_beat_prompt,
    build_rewrite_prompt,
    build_structural_rewrite_prompt,
    summarize_episode_context,
    extract_from_creator_json_series,
    get_essence_check,
    sanitize_json_string,
    build_adaptive_context,
    JSON_OUTPUT_RULES,
    # ★ v2.2.0 — 표현 누적 차단 공용 상수 (prompt.py 단일 소스)
    EXPRESSION_LIMITS,
    SKELETON_PATTERNS,
    SKELETON_LIMITS,
    SKELETON_LABELS,
    get_skeleton_limit,
    get_skeleton_label,
    EXEMPT_LIMIT_PER_EP,
)

# ═══════════════════════════════════════════════════════════
# ★ v1.9 패치 A — Writer Engine DOCX 빌더 자산 이식
# (분단 알고리즘 / PROP 메모 strip / INSERT 시스템)
# Writer Engine v3.x main.py의 헬퍼 블록을 그대로 가져와
# Series Engine 컨텍스트에서 동작하도록 통합.
# ═══════════════════════════════════════════════════════════

ENGINE_VERSION = "v2.3.20"
ENGINE_BUILD_DATE = "2026-12-03"


# ═══════════════════════════════════════════════════════════
# ★ v2.0 — 시즌 표현 누적 시스템
# ★ v2.2.0 — 3층 확장 (문장 / 명사 / 구문 골격)
#
# v2.0은 18자 이상 '문장'만 추출했다. 그런데 실제로 반복되는 단위는
# 그보다 훨씬 짧다 — '서랍'(2자), '0.3초'(4자), 'X가 아니다. Y다'(골격).
# 문장 층위만 보면 이 셋이 전부 그물을 빠져나간다.
# v2.2.0은 추출 층위를 명사·계량 표기·구문 골격까지 내린다.
#
# 추가로, 모델은 앞 비트에서 특정 어휘를 몇 번 썼는지 셀 수 없다.
# 프롬프트에 "12회 이하로 써라"라고 적는 것은 세라고 시키는 것이지
# 세어주는 것이 아니다. v2.2.0은 코드가 세서 숫자로 알려준다.
# ═══════════════════════════════════════════════════════════

_EXPR_DB_SCHEMA = 2

# ★ v2.2.1 — 작품별 면제 문구 카운터 키 접두사 (prompt.py와 동일 값)
from prompt import EXEMPT_PREFIX

# 명사 후보 필터
_NOUN_MIN_LEN = 2
_NOUN_MAX_LEN = 4
_NOUN_TOP_N_PER_BEAT = 40  # 비트당 DB에 등록할 상위 명사 개수

# 조사 — 긴 것부터 검사한다 (어절 끝에서 벗겨낸다)
_JOSA_SUFFIXES = (
    "으로서", "으로써", "에서는", "에게서", "이라고", "에게는", "에서도",
    "라고", "에서", "에게", "으로", "께서", "부터", "까지", "마다",
    "조차", "밖에", "처럼", "보다", "한테", "이라", "로서", "로써",
    "들이", "들을", "들은", "들의", "들에", "이나", "이란", "이든",
    "만큼", "이랑", "에는", "에도", "에만", "과의", "와의", "의",
    "이", "가", "을", "를", "은", "는", "에", "와", "과", "도",
    "만", "로", "랑", "께", "라", "야",
)

# 명사로 등록하지 않을 어절 (대명사·부사·접속사·기능어·시나리오 상용어)
_NOUN_STOPWORDS = frozenset({
    "그는", "그녀", "그들", "우리", "저기", "여기", "거기", "누구", "무엇",
    "이것", "그것", "저것", "이때", "그때", "다시", "잠시", "이제", "아직",
    "다만", "그리", "조금", "매우", "너무", "정말", "역시", "결국", "이미",
    "가만", "천천", "조용", "가볍", "무겁", "그대", "잠깐", "동안", "순간",
    "쪽으", "안으", "밖으", "위로", "아래", "사이", "앞에", "뒤에", "옆에",
    "천천히", "조용히", "무언가", "미세하게", "그러나", "하지만", "그리고",
    "그래서", "그러다", "그러자", "그러면", "그런데", "이렇게", "저렇게",
    "그렇게", "어떻게", "얼마나", "함께", "서로", "혼자", "모두", "전부",
    "채로", "듯이", "만큼", "때문", "대로", "동시", "한번", "다음", "마지",
    "여전", "이내", "곧바", "그제", "말없", "아무", "어느", "각자",
    "이건", "이게", "그건", "그게", "저건", "저게", "위에", "아니",
    "하나", "없이", "없는", "있는", "하는", "되는", "그런", "이런",
    "저런", "가만히", "문득", "이윽고", "그대로", "제자리", "그쪽",
    "이쪽", "저쪽", "쪽으로", "그의", "그녀의", "자신", "서로를",
    "센티", "센치", "밀리", "미터", "그램", "킬로", "정도", "가량",
})

# 용언 활용 어미 — 명사 후보에서 제외 (했다/졌다/봤다 계열 어간)
_VERB_TAIL = ("다", "요", "까", "지", "네", "군", "져", "졌", "했", "됐",
              "혔", "겼", "왔", "갔", "봤", "줬", "랐", "났", "텄", "섰",
              "쳤", "쉈", "폈", "켰")

# 구문 골격 패턴 / 상한 / 라벨은 prompt.py에서 단일 관리 (import)


# 한 글자 조사 — 2음절 어절 끝에 붙으면 어간이 1음절이 되어 의미가 없다.
_SINGLE_JOSA = ("이", "가", "을", "를", "은", "는", "에", "의", "도", "만", "로", "와", "과")

# 위 조사 글자로 끝나지만 그 자체가 명사인 2음절 어휘 — 예외 보존
_TWO_CHAR_KEEP = frozenset({
    "종이", "사이", "아이", "나이", "차이", "회의", "합의", "동의", "문의",
    "고의", "성의", "호의", "주의", "노의", "장의", "명의", "정의", "의의",
    "기와", "지도", "인도", "보도", "복도", "수도", "제도", "태도", "각도",
})


def _strip_josa(word: str) -> str:
    """어절 끝의 조사를 한 겹 벗겨 어간을 남긴다.

    형태소 분석기를 쓰지 않는다 (Streamlit Cloud 의존성 최소화).
    '서랍을' → '서랍', '수첩에서' → '수첩' 수준의 근사면 충분하다.
    """
    if len(word) <= _NOUN_MIN_LEN:
        # '손이' '물이' 같은 2음절 어절은 조사를 떼면 1음절만 남는다.
        # 실제 명사('종이' '사이')가 아니면 카운트에서 제외한다.
        if len(word) == 2 and word[-1] in _SINGLE_JOSA and word not in _TWO_CHAR_KEEP:
            return ""
        return word
    for josa in _JOSA_SUFFIXES:
        if word.endswith(josa) and (len(word) - len(josa)) >= _NOUN_MIN_LEN:
            return word[: -len(josa)]
    return word


def _expand_name_tokens(names) -> set:
    """★ v2.2.1 — 인물명 시드에서 제외 토큰을 확장한다.

    백업 JSON의 _names에는 '강 상무', '친구 B'처럼 공백이 섞인 표기가 있다.
    명사 카운터는 어절 단위로 세므로 통짜 문자열은 매칭되지 않는다.
    어절로 쪼개 한글 조각(2~4자)까지 제외 집합에 넣는다.
    """
    out = set()
    for raw in (names or []):
        n = str(raw).strip()
        if not n:
            continue
        out.add(n)
        if ' ' in n:
            for part in n.split():
                part = part.strip()
                if 2 <= len(part) <= 4 and all('가' <= ch <= '힣' for ch in part):
                    out.add(part)
    return out


def _mask_exemptions(text: str, exemptions=None):
    """★ v2.2.1 — 작품별 면제 문구를 본문에서 가려내고 따로 센다.

    〈거래〉의 정산서 규격 '가로 8센티' 같은 표기는 플롯상 필수 물증이라
    계량 패턴 상한 0에 걸리면 안 된다. 그렇다고 무제한 허용하면
    '5센티' '3센티'가 다시 번식한다.
    → 지정된 문구만 마스킹해 일반 계량 카운터에서 빼고,
      '면제:{문구}' 이름으로 EP당 1회 상한을 따로 건다.

    Returns:
        (마스킹된 텍스트, {면제 키: 횟수})
    """
    counts = {}
    if not text or not exemptions:
        return text, counts
    masked = text
    for phrase in exemptions:
        ph = str(phrase).strip()
        if not ph:
            continue
        n = masked.count(ph)
        if n:
            counts[f"{EXEMPT_PREFIX}{ph}"] = n
            masked = masked.replace(ph, "\u3007" * len(ph))
    return masked, counts


def _collect_body_lines(text: str):
    """비트 텍스트에서 시나리오 본문 라인만 골라낸다.

    v2.0 extract_signature_expressions의 전처리를 공용 헬퍼로 분리한 것.
    동작은 그대로다 (회귀 없음).

    Returns:
        (lines, names) — 본문 라인 목록, 감지된 등장인물 이름 집합
    """
    import re as _re
    if not text:
        return [], set()

    # 메타 영역 잘라내기 — '---' 또는 '═══' 이후는 메모
    body = text
    for sep in ['\n---\n', '\n═══', '\n━━━', '\n[BLOCK 2', '\n<WRITER_NOTES']:
        idx = body.find(sep)
        if idx > 0:
            body = body[:idx]

    lines = []
    names = set()

    # 인물 첫 등장 표기 '이름(30대, 남)' → 이름 수집
    for m in _re.finditer(r'([가-힣]{2,4})\s*\(\s*\d+\s*대', body):
        names.add(m.group(1))

    for raw_line in body.split('\n'):
        line = raw_line.strip()
        if not line:
            continue
        # 씬 헤딩 제외
        if _re.match(r'^S#\d+[A-Za-z]?\.', line):
            continue
        # 비트 헤더 / EP 헤더 제외
        if _re.match(r'^(Beat\s+\d+|EP\d+\s*[—\-]|EPISODE\s+\d+|═{3,}|─{3,}|={3,}|━{3,})', line):
            continue
        # 메타 prefix 제외 (간이판)
        if _re.match(r'^[\-•·*⭐★□]\s*(\*\*)?(서사동력|관객 심리|빌런|비밀|장르|본질|SCOPE|AI ESCAPE|fun_engine|absolute_goal|emotion_triggers|Plant|Payoff|핵심|모티프|맥거핀|보이스|액션 아이디어|비트)', line):
            continue
        # 캐릭터 + \t\t + 대사 형식 → 대사 부분만 추출 (화자명은 이름으로 수집)
        m_dialogue = _re.match(r'^([가-힣]{1,5})\s*\t+(.+)$', line)
        if m_dialogue:
            speaker = m_dialogue.group(1).strip()
            if len(speaker) >= 2:
                names.add(speaker)
            line = m_dialogue.group(2).strip()
        lines.append(line)

    return lines, names


def extract_signature_expressions(text: str, min_len: int = 18, max_len: int = 80) -> list:
    """비트 집필 결과 텍스트에서 시그니처 표현(문장)을 추출.

    ★ v2.2.0 — 전처리를 _collect_body_lines로 분리했을 뿐,
       반환값과 동작은 v2.0/v2.1과 완전히 동일하다 (회귀 없음).

    추출 대상:
    - 18자 이상 80자 이하의 문장 (한 문장 단위)
    - 시나리오 본문(지문/대사)만 — 메타·헤더·구분선 제외

    Returns:
        list[str] — 정규화된 표현 목록 (중복 제거)
    """
    import re as _re
    if not text:
        return []

    lines, _names = _collect_body_lines(text)

    # 문장 단위 분리 (마침표·물음표·느낌표 뒤)
    text_joined = ' '.join(lines)
    sentences = _re.split(r'(?<=[.!?])\s+', text_joined)

    expressions = []
    seen = set()
    for sent in sentences:
        s = sent.strip()
        # 길이 필터
        if not (min_len <= len(s) <= max_len):
            continue
        # 정규화 — 끝의 구두점 제거 후 중복 검사
        norm = s.rstrip('.!?').strip()
        if norm in seen:
            continue
        seen.add(norm)
        expressions.append(s)

    return expressions


def extract_expression_layers(text: str, exclude_names=None, exemptions=None) -> dict:
    """★ v2.2.0 — 3층 추출. 문장 / 명사 / 구문 골격.

    Args:
        text: 비트 집필 결과 텍스트
        exclude_names: 명사 카운트에서 제외할 등장인물 이름 집합
        exemptions: ★ v2.2.1 — 작품별 면제 문구 목록 (플롯 필수 계량 등)

    Returns:
        {
          'sentences': list[str],       # 기존 반환값과 동일
          'nouns': dict[str, int],      # 어간별 출현 횟수
          'skeletons': dict[str, int],  # 골격 이름별 출현 횟수
          'names': set[str],            # 이 텍스트에서 감지된 인물 이름
        }
    """
    import re as _re

    result = {"sentences": [], "nouns": {}, "skeletons": {}, "names": set()}
    if not text:
        return result

    lines, names = _collect_body_lines(text)
    result["names"] = names
    result["sentences"] = extract_signature_expressions(text)

    excluded = _expand_name_tokens(exclude_names) | _expand_name_tokens(names)

    # ① 명사 층위 — 하드코딩 금지. 빈도 기반 동적 추출.
    # ★ v2.2.1 — 면제 문구는 명사 카운트에서도 가린다.
    #   '가로 8센티'를 허용해 놓고 '센티'가 명사로 쌓이면 앞뒤가 안 맞는다.
    noun_counts = {}
    for line in lines:
        line, _ = _mask_exemptions(line, exemptions)
        for chunk in _re.findall(r'[가-힣]+', line):
            stem = _strip_josa(chunk)
            if not stem:
                continue
            if not (_NOUN_MIN_LEN <= len(stem) <= _NOUN_MAX_LEN):
                continue
            # 용언 활용형 제외 (한다/했다/있다/본다/펼쳐져 …)
            if stem.endswith(_VERB_TAIL):
                continue
            if stem in _NOUN_STOPWORDS or stem in excluded:
                continue
            noun_counts[stem] = noun_counts.get(stem, 0) + 1

    # 상위 N개만 등록 (DB 비대화 방지)
    top_nouns = sorted(noun_counts.items(), key=lambda x: -x[1])[:_NOUN_TOP_N_PER_BEAT]
    result["nouns"] = {w: c for w, c in top_nouns}

    # ② 구문 골격 층위 — 문자열이 아니라 틀을 센다.
    # ★ v2.2.1 — 면제 문구는 먼저 가려낸 뒤 별도 키로 집계한다.
    body_joined = '\n'.join(lines)
    body_masked, exempt_counts = _mask_exemptions(body_joined, exemptions)
    skel_counts = dict(exempt_counts)
    for name, pattern in SKELETON_PATTERNS:
        n = len(_re.findall(pattern, body_masked))
        if n:
            skel_counts[name] = skel_counts.get(name, 0) + n
    result["skeletons"] = skel_counts

    return result


def _empty_expression_db() -> dict:
    return {
        "_schema": _EXPR_DB_SCHEMA,
        "sentences": {},
        "nouns": {},
        "skeletons": {},
        "per_episode": {},
        "_names": [],
    }


def migrate_expression_db(db) -> dict:
    """★ v2.2.0 — 구버전 평면 스키마 → 층위 스키마 하위호환 변환.

    v2.0/v2.1 백업 JSON의 season_expression_db는 { "문장": 횟수 } 평면 dict다.
    이 값을 'sentences'로 옮기고 나머지 층은 빈 값으로 시작한다.
    입력 dict 객체를 그대로 mutate 한다 (session_state 참조 유지).
    """
    if not isinstance(db, dict):
        return _empty_expression_db()

    # 이미 신 스키마
    if isinstance(db.get("sentences"), dict):
        db.setdefault("_schema", _EXPR_DB_SCHEMA)
        db.setdefault("nouns", {})
        db.setdefault("skeletons", {})
        db.setdefault("per_episode", {})
        db.setdefault("_names", [])
        return db

    # 구 스키마 (평면) — 값이 int인 항목만 문장으로 인정
    flat = {k: v for k, v in db.items() if isinstance(v, int) and not str(k).startswith("_")}
    db.clear()
    db.update(_empty_expression_db())
    db["sentences"] = flat
    return db


def update_season_expression_db(
    db: dict, new_text: str, ep_num: int, beat_num: int, exemptions=None,
) -> dict:
    """시즌 표현 누적 DB 갱신.

    ★ v2.2.0 — 3층 누적 + EP 단위 카운터 병행.

    Args:
        db: 현재 누적 DB (v2.2 층위 스키마 / 구버전 평면 스키마 모두 허용)
        new_text: 방금 집필 완료된 비트 텍스트
        ep_num: EP 번호
        beat_num: Beat 번호 (0이면 해당 EP 카운터 리셋)

    Returns:
        갱신된 DB (입력 db 객체를 그대로 mutate 후 반환)
    """
    db = migrate_expression_db(db)

    known_names = set(db.get("_names") or [])
    layers = extract_expression_layers(
        new_text, exclude_names=known_names, exemptions=exemptions,
    )
    known_names |= set(layers.get("names") or set())
    db["_names"] = sorted(known_names)

    ep_key = str(ep_num)
    per_ep = db.setdefault("per_episode", {})
    # Beat 0 = 새 에피소드 시작 → EP 단위 카운터 리셋 (시즌 누적은 유지)
    if beat_num == 0 or ep_key not in per_ep:
        per_ep[ep_key] = {"sentences": {}, "nouns": {}, "skeletons": {}}
    bucket = per_ep[ep_key]
    bucket.setdefault("sentences", {})
    bucket.setdefault("nouns", {})
    bucket.setdefault("skeletons", {})

    # ① 문장 — 비트당 1회 (기존 v2.0 동작 유지)
    for expr in layers.get("sentences", []):
        norm = expr.strip().rstrip('.!?').strip()
        if not norm:
            continue
        db["sentences"][norm] = db["sentences"].get(norm, 0) + 1
        bucket["sentences"][norm] = bucket["sentences"].get(norm, 0) + 1

    # ② 명사 — 실제 출현 횟수만큼 누적
    for word, cnt in (layers.get("nouns") or {}).items():
        db["nouns"][word] = db["nouns"].get(word, 0) + cnt
        bucket["nouns"][word] = bucket["nouns"].get(word, 0) + cnt

    # ③ 구문 골격 — 실제 출현 횟수만큼 누적
    for name, cnt in (layers.get("skeletons") or {}).items():
        db["skeletons"][name] = db["skeletons"].get(name, 0) + cnt
        bucket["skeletons"][name] = bucket["skeletons"].get(name, 0) + cnt

    return db


def rebuild_expression_db(episode_beats: dict, exemptions=None, seed_names=None) -> dict:
    """★ v2.2.0 — episode_beats 전체를 다시 훑어 DB를 재구축.

    다시 쓰기(리라이트)로 기존 비트가 교체되면 증분 누적이 어긋난다.
    그럴 때는 전체 재계산이 가장 안전하다. 64비트 기준 1초 안쪽.
    """
    db = _empty_expression_db()
    # ★ v2.2.1 — 백업 JSON에 시드된 고정 인물명은 재구축 후에도 유지한다.
    if seed_names:
        db["_names"] = sorted(set(seed_names))
    if not episode_beats:
        return db

    def _sort_key(k):
        try:
            e, b = str(k).split("_")
            return (int(e), int(b))
        except Exception:
            return (999, 999)

    for key in sorted(episode_beats.keys(), key=_sort_key):
        text = episode_beats.get(key) or ""
        try:
            e_str, b_str = str(key).split("_")
            e_num, b_num = int(e_str), int(b_str)
        except Exception:
            continue
        update_season_expression_db(db, text, e_num, b_num, exemptions=exemptions)
    return db


def get_overused_expressions(db, thresholds=None):
    """누적 상한을 넘은 항목 반환.

    ★ v2.2.0 — 층위별 임계값 분리.

    Args:
        db: 표현 누적 DB
        thresholds: dict — {'sentences':3, 'nouns':12, 'skeletons':3}
                    int  — 구버전 호환 모드 (문장 층위만, list 반환)

    Returns:
        dict {'sentences': [(표현, 횟수)], 'nouns': [...], 'skeletons': [...]}
        (thresholds가 int이면 구버전과 동일하게 list 반환)
    """
    # 구버전 호출 호환 — get_overused_expressions(db, 3)
    if isinstance(thresholds, int):
        flat = db.get("sentences") if isinstance(db, dict) and isinstance(db.get("sentences"), dict) else db
        if not flat:
            return []
        items = [(e, c) for e, c in flat.items() if isinstance(c, int) and c >= thresholds]
        items.sort(key=lambda x: -x[1])
        return items

    result = {"sentences": [], "nouns": [], "skeletons": []}
    if not isinstance(db, dict) or not db:
        return result

    th = dict(EXPRESSION_LIMITS)
    if isinstance(thresholds, dict):
        th.update(thresholds)

    if not isinstance(db.get("sentences"), dict):
        db = migrate_expression_db(dict(db))

    for layer in ("sentences", "nouns", "skeletons"):
        source = db.get(layer) or {}
        if layer == "skeletons":
            items = [(k, c) for k, c in source.items() if c > get_skeleton_limit(k)]
        else:
            items = [(k, c) for k, c in source.items() if c >= th[layer]]
        items.sort(key=lambda x: -x[1])
        result[layer] = items

    return result


# ═══════════════════════════════════════════════════════════
# ★ v2.2.0 — 집필 직후 금지 패턴 자동 검증 (표시 전용)
# 차단하지 않는다. 자동 치환도 하지 않는다.
# 검출 결과를 보여주고 재생성 여부는 작가가 판단한다.
# ═══════════════════════════════════════════════════════════

_VALIDATION_CHECKS = [
    # (id, 이름, 정규식, severity, 비트당 허용 횟수)
    ("C1", "비트 헤더 유출", r'^\s*\|\s*\[[A-Z]{3}\]\s*\|', "error", 0),
    ("C2", "엔진 메타 유출", r'(?:^|\n)\s*(?:비트\s*\d|Beat\s*\d|SCOPE|AI ESCAPE|Plant\s*[:：]|Payoff\s*[:：])', "error", 0),
    ("C3", "카메라 지시", r'탑다운|버즈아이|카메라가|카메라는|클로즈업으로|줌인|패닝', "warning", 0),
    ("C4", "계량 시간 표기", r'\d+(?:\.\d+)?\s*초(?![·가-힣])', "warning", 0),
    ("C4b", "계량 치수 표기", r'\d+(?:\.\d+)?\s*(?:센티|센치|밀리)', "warning", 0),
    ("C5", "대구 구문 초과", r'아니다\.|아니라\s', "warning", 1),
    ("C6", "이중 씬번호", r'S#\d+\.\s*S#\d+', "error", 0),
    ("C7", "시간 표기 비표준", r'—\s*(?:아침|정오|한밤중|늦은 밤|이른 아침|해질녘|황혼)', "warning", 0),
    # ★ v2.3.20 — 기준 사건 일수는 씬 헤딩에만 쓴다 (대사·문자·메모에 '38일째', '서른여드레째'가 찍히던 문제)
    ("C8", "헤딩 밖 일수 표기", r'^(?!\s*S#).*?(\d+\s*일째|(?:열|스무|서른|마흔|쉰)(?:하루|이틀|사흘|나흘|닷새|엿새|이레|여드레|아흐레|날)째)', "warning", 0),
]


def validate_beat_output(text: str, ep_num: int, beat_num: int, db=None, exemptions=None) -> dict:
    """집필 결과에서 금지 패턴을 검출해 목록으로 돌려준다.

    Returns:
        {
          'errors':   [(id, 이름, 횟수, 예시)],
          'warnings': [(id, 이름, 횟수, 예시)],
          'infos':    [(항목, 메시지)],
        }
    """
    import re as _re
    out = {"errors": [], "warnings": [], "infos": []}
    if not text:
        return out

    # 본문만 검사 (자가검증 메모는 제외 — 메모에는 SCOPE 등이 정상적으로 있다)
    body = text
    idx = body.find('\n---\n')
    if idx > 0:
        body = body[:idx]

    # ★ v2.2.1 — 작품별 면제 문구는 검사 대상에서 가린다.
    # '가로 8센티' 같은 플롯 필수 계량이 C4에 걸려 매번 경고가 뜨면
    # 경고 자체가 무의미해진다.
    body, _exempt_hits = _mask_exemptions(body, exemptions)

    for cid, cname, pattern, severity, allowed in _VALIDATION_CHECKS:
        try:
            matches = _re.findall(pattern, body, flags=_re.MULTILINE)
        except Exception:
            continue
        n = len(matches)
        if n > allowed:
            sample = ""
            m = _re.search(pattern, body, flags=_re.MULTILINE)
            if m:
                start = max(0, m.start() - 18)
                sample = body[start:m.end() + 18].replace('\n', ' ').strip()
            entry = (cid, cname, n, sample)
            if severity == "error":
                out["errors"].append(entry)
            else:
                out["warnings"].append(entry)

    # C8 — 명사 상한 근접 (DB 조회)
    if isinstance(db, dict):
        per_ep = db.get("per_episode") or {}
        bucket = per_ep.get(str(ep_num)) or {}
        noun_limit = EXPRESSION_LIMITS.get("nouns", 12)
        hot = [
            (w, c) for w, c in (bucket.get("nouns") or {}).items()
            if c >= noun_limit
        ]
        hot.sort(key=lambda x: -x[1])
        for w, c in hot[:8]:
            out["infos"].append((w, f"EP{ep_num} 누적 {c}회 — 상한 {noun_limit} 도달"))

        skel_bucket = bucket.get("skeletons") or {}
        for name, cnt in sorted(skel_bucket.items(), key=lambda x: -x[1]):
            limit = get_skeleton_limit(name)
            if cnt > limit:
                label = get_skeleton_label(name)
                out["infos"].append((label, f"EP{ep_num} 누적 {cnt}회 — 상한 {limit} 초과"))

    return out


# ─────────────────────────────────────
# 지문(액션 라인) 자동 분단 헬퍼
# AI가 6~9문장을 한 문단에 몰아넣은 경우, 의미 비트 단위로 분단.
# AI의 시적 의도가 명확한 경우(짧은 단락)는 절대 건드리지 않음.
# ─────────────────────────────────────

# 분단 임계값
_ACTION_SPLIT_CHAR_THRESHOLD = 150
_ACTION_SPLIT_SENTENCE_THRESHOLD = 7
_ACTION_SPLIT_HARD_CHARS = 240
_ACTION_SPLIT_HARD_SENTENCES = 9


def _split_sentences(text: str):
    """한국어 지문을 문장 단위로 쪼갠다."""
    import re as _re
    parts = _re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in parts if s.strip()]


def _detect_paragraph_break_index(sentences: list) -> int:
    """문장 리스트에서 가장 자연스러운 분단 위치(인덱스)를 찾는다."""
    import re as _re
    n = len(sentences)
    if n < 4:
        return -1

    candidates = []
    for i in range(2, n - 1):
        cur = sentences[i]
        prev = sentences[i - 1]
        score = 0

        # 시간 압축 / 큰 상황 전환
        time_break_patterns = [
            r'수업이?\s*(끝나|진행)',
            r'시간이\s*(흐른|지난|경과)',
            r'(다음\s*날|이튿날|새벽|아침|저녁|밤)',
            r'몇\s*(분|시간|일)\s*(후|뒤)',
            r'(직후|잠시\s*후|곧)',
        ]
        for pat in time_break_patterns:
            if _re.search(pat, cur):
                score += 10
                break

        if _re.search(r'(혼자|홀로|단독)', cur):
            score += 6

        space_patterns = [
            r'^(긴\s|넓은\s|좁은\s|텅\s|빈\s|새|작은\s|커다란\s)',
            r'^(테이블|벽|창|문|바닥|천장|복도|골목)\s',
            r'^(아일랜드|카운터|책상|의자|침대|소파)\s',
            r'^[가-힣]+\s위에',
        ]
        prev_has_actor = bool(
            _re.search(r'[가-힣]{2,4}이\s', prev) or _re.search(r'[가-힣]{2,4}가\s', prev)
        )
        cur_is_space = any(_re.search(pat, cur) for pat in space_patterns)
        if prev_has_actor and cur_is_space:
            score += 5

        prev_actor = _re.match(r'^([가-힣]{2,4})(이|가)\s', prev)
        cur_actor = _re.match(r'^([가-힣]{2,4})(이|가)\s', cur)
        if prev_actor and cur_actor and prev_actor.group(1) != cur_actor.group(1):
            score += 4

        center_distance = abs(i - n // 2)
        position_bonus = max(0, 3 - center_distance)
        score += position_bonus

        if score >= 5:
            candidates.append((i, score))

    if not candidates:
        return -1
    candidates.sort(key=lambda x: -x[1])
    return candidates[0][0]


def _split_action_paragraph(text: str, _depth: int = 0) -> list:
    """지문 단락이 임계값을 넘으면 의미 비트 단위로 분할.

    ★ v1.9 안전 가드: 재귀 깊이 제한 + 동일 출력 감지로 무한 재귀 방지.
    """
    text = text.strip()
    if not text:
        return [text]

    # 재귀 깊이 제한 — 100단계 이상은 그대로 반환
    if _depth >= 100:
        return [text]

    char_len = len(text)
    sentences = _split_sentences(text)
    sent_count = len(sentences)

    triggered_by_length = char_len >= _ACTION_SPLIT_CHAR_THRESHOLD
    triggered_by_sentence = (char_len >= 100 and sent_count >= _ACTION_SPLIT_SENTENCE_THRESHOLD)

    if not (triggered_by_length or triggered_by_sentence):
        return [text]

    # 문장이 1개 이하면 분할 불가
    if sent_count <= 1:
        return [text]

    split_idx = _detect_paragraph_break_index(sentences)
    if split_idx < 0:
        if char_len < _ACTION_SPLIT_HARD_CHARS and sent_count < _ACTION_SPLIT_HARD_SENTENCES:
            return [text]
        split_idx = sent_count // 2

    # 분할 인덱스가 양 끝이면 분할 무효 — 그대로 반환
    if split_idx <= 0 or split_idx >= sent_count:
        return [text]

    part1 = ' '.join(sentences[:split_idx])
    part2 = ' '.join(sentences[split_idx:])

    # 분할 결과가 원본과 거의 동일하면 (분할 실패) 종료
    if len(part1) == 0 or len(part2) == 0:
        return [text]
    if part1 == text or part2 == text:
        return [text]

    return [part1] + _split_action_paragraph(part2, _depth + 1)


# ─────────────────────────────────────
# PROP CONTINUITY 메모 / 자가 검증 태그 자동 제거
# ─────────────────────────────────────

import re as _re_prop


def _strip_prop_state_memos(text: str) -> str:
    """텍스트에서 [소품 상태 / ...] 메모, GENRE_*_CHECK 태그 등을 제거."""
    if not text:
        return text

    pattern_codeblock = _re_prop.compile(
        r'```[^\n]*\n\[소품\s*상태[^\]]*\][\s\S]*?```',
        _re_prop.MULTILINE,
    )
    text = pattern_codeblock.sub('', text)

    pattern_inline = _re_prop.compile(
        r'\n*\[소품\s*상태[^\]]*\]\s*\n'
        r'(?:[\s]*[-•·][^\n]*\n?)+',
        _re_prop.MULTILINE,
    )
    text = pattern_inline.sub('\n', text)

    pattern_internal = _re_prop.compile(
        r'\n*\[?(?:INTERNAL|작가\s*노트|작가노트|소품\s*추적)[^\]]*\]?\s*\n'
        r'(?:\[소품\s*상태[^\]]*\]\s*\n)?'
        r'(?:[\s]*[-•·][^\n]*\n?)+',
        _re_prop.IGNORECASE | _re_prop.MULTILINE,
    )
    text = pattern_internal.sub('\n', text)

    for tag in ('GENRE_BOOSTER_CHECK', 'HELPER_CHARACTER_CHECK', 'GENRE_ESSENCE_CHECK'):
        pattern = _re_prop.compile(
            r'\n*<' + tag + r'>[\s\S]*?</' + tag + r'>\n*',
            _re_prop.IGNORECASE,
        )
        text = pattern.sub('\n', text)

    pattern_check_header = _re_prop.compile(
        r'\n*\[★?\s*비트\s*종료[^\]]*(?:GENRE_BOOSTER_CHECK|GENRE_ESSENCE_CHECK)[^\]]*\][\s\S]*?(?=\n\[|\nS#|\n$|\Z)',
        _re_prop.IGNORECASE,
    )
    text = pattern_check_header.sub('\n', text)

    text = _re_prop.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


# ─────────────────────────────────────
# INSERT 시스템 (화면 텍스트 표기)
# ─────────────────────────────────────

import re as _re_insert

_INSERT_LABEL_KEYWORDS = [
    '카톡', '메신저', '라인', '디스코드', '카카오톡',
    '문자', 'SMS', 'MMS',
    '이메일', '메일',
    '유튜브', 'YouTube', 'youtube', 'TV', '뉴스', '방송',
    'SNS', '인스타', '인스타그램', '페이스북', '트위터', 'X', '틱톡', 'DM',
    '검색', '구글', '네이버', '다음',
    '노트', '일기', '메모', '편지', '손글씨', '쪽지',
    '신문', '잡지', '기사', '헤드라인',
    '자막',
    '알림',
    '핸드폰', '핸드폰 화면', '폰', '폰 화면', '화면',
]


def _is_insert_label(text: str) -> bool:
    text = text.strip()
    if not (text.startswith('[') and ']' in text):
        return False
    label_match = _re_insert.match(r'^\[([^\]]+)\]', text)
    if not label_match:
        return False
    label_inner = label_match.group(1)
    return any(kw in label_inner for kw in _INSERT_LABEL_KEYWORDS)


def _parse_insert_blocks(text: str) -> list:
    """여러 줄 텍스트를 받아 INSERT 블록과 일반 텍스트로 분리."""
    if not text or not text.strip():
        return []

    lines = text.split('\n')
    items = []
    i = 0
    n = len(lines)
    accumulated_action = []

    def flush_action():
        if accumulated_action:
            joined = '\n'.join(accumulated_action).strip()
            if joined:
                items.append({'type': 'action', 'data': joined})
            accumulated_action.clear()

    while i < n:
        line = lines[i]
        line_stripped = line.strip()

        # 형식 A: INSERT — / INSERT - / INSERT:
        if _re_insert.match(r'^INSERT\s*[—\-:]', line_stripped, _re_insert.IGNORECASE):
            flush_action()
            header = line_stripped
            body_lines = []
            i += 1
            while i < n:
                bl = lines[i].strip()
                if _re_insert.match(r'^\[/INSERT\]?$', bl, _re_insert.IGNORECASE):
                    i += 1
                    break
                if not bl:
                    j = i + 1
                    while j < n and not lines[j].strip():
                        j += 1
                    if j >= n:
                        i = j
                        break
                    next_line = lines[j].strip()
                    if _re_insert.match(r'^\[/INSERT\]?$', next_line, _re_insert.IGNORECASE):
                        i = j + 1
                        break
                    if not _re_insert.match(r"^['\"\u2018\u2019\u201C\u201D]", next_line):
                        i = j
                        break
                    i += 1
                    continue
                body_lines.append(bl)
                i += 1
            items.append({
                'type': 'insert_block',
                'data': {'header': header, 'body': body_lines},
            })
            continue

        if _is_insert_label(line_stripped):
            flush_action()
            items.append({'type': 'insert_label', 'data': line_stripped})
            i += 1
            continue

        if _re_insert.match(r'^\[/INSERT\]?$', line_stripped, _re_insert.IGNORECASE):
            i += 1
            continue

        accumulated_action.append(line)
        i += 1

    flush_action()
    return items


def _parse_insert_label(text: str) -> tuple:
    """형식 B 라벨 한 줄을 (label, body)로 분리."""
    m = _re_insert.match(r'^(\[[^\]]+\])\s*(.*)$', text.strip())
    if m:
        return m.group(1), m.group(2).strip()
    return text, ""


# ──────────────────────────────────────────────
# Page Config
# ──────────────────────────────────────────────
st.set_page_config(
    page_title="BLUE JEANS · Series Engine",
    page_icon="👖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ──────────────────────────────────────────────
# ★ v2.0 — Sidebar Engine Info (Writer/Creator Engine과 동일 톤)
# ──────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style="padding:12px;background:#F0F2FF;border-radius:8px;border-left:3px solid #191970;font-family:'Pretendard',sans-serif;">
        <div style="font-size:.72rem;color:#191970;font-weight:700;letter-spacing:.05em;margin-bottom:4px;">ENGINE INFO</div>
        <div style="font-size:1.05rem;font-weight:700;color:#191970;">Series Engine</div>
        <div style="font-size:1.25rem;font-weight:900;color:#FFCB05;background:#191970;padding:2px 8px;border-radius:4px;display:inline-block;margin-top:4px;">
            {ENGINE_VERSION}
        </div>
        <div style="font-size:.7rem;color:#666;margin-top:8px;">
            Build: {ENGINE_BUILD_DATE}<br>
            Creator Engine v2.5.3+ 호환<br>
            Writer Engine 양식 정합
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.caption("버전이 최신인지 확인하세요.")

    # ★ v2.0 — 시즌 표현 누적 현황 (집필 중일 때만)
    # ★ v2.2.0 — 3층(문장/명사/구문 골격) 표시로 확장
    _expr_db = st.session_state.get("season_expression_db", {}) or {}
    if _expr_db:
        _expr_db = migrate_expression_db(_expr_db)
        _over = get_overused_expressions(_expr_db)
        _n_sent = len(_expr_db.get("sentences") or {})
        _n_noun = len(_expr_db.get("nouns") or {})
        _o_sent = len(_over.get("sentences") or [])
        _o_noun = len(_over.get("nouns") or [])
        _o_skel = len(_over.get("skeletons") or [])
        _top_noun = ""
        _nouns_sorted = sorted((_expr_db.get("nouns") or {}).items(), key=lambda x: -x[1])[:3]
        if _nouns_sorted:
            _top_noun = " · ".join(f"{w} {c}" for w, c in _nouns_sorted)
        st.markdown(f"""
        <div style="padding:10px;background:#FFF9E6;border-radius:8px;border-left:3px solid #FFCB05;margin-top:12px;font-family:'Pretendard',sans-serif;">
            <div style="font-size:.7rem;color:#7A6500;font-weight:700;letter-spacing:.05em;margin-bottom:4px;">★ 시즌 표현 누적 (v2.2)</div>
            <div style="font-size:.78rem;color:#1A1A2E;line-height:1.5;">
                문장 {_n_sent}개 / 상한초과 <b style="color:#D32F2F">{_o_sent}</b><br>
                명사 {_n_noun}개 / 상한초과 <b style="color:#D32F2F">{_o_noun}</b><br>
                구문 골격 상한초과 <b style="color:#D32F2F">{_o_skel}</b>
            </div>
            <div style="font-size:.62rem;color:#888;margin-top:4px;">최다 명사: {_top_noun or '—'}</div>
            <div style="font-size:.62rem;color:#888;margin-top:2px;">다음 비트 프롬프트에 실측 카운터 주입</div>
        </div>
        """, unsafe_allow_html=True)

# ──────────────────────────────────────────────
# Custom CSS — Creator Engine 디자인 시스템 통일
# ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');
@import url('https://cdn.jsdelivr.net/gh/projectnoonnu/2408-3@latest/Paperlogy.css');
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&display=swap');

:root {
    --navy: #191970;
    --y: #FFCB05;
    --bg: #F7F7F5;
    --card: #FFFFFF;
    --card-border: #E2E2E0;
    --t: #1A1A2E;
    --r: #D32F2F;
    --g: #2EC484;
    --dim: #8E8E99;
    --light-bg: #EEEEF6;
    --serif: 'Paperlogy', 'Noto Serif KR', 'Georgia', serif;
    --display: 'Playfair Display', 'Paperlogy', 'Georgia', serif;
    --body: 'Pretendard', -apple-system, sans-serif;
    --heading: 'Paperlogy', 'Pretendard', sans-serif;
}

/* ── 기본 타이포 ── */
html, body, [class*="css"] {
    font-family: var(--body);
    color: var(--t);
    -webkit-font-smoothing: antialiased;
}

/* ══ 라이트모드 강제 ══ */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"],
[data-testid="stMainBlockContainer"], [data-testid="stHeader"],
[data-testid="stBottom"] {
    background-color: var(--bg) !important;
    color: var(--t) !important;
}
.stMarkdown, .stText, .stCode {
    color: var(--t) !important;
}
h1, h2, h3, h4, h5, h6 { color: var(--navy) !important; font-family: var(--heading) !important; }
p, span, label, div, li { color: inherit; }

/* ── 사이드바 숨김 ── */
section[data-testid="stSidebar"] { display: none; }

/* ══ 입력 위젯 ══ */
.stTextInput input, .stTextArea textarea,
[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea {
    background-color: var(--card) !important;
    color: var(--t) !important;
    border: 1.5px solid var(--card-border) !important;
    border-radius: 8px !important;
    font-family: var(--body) !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 0.8rem !important;
    transition: border-color 0.2s;
}
.stTextInput input:focus, .stTextArea textarea:focus,
[data-testid="stTextInput"] input:focus, [data-testid="stTextArea"] textarea:focus {
    border-color: var(--navy) !important;
    box-shadow: 0 0 0 2px rgba(25,25,112,0.08) !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder,
[data-testid="stTextInput"] input::placeholder, [data-testid="stTextArea"] textarea::placeholder {
    color: var(--dim) !important;
    font-size: 0.85rem !important;
}
/* selectbox */
.stSelectbox > div > div, [data-baseweb="select"] > div, [data-baseweb="select"] input {
    background-color: var(--card) !important;
    color: var(--t) !important;
    border-color: var(--card-border) !important;
    border-radius: 8px !important;
}
[data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"], [role="option"] {
    background-color: var(--card) !important;
    color: var(--t) !important;
}
[role="option"]:hover { background-color: var(--light-bg) !important; }
/* label */
.stTextInput label, .stTextArea label, .stSelectbox label, .stRadio label {
    color: var(--t) !important;
    font-weight: 600 !important;
    font-size: 0.82rem !important;
    margin-bottom: 0.3rem !important;
}

/* ══ 버튼 ══ */
.stButton > button {
    color: var(--t) !important;
    border: 1.5px solid var(--card-border) !important;
    background-color: var(--card) !important;
    border-radius: 8px !important;
    font-family: var(--body) !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    padding: 0.5rem 1.2rem !important;
    transition: all 0.2s;
}
.stButton > button:hover {
    border-color: var(--navy) !important;
    box-shadow: 0 2px 8px rgba(25,25,112,0.08) !important;
}
.stButton > button[kind="primary"],
.stButton > button[data-testid="stBaseButton-primary"] {
    background-color: var(--y) !important;
    color: var(--navy) !important;
    border-color: var(--y) !important;
    font-weight: 700 !important;
}
.stButton > button[kind="primary"]:hover,
.stButton > button[data-testid="stBaseButton-primary"]:hover {
    background-color: #E8B800 !important;
    box-shadow: 0 2px 12px rgba(255,203,5,0.3) !important;
}

/* ══ Expander ══ */
.stExpander, details, details summary {
    background-color: var(--card) !important;
    color: var(--t) !important;
    border: 1px solid var(--card-border) !important;
    border-radius: 8px !important;
}
details[open] > div { background-color: var(--card) !important; }
.stExpander summary, .stExpander summary span { color: var(--t) !important; }

/* ══ Alert ══ */
.stAlert { color: var(--t) !important; border-radius: 8px !important; }

/* ══ 내부 컨테이너 투명 ══ */
[data-testid="stVerticalBlock"], [data-testid="stHorizontalBlock"],
[data-testid="stColumn"] { background-color: transparent !important; }

/* ══ Metric ══ */
[data-testid="stMetric"] { background-color: var(--card) !important; color: var(--t) !important; }
[data-testid="stMetric"] label { color: var(--dim) !important; }
.stCaption, small { color: var(--dim) !important; }

/* ═══════════════════════════════════
   브랜딩 & 커스텀 컴포넌트
   ═══════════════════════════════════ */

.header {
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--navy);
    letter-spacing: 0.15em;
    margin-bottom: 0;
    font-family: var(--heading);
}

.brand-title {
    font-size: 2.6rem;
    font-weight: 900;
    color: var(--navy);
    font-family: var(--display);
    letter-spacing: -0.02em;
    margin-bottom: 0.15rem;
    position: relative;
    display: inline-block;
}
.brand-title::after {
    content: '';
    position: absolute;
    bottom: 2px;
    left: 0;
    width: 100%;
    height: 4px;
    background: var(--y);
    border-radius: 2px;
}

.sub {
    font-size: 0.7rem;
    color: var(--dim);
    letter-spacing: 0.15em;
    margin-top: 0.5rem;
    margin-bottom: 1.5rem;
}

/* ── 카드 ── */
.card {
    background: var(--card);
    border: 1px solid var(--card-border);
    border-radius: 10px;
    padding: 1.2rem;
    margin-bottom: 0.8rem;
    box-shadow: 0 1px 4px rgba(0,0,0,0.03);
    transition: all 0.2s;
}
.card:hover {
    border-color: var(--navy);
    box-shadow: 0 3px 12px rgba(25,25,112,0.07);
    transform: translateY(-1px);
}

/* ── 콜아웃 ── */
.callout {
    background: var(--light-bg);
    border-left: 4px solid var(--navy);
    padding: 0.9rem 1.1rem;
    margin: 0.5rem 0;
    border-radius: 0 8px 8px 0;
    font-size: 0.88rem;
    color: var(--t);
}

/* ── 섹션 라벨 ── */
.cl {
    color: var(--navy);
    font-weight: 700;
    font-size: 0.72rem;
    letter-spacing: 0.03em;
    margin-bottom: 0.3rem;
    text-transform: uppercase;
}

/* ── 정보 블록 ── */
.ri {
    background: var(--light-bg);
    border-radius: 8px;
    padding: 0.9rem 1rem;
    margin-bottom: 0.5rem;
    font-size: 0.88rem;
    line-height: 1.6;
}
.rl {
    color: var(--navy);
    font-weight: 700;
    font-size: 0.72rem;
    letter-spacing: 0.02em;
}

/* ── 뱃지 ── */
.badge {
    display: inline-block;
    padding: 0.2rem 0.6rem;
    border-radius: 5px;
    font-size: 0.7rem;
    font-weight: 600;
}
.b-done { background: var(--g); color: #fff; }
.b-run  { background: var(--y); color: var(--navy); }
.b-not  { background: #E8E8F0; color: var(--dim); }

/* ── 노란 섹션 헤더 ── */
.section-header {
    background: var(--y);
    color: var(--navy);
    padding: 0.6rem 1rem;
    border-radius: 6px;
    font-weight: 800;
    font-size: 1rem;
    font-family: var(--heading);
    margin: 1.5rem 0 0.8rem 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.section-header .en {
    font-family: var(--display);
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    opacity: 0.7;
}

/* ══ Stepper ══ */
.stepper {
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 1.5rem 0 2rem 0;
    gap: 0;
}
.step-wrap {
    display: flex;
    flex-direction: column;
    align-items: center;
}
.step-circle {
    width: 34px;
    height: 34px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.78rem;
    font-weight: 700;
    flex-shrink: 0;
    border: 2px solid transparent;
    transition: all 0.2s;
}
.step-circle.active {
    background: var(--y);
    color: var(--navy);
    border-color: var(--y);
    box-shadow: 0 0 0 4px rgba(255,203,5,0.2);
}
.step-circle.done {
    background: var(--g);
    color: #fff;
    border-color: var(--g);
}
.step-circle.upcoming {
    background: #EDEDF0;
    color: var(--dim);
    border-color: #D8D8E0;
}
.step-label {
    font-size: 0.6rem;
    margin-top: 0.35rem;
    text-align: center;
    width: 55px;
    font-weight: 500;
}
.step-label.active { color: var(--navy); font-weight: 700; }
.step-label.done { color: var(--g); font-weight: 600; }
.step-label.upcoming { color: var(--dim); }
.step-line {
    width: 30px;
    height: 2px;
    margin: 0 2px;
    flex-shrink: 0;
    border-radius: 1px;
}
.step-line.done { background: var(--g); }
.step-line.upcoming { background: #D8D8E0; }

/* ══ 에피소드 탭 ══ */
.ep-tabs {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin: 0.8rem 0;
}
.ep-tab {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 0.35rem 0.9rem;
    border-radius: 6px;
    font-size: 0.78rem;
    font-weight: 700;
    font-family: var(--body);
    transition: all 0.2s;
}
.ep-tab.done { background: var(--g); color: #fff; }
.ep-tab.current { background: var(--y); color: var(--navy); box-shadow: 0 0 0 3px rgba(255,203,5,0.2); }
.ep-tab.pending { background: #EDEDF0; color: var(--dim); }

/* ══ 비트 프로그레스 ══ */
.beat-row {
    display: flex;
    gap: 0.35rem;
    flex-wrap: wrap;
    margin: 0.8rem 0;
}
.beat-dot {
    width: 2.2rem;
    height: 2.2rem;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.7rem;
    font-weight: 700;
    font-family: var(--body);
    transition: all 0.2s;
    border: 2px solid transparent;
}
.beat-dot.done { background: var(--g); color: #fff; border-color: var(--g); }
.beat-dot.current { background: var(--y); color: var(--navy); border-color: var(--y); box-shadow: 0 0 0 3px rgba(255,203,5,0.2); }
.beat-dot.pending { background: #EDEDF0; color: var(--dim); border-color: #D8D8E0; }

/* ══ 프로그레스 바 ══ */
.progress-track {
    flex: 1;
    background: #E8E8F0;
    border-radius: 4px;
    height: 8px;
    margin: 0 0.5rem;
}
.progress-fill {
    height: 100%;
    background: var(--y);
    border-radius: 4px;
    transition: width 0.3s;
}
</style>
""", unsafe_allow_html=True)


# ──────────────────────────────────────────────
# 모델 & 토큰 설정
# ──────────────────────────────────────────────
MODEL_WRITE = "claude-opus-4-6"       # 집필 기본값 (비트 쓰기, 다시 쓰기)
# ★ v2.3.4 — 구조 작업 기본값을 opus-5-5로 올린다. sonnet-4-6은 씬 플랜에서 작가 스토리라인의
#   세부 제약(정보 소유, 공개 순서, 연표)을 두 번 연속 놓쳤다 (「왕게임」 r17 EP1 실측).
MODEL_PLAN  = "claude-opus-5-5"      # 구조 작업 기본값 (시즌 아크, 씬 플랜, 요소 추출)
# ★ v2.3.0 — 사이드바에서 선택 가능한 모델. 기본값은 기존 모델 그대로 둔다
#   (같은 비트를 두 모델로 써서 비교할 수 있도록). 4-6 계열은 2027-02 이후 종료 예정.
MODEL_WRITE_OPTIONS = ["claude-opus-4-6", "claude-opus-5-5"]
MODEL_PLAN_OPTIONS = ["claude-opus-5-5", "claude-sonnet-5-5", "claude-sonnet-4-6", "claude-opus-4-6"]
# 100만 토큰당 USD (입력, 출력) — platform.claude.com 모델 개요, 2026-12-02 확인
MODEL_PRICES = {
    "claude-opus-4-6": (5.0, 25.0),
    "claude-sonnet-4-6": (3.0, 15.0),
    "claude-opus-5-5": (4.0, 20.0),
    "claude-sonnet-5-5": (2.0, 10.0),
}
# ★ v2.3.0 — 출력 한도 상향. 6월 백업에서 아크·확장·씬 플랜이 전부 8,000에서 끊겼다.
MAX_TOKENS_ARC = 32000
MAX_TOKENS_EXPAND = 16000
MAX_TOKENS_PLAN = 16000
MAX_TOKENS_BEAT = 16000
MAX_TOKENS_REWRITE = 16000
# 이어쓰기·재시도 횟수는 jobs.py에서 관리한다 (MAX_CONTINUATIONS / MAX_RETRIES).


def _write_model() -> str:
    return st.session_state.get("model_write") or MODEL_WRITE


def _plan_model() -> str:
    return st.session_state.get("model_plan") or MODEL_PLAN


# ──────────────────────────────────────────────
# 브랜드 헤더 — Creator Engine과 동일 패턴
# ──────────────────────────────────────────────
render_header("SERIES ENGINE", tagline="STREAMING SERIES")
st.caption(f"집필: {_write_model()} · 구조: {_plan_model()}")


# ──────────────────────────────────────────────
# API 클라이언트
# ──────────────────────────────────────────────
@st.cache_resource
def get_client():
    api_key = st.secrets.get("ANTHROPIC_API_KEY", "")
    if not api_key:
        st.error("🔑 `ANTHROPIC_API_KEY`를 Streamlit Secrets에 설정하세요.")
        st.stop()
    return anthropic.Anthropic(api_key=api_key)


# ★ v2.3.2 — 백업·스냅샷 대상 키 (단일 소스. 파일 아래쪽 백업 기능도 이 목록을 쓴다)
_BACKUP_KEYS = [
    "inputs", "num_episodes", "duration", "genre",
    "season_arc", "story_elements",
    "expanded_characters", "expanded_events",
    "episode_plans", "episode_beats",
    "beat_structure_types", "episode_summaries",
    "ep_characters",
    "locked_items", "open_items",
    "producer_notes_write",
    "season_expression_db",  # v2.0
    "monitoring_feedback",   # v2.0.4
    "showrunner_notes",      # v2.0.4
    "expression_exemptions", # ★ v2.2.1 — 작품별 면제 문구
    "usage_log",             # ★ v2.3.0 — 호출별 토큰 사용량
    "gap_decisions",         # ★ v2.3.8 — 빈칸에 대한 작가 결정 {"회차": "텍스트"}
    "episode_reviews",       # ★ v2.3.8 — 통독 점검 결과 {"회차": "텍스트"}
]
_INT_KEYED = ("episode_plans", "ep_characters")


def _snapshot_session() -> dict:
    """현재 작업 상태를 통째로 복사한다 (생성 도중 세션이 사라져도 되찾기 위함)."""
    snap = {}
    for k in _BACKUP_KEYS:
        v = st.session_state.get(k)
        try:
            snap[k] = json.loads(json.dumps(v, ensure_ascii=False))
        except (TypeError, ValueError):
            snap[k] = v
    return snap


def _restore_snapshot(snap: dict):
    """스냅샷을 세션에 되돌린다. 위젯이 그려지기 전에만 호출한다
    (위젯 key를 직접 넣으므로)."""
    for k in _BACKUP_KEYS:
        if k not in snap or snap[k] is None:
            continue
        v = snap[k]
        if k in _INT_KEYED and isinstance(v, dict):
            v = {int(a): b for a, b in v.items()}
        st.session_state[k] = v
    for ik, iv in (st.session_state.get("inputs") or {}).items():
        st.session_state[f"input_{ik}"] = iv or ""
    st.session_state["locked_input"] = "\n".join(st.session_state.get("locked_items") or [])
    st.session_state["open_input"] = "\n".join(st.session_state.get("open_items") or [])
    st.session_state["expression_exemptions_input"] = "\n".join(
        st.session_state.get("expression_exemptions") or []
    )
    # ★ v2.3.8 — 빈칸 결정 칸 (위젯 key)
    for _gk, _gv in (st.session_state.get("gap_decisions") or {}).items():
        st.session_state[f"gap_dec_input_{_gk}"] = _gv or ""


def _gap_decision(ep) -> str:
    """★ v2.3.8 — 이 회의 빈칸에 대해 작가가 적은 결정."""
    d = st.session_state.get("gap_decisions") or {}
    return (d.get(str(ep)) or d.get(ep) or "").strip()


def _open_gaps(ep) -> list:
    """★ v2.3.8 — 씬 플랜이 올린 빈칸 목록."""
    plan = (st.session_state.get("episode_plans") or {}).get(ep, "")
    # ★ v2.3.9 — 결정을 일부만 적어도 나머지 빈칸은 계속 '채우지 않는다'로 전달한다
    return parse_plan_gaps(plan)


def _log_usage(label: str, model: str, in_tok: int, out_tok: int, continuations: int, stop_reason: str,
               cache_write: int = 0, cache_read: int = 0):
    """호출 사용량을 세션에 누적한다 (사이드바 표시 + 백업 저장)."""
    log = st.session_state.get("usage_log")
    if not isinstance(log, list):
        log = []
    log.append({
        "at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "label": label,
        "model": model,
        "in": int(in_tok),
        "cw": int(cache_write or 0),   # ★ v2.3.11 — 캐시에 쓴 입력 토큰 (1시간 보관: 단가의 2배)
        "cr": int(cache_read or 0),    # ★ v2.3.11 — 캐시에서 읽은 입력 토큰 (단가의 0.1배, 5.5 계열 0.05배)
        "out": int(out_tok),
        "cont": int(continuations),
        "stop": stop_reason,
    })
    st.session_state["usage_log"] = log[-600:]


def _store_generation(target, text: str):
    """생성 결과를 target이 가리키는 세션 자리에 넣는다.
    target 예: ["season_arc"], ["episode_plans", 3], ["episode_beats", "1_0"]."""
    if not target:
        return
    if len(target) == 1:
        st.session_state[target[0]] = text
        return
    slot = st.session_state.get(target[0])
    if not isinstance(slot, dict):
        slot = {}
    slot[target[1]] = text
    st.session_state[target[0]] = slot


def _set_job_param(job_id: str):
    """작업 ID를 주소에 남기거나 지운다. 새로 고침 후 다시 붙는 열쇠다."""
    try:
        if job_id:
            st.query_params["job"] = job_id
        elif "job" in st.query_params:
            del st.query_params["job"]
    except Exception:
        pass


def _clear_job(job: dict):
    _jobs.JOBS.pop(job.get("id"), None)
    st.session_state.pop("_job_id", None)
    _set_job_param("")


def _collect_job(job: dict) -> str:
    """끝난 작업의 결과를 세션에 넣고 작업을 정리한다."""
    full = job.get("text") or ""
    if job.get("error") and not full.strip():
        err = job.get("error")
        _clear_job(job)
        raise RuntimeError("생성에 실패했습니다 — " + str(err))
    _store_generation(job.get("target"), full)
    _log_usage(
        job.get("label", ""), job.get("model", ""),
        job.get("in", 0), job.get("out", 0), job.get("cont", 0), job.get("stop", ""),
        cache_write=job.get("cw", 0), cache_read=job.get("cr", 0),
    )
    st.session_state["_last_call"] = {
        "label": job.get("label", ""), "stop": job.get("stop", ""),
        "cont": job.get("cont", 0), "error": job.get("error", ""),
    }
    _clear_job(job)
    return full


def _await_job(job: dict) -> str:
    """작업이 끝날 때까지 진행 상황을 화면에 보여 준다.
    화면이 끊겨도 작업은 서버에서 계속된다."""
    placeholder = st.empty()
    while not job.get("done"):
        placeholder.markdown(job.get("text") or "")
        time.sleep(0.5)
    placeholder.markdown(job.get("text") or "")
    return _collect_job(job)


def stream_response(system: str, user_prompt: str, max_tokens: int, model: str = "", label: str = "",
                    target=None, resume_text: str = ""):
    """Claude API 스트리밍 호출. model 미지정 시 집필 모델 사용.

    ★ v2.3.2 — 호출은 jobs.py의 백그라운드 스레드에서 끝까지 진행된다.
      - 출력이 max_tokens에서 끊기면 자동으로 이어 쓴다 (jobs.MAX_CONTINUATIONS).
      - 연결 끊김·과부하는 받은 부분을 살려 다시 시도한다 (jobs.MAX_RETRIES).
      - 화면이 끊기거나 새로 고쳐져도 작업은 계속되고, 주소의 ?job=ID로
        다시 붙으면 결과와 작업 상태를 되찾는다.
      - 완성본은 target이 가리키는 자리에 저장하고, 토큰을 usage_log에 누적한다.
    """
    use_model = model or _write_model()
    client = get_client()
    _jobs.purge_old()
    job = _jobs.start_job(
        client, system, user_prompt, max_tokens, use_model,
        label=label, target=target, snapshot=_snapshot_session(), resume_text=resume_text,
    )
    st.session_state["_job_id"] = job["id"]
    _set_job_param(job["id"])
    return _await_job(job)



# ══════════════════════════════════════════════
# ★ v2.3.13 — 자동 연속 집필
#   버튼 한 번으로 여러 회의 씬 플랜과 비트를 차례로 쓴다. 생성은 jobs.py의 작업 실행기를 그대로 쓰고,
#   이 일꾼 스레드는 '다음에 무엇을 쓸지'만 정한다. 세션(st.session_state)은 건드리지 않는다.
#   화면은 실행할 때마다 일꾼의 상태를 세션으로 옮겨 온다.
# ══════════════════════════════════════════════
def missing_planning_data(state: dict) -> list:
    """★ v2.3.19 — 씬 플랜·비트 집필에 꼭 필요한 기획 자료가 비었는지 본다. 빈 항목 이름을 돌려준다.
    「왕게임」 사고: 자동 집필을 다시 붙이는 과정에서 입력 칸·시즌 아크·LOCKED가 빈 채로 EP5~8을 썼고,
    엔진은 경고문만 적고 계속 진행해 기획안과 다른 네 회가 나왔다. 이제 비어 있으면 멈춘다."""
    miss = []
    inp = (state or {}).get("inputs") or {}
    if not ((state or {}).get("season_arc") or "").strip():
        miss.append("시즌 아크")
    for key, name in (("logline", "로그라인"), ("characters", "캐릭터"), ("structure", "스토리라인")):
        if not (inp.get(key) or "").strip():
            miss.append(name)
    # ★ v2.3.20 — LOCKED도 비면 멈춘다 (「왕게임」 17:10 백업은 LOCKED·OPEN이 빈 채로 EP5~8을 썼다)
    if not [x for x in ((state or {}).get("locked_items") or []) if str(x).strip()]:
        miss.append("LOCKED")
    return miss


AUTORUN_KEYS = ("episode_plans", "episode_beats", "beat_structure_types",
                "season_expression_db", "episode_summaries", "usage_log", "episode_reviews")


def _usage_cost(u: dict) -> float:
    price = MODEL_PRICES.get(u.get("model", ""))
    if not price:
        return 0.0
    rd = 0.05 if "-5-5" in (u.get("model") or "") else 0.1
    return (int(u.get("in", 0)) * price[0] + int(u.get("cw", 0)) * price[0] * 2
            + int(u.get("cr", 0)) * price[0] * rd + int(u.get("out", 0)) * price[1]) / 1_000_000


def _char_context(state: dict, ep: int):
    """비트 집필 버튼과 같은 방식으로 캐릭터 바이블과 부가 정보를 만든다 (세션 대신 state)."""
    inputs = state.get("inputs") or {}
    char_bible = inputs.get("characters", "")
    extras = ""
    ep_extra = (state.get("ep_characters") or {}).get(ep, "") or (state.get("ep_characters") or {}).get(str(ep), "")
    if ep_extra:
        extras += f"\n\n[EP{ep} 추가 인물 — 게스트/카메오/기능적 조연]\n{ep_extra}"
    expanded = state.get("expanded_characters", "")
    if expanded:
        extras += f"\n\n[시리즈 확장 캐릭터]\n{expanded[:6000]}"
    try:
        if char_bible:
            pb = build_multi_profession_block([{"name": "", "occupation": char_bible}])
            if pb:
                extras += f"\n\n{pb[:3000]}"
    except Exception:
        pass
    try:
        combined = "\n".join(state.get("locked_items") or []) + "\n" + inputs.get("world", "")
        if combined.strip():
            pd = build_period_block_auto(combined)
            if pd:
                extras += f"\n\n{pd[:2000]}"
    except Exception:
        pass
    return char_bible, extras


def _state_locked_block(state: dict) -> str:
    locked = state.get("locked_items") or []
    open_items = state.get("open_items") or []
    if not locked and not open_items:
        return ""
    return build_locked_block(locked, open_items)


def _state_gap_decision(state: dict, ep: int) -> str:
    d = state.get("gap_decisions") or {}
    return (d.get(str(ep)) or d.get(ep) or "").strip()


def _state_snapshot_json(state: dict) -> dict:
    snap = {}
    for k in _BACKUP_KEYS:
        try:
            snap[k] = json.loads(json.dumps(state.get(k), ensure_ascii=False))
        except (TypeError, ValueError):
            snap[k] = state.get(k)
    return snap


def _autorun_call(run: dict, client, system: str, prompt: str, max_tokens: int, model: str, label: str) -> str:
    run["now"] = label
    job = _jobs.start_job(client, system, prompt, max_tokens, model, label=label)
    run["job_id"] = job["id"]
    while not job.get("done"):
        time.sleep(1.0)
    _jobs.JOBS.pop(job["id"], None)
    text = job.get("text") or ""
    entry = {
        "at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"), "label": label, "model": model,
        "in": int(job.get("in", 0)), "cw": int(job.get("cw", 0)), "cr": int(job.get("cr", 0)),
        "out": int(job.get("out", 0)), "cont": int(job.get("cont", 0)), "stop": job.get("stop", ""),
    }
    cost = _usage_cost(entry)
    with run["lock"]:
        log = run["state"].get("usage_log")
        if not isinstance(log, list):
            log = []
        log.append(entry)
        run["state"]["usage_log"] = log[-600:]
        run["cost"] += cost
        run["log"].append(f"{label} — ${cost:.2f}" + (" ⚠️ 끝까지 완성되지 않음" if entry["stop"] in ("max_tokens", "connection_error") else ""))
    if job.get("error") and not text.strip():
        raise RuntimeError(f"{label} 실패 — {job.get('error')}")
    return text


def _autorun_worker(run: dict, client, ne: int, dur: int, genre: str, write_model: str, plan_model: str):
    state = run["state"]
    def _save():
        with run["lock"]:
            run["ver"] += 1
            snap = _state_snapshot_json(state)
        if run.get("sid"):
            _jobs.save_session(run["sid"], snap)

    def _halt():
        if run.get("stop_req"):
            run["end_reason"] = "중지 요청으로 멈췄습니다."
            return True
        if run["cost"] >= run["cap"]:
            run["end_reason"] = f"비용 상한 ${run['cap']:.0f}에 닿아 멈췄습니다."
            return True
        return False

    try:
        _miss = missing_planning_data(state)
        if _miss:
            run["end_reason"] = "기획 자료가 비어 있어 시작하지 않았습니다 — " + ", ".join(_miss) + ". 백업을 다시 불러오세요."
            return
        for ep in range(run["from"], run["to"] + 1):
            plans = state["episode_plans"]
            if ep not in plans:
                if _halt():
                    return
                prev_plan = plans.get(ep - 1, "")
                last = state["episode_beats"].get(bk(ep - 1, 7), "") if ep > 1 else ""
                prompt = build_episode_plan_prompt(
                    state["inputs"], state["season_arc"], ep, ne, dur, genre,
                    prev_episode_plan=prev_plan,
                    prev_episode_last_scene=last[-1500:],
                    locked_block=_state_locked_block(state),
                    author_decisions=_state_gap_decision(state, ep),
                )
                text = _autorun_call(run, client, PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_PLAN, plan_model, f"EP{ep} 씬 플랜")
                with run["lock"]:
                    state["episode_plans"][ep] = text
                _save()
            plan = state["episode_plans"][ep]
            for b in range(8):
                key = bk(ep, b)
                if key in state["episode_beats"]:
                    continue
                if _halt():
                    return
                if not extract_beat_plan_section(plan, b):
                    run["end_reason"] = f"EP{ep} 씬 플랜에 Beat {b} 구간이 없어 멈췄습니다. 씬 플랜을 다시 생성한 뒤 이어 가세요."
                    return
                prev_text = state["episode_beats"].get(bk(ep, b - 1), "") if b > 0 else (
                    state["episode_beats"].get(bk(ep - 1, 7), "") if ep > 1 else "")
                ep_summary = ""
                if ep > 1:
                    sums = {}
                    for pe in range(1, ep):
                        s = summarize_episode_context(state["episode_beats"], pe)
                        if s:
                            sums[pe] = s
                    with run["lock"]:
                        state["episode_summaries"] = sums
                    ep_summary = build_adaptive_context(state["episode_beats"], ep, sums)
                prev_struct = (state.get("beat_structure_types") or {}).get(bk(ep, b - 1), "") if b > 0 else ""
                inputs_with_beats = dict(state["inputs"])
                inputs_with_beats["_episode_beats"] = state["episode_beats"]
                with run["lock"]:
                    state["season_expression_db"] = migrate_expression_db(state.get("season_expression_db"))
                char_bible, char_extras = _char_context(state, ep)
                prompt = build_write_episode_beat_prompt(
                    inputs_with_beats, state["season_arc"], plan, ep, b, ne, dur, genre,
                    prev_beat_text=prev_text, character_bible=char_bible,
                    story_elements=state.get("story_elements", ""),
                    locked_block=_state_locked_block(state),
                    producer_notes=state.get("producer_notes_write", ""),
                    prev_beat_structure_type=prev_struct,
                    episode_context_summary=ep_summary,
                    season_expression_db=state["season_expression_db"],
                    is_first_beat_of_episode=(b == 0),
                    world_setting=(state.get("inputs") or {}).get("world", ""),
                    character_extras=char_extras,
                    author_decisions=_state_gap_decision(state, ep),
                    open_gaps=parse_plan_gaps(plan),
                )
                text = _autorun_call(run, client, SYSTEM_PROMPT, prompt, MAX_TOKENS_BEAT, write_model, f"EP{ep} Beat {b} 집필")
                # ★ v2.3.17 — 찍을 수 없는 지문은 그 문장만 바로 고친다 (비트 전체를 다시 쓰지 않는다)
                _neg = find_negative_action_lines(text)
                if _neg and not _halt():
                    _rep = _autorun_call(run, client, SYSTEM_PROMPT, build_negative_fix_prompt(_neg), 4000,
                                         write_model, f"EP{ep} Beat {b} 지문 손질 ({len(_neg)}건)")
                    text, _ = apply_negative_fixes(text, _neg, _rep)
                text = strip_leading_dialogue_ellipsis(text)
                with run["lock"]:
                    state["episode_beats"][key] = text
                    update_season_expression_db(state["season_expression_db"], text, ep, b,
                                                exemptions=state.get("expression_exemptions") or [])
                    bst = state.get("beat_structure_types")
                    if not isinstance(bst, dict):
                        bst = {}
                    for code in ["INV", "CON", "REV", "EMO", "ACT", "SIL"]:
                        if f"[{code}]" in text:
                            bst[key] = code
                            break
                    state["beat_structure_types"] = bst
                _save()
            # ★ v2.3.15 — 회가 끝나면 통독 점검 → 걸린 비트만 한 번 고쳐 쓰기
            if run.get("review"):
                _autorun_review_episode(run, client, state, ep, plan, plan_model, write_model, _save, _halt)
                if run.get("end_reason"):
                    return
        run["end_reason"] = f"EP{run['from']}~EP{run['to']} 집필을 마쳤습니다."
    except BaseException as exc:
        run["error"] = "%s: %s" % (type(exc).__name__, exc)
    finally:
        run["now"] = ""
        run["done"] = True
        run["finished"] = time.time()
        try:
            _save()
        except Exception:
            pass


def _autorun_review_episode(run, client, state, ep, plan, plan_model, write_model, _save, _halt):
    """★ v2.3.15 — 통독 점검 버튼과 고쳐 쓰기 버튼을 화면 없이 차례로 실행한다."""
    beats = state["episode_beats"]
    written = [b for b in range(8) if bk(ep, b) in beats]
    if not written:
        return
    reviews = state.get("episode_reviews")
    if not isinstance(reviews, dict):
        reviews = {}
        state["episode_reviews"] = reviews
    if not reviews.get(str(ep)):
        if _halt():
            return
        script = assemble_episode_script(beats, ep)
        bible = (state.get("inputs") or {}).get("characters", "")
        speech = select_character_blocks(bible, focus_text=script) if bible else ""
        gap_txt = "\n".join(f"- {g}" for g in parse_plan_gaps(plan))
        dec = _state_gap_decision(state, ep)
        if dec:
            gap_txt = (gap_txt + "\n" if gap_txt else "") + "[작가가 정한 사실]\n" + dec
        rv_prompt = build_episode_review_prompt(
            script, ep, plan_head=extract_plan_head(plan),
            fact_ledger=latest_fact_ledger(beats, ep, max(written) + 1),
            locked_block=_state_locked_block(state), gap_block=gap_txt, speech_rules=speech,
            author_storyline=extract_episode_storyline((state.get("inputs") or {}).get("structure", ""), ep),
        )
        rv = _autorun_call(run, client, PLAN_SYSTEM_PROMPT, rv_prompt, MAX_TOKENS_PLAN, plan_model, f"EP{ep} 통독 점검")
        with run["lock"]:
            reviews[str(ep)] = rv
        _save()
    if run.get("review") != "fix":
        return  # ★ v2.3.16 — '점검만': 걸린 문장 목록만 남기고 원고는 작가가 고친다
    review = reviews.get(str(ep), "")
    types_now = plan_scene_types(plan)
    done_fix = run.setdefault("fixed", set())
    for b in written:
        key = bk(ep, b)
        if key in done_fix:
            continue
        scene_nums = [x["num"] for x in measure_scenes(beats[key])]
        found = review_findings_for_beat(review, scene_nums) + length_findings(beats[key], types_now)
        if not found:
            continue
        if _halt():
            return
        orig = beats[key]
        bible = (state.get("inputs") or {}).get("characters", "")
        fx_prompt = build_fix_beat_prompt(
            orig, found, ep, b,
            fact_ledger=latest_fact_ledger(beats, ep, max(written) + 1),
            locked_block=_state_locked_block(state),
            character_block=select_character_blocks(bible, focus_text=orig) if bible else "",
            plan_section=extract_beat_plan_section(plan, b), plan_head=extract_plan_head(plan),
        )
        fixed = _autorun_call(run, client, SYSTEM_PROMPT, fx_prompt, MAX_TOKENS_REWRITE, write_model, f"EP{ep} Beat {b} 고쳐 쓰기 ({len(found)}건)")
        done_fix.add(key)
        if fixed.strip():
            fixed = strip_leading_dialogue_ellipsis(fixed)
            with run["lock"]:
                beats[key] = fixed
                state["season_expression_db"] = rebuild_expression_db(
                    beats, exemptions=state.get("expression_exemptions") or [],
                    seed_names=(state.get("season_expression_db") or {}).get("_names") or [],
                )
            _save()


def start_autorun(ep_from: int, ep_to: int, cap: float, review: str = "") -> dict:
    """세션의 현재 상태를 복사해 일꾼을 띄운다. 이 호출은 화면(메인 스레드)에서만 한다."""
    state = {k: copy.deepcopy(st.session_state.get(k)) for k in _BACKUP_KEYS}
    for k in ("episode_plans", "episode_beats", "beat_structure_types", "season_expression_db", "episode_summaries", "episode_reviews"):
        if not isinstance(state.get(k), dict):
            state[k] = {}
    state["episode_plans"] = {int(a): v for a, v in state["episode_plans"].items()}
    _miss = missing_planning_data(state)
    if _miss:
        raise ValueError("기획 자료가 비어 있습니다 — " + ", ".join(_miss))
    run = {
        "id": uuid.uuid4().hex[:12], "from": int(ep_from), "to": int(ep_to), "cap": float(cap),
        "cost": 0.0, "state": state, "lock": threading.Lock(), "ver": 0,
        "log": [], "now": "", "done": False, "error": "", "end_reason": "",
        "stop_req": False, "sid": st.session_state.get("_sid", ""), "review": review or "",
        "started": time.time(), "at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    _jobs.AUTORUNS[run["id"]] = run
    threading.Thread(
        target=_autorun_worker,
        args=(run, get_client(), st.session_state.get("num_episodes", 8), st.session_state.get("duration", 50),
              st.session_state.get("genre", ""), _write_model(), _plan_model()),
        daemon=True,
    ).start()
    return run


# ──────────────────────────────────────────────
# 세션 스테이트
# ──────────────────────────────────────────────
DEFAULTS = {
    "inputs": {
        "title": "",  # ★ v2.0.5 — 작품 제목 (백업 파일명·사이드바·PDF 푸터)
        "logline": "", "intention": "", "gns": "",
        "characters": "", "world": "", "structure": "",
        "scenes": "", "treatment": "", "tone": "",
        "style_reference": "",  # ★ v2.3.0 — 기준 원고 (작가가 직접 쓴 문장)
    },
    "num_episodes": 8,
    "duration": 50,
    "genre": "범죄/스릴러",
    "season_arc": "",
    "story_elements": "",
    "expanded_characters": "",
    "expanded_events": "",
    "episode_plans": {},
    "episode_beats": {},
    "beat_structure_types": {},
    "episode_summaries": {},
    "ep_characters": {},
    "locked_items": [],
    "open_items": [],
    "gap_decisions": {},        # ★ v2.3.8
    "episode_reviews": {},      # ★ v2.3.8
    "producer_notes_write": "",
    "season_expression_db": {},  # v2.0
    "monitoring_feedback": "",  # v2.0.4 — 외부 모니터링 의견
    "showrunner_notes": "",     # v2.0.4 — 쇼러너 / 작가 노트
    "_beat_validation": {},     # ★ v2.2.0 — 마지막 비트 자동 검증 결과 (표시용)
    "expression_exemptions": [],  # ★ v2.2.1 — 작품별 면제 문구 (플롯 필수 계량)
    "docx_auto_scene_number": True,  # ★ v2.2.1 — DOCX 씬 번호 자동 재채번
    "usage_log": [],  # ★ v2.3.0 — 호출별 토큰 사용량 (백업에 저장)
}

for k, v in DEFAULTS.items():
    if k not in st.session_state:
        if isinstance(v, dict):
            st.session_state[k] = dict(v)
        else:
            st.session_state[k] = v


# ★ v1.8 패치: pending 위젯 동기화 처리
# 백업 복원이나 Creator JSON 로드 후 rerun된 시점에 위젯 key를 안전하게 갱신.
# 위젯이 그려지기 전(이 시점)이라 직접 수정 가능.
_pending_sync = st.session_state.pop("_pending_widget_sync", None)
if _pending_sync:
    for _wk, _wv in _pending_sync.items():
        st.session_state[_wk] = _wv


# ★ v2.3.9 — 세션 보관: 새로 고침으로 세션이 새로 생겼으면 주소의 ?sid=ID로 작업을 되찾는다.
#   (v2.3.2의 작업 복구는 생성이 '진행 중'일 때만 통했다. 생성이 끝난 뒤 새로 고치면
#    세션이 통째로 비워졌다 — 「왕게임」 EP1 재집필 중 실제로 일어난 사고.)
def _session_has_work() -> bool:
    if st.session_state.get("season_arc") or st.session_state.get("episode_plans") or st.session_state.get("episode_beats"):
        return True
    return any((v or "").strip() for v in (st.session_state.get("inputs") or {}).values() if isinstance(v, str))


_sid_param = st.query_params.get("sid")
if _sid_param and not st.session_state.get("_sid"):
    _kept = _jobs.load_session(_sid_param)
    if _kept and not _session_has_work():
        _restore_snapshot(_kept)
        st.session_state["_sid_restored"] = True
    if _kept:
        st.session_state["_sid"] = _sid_param
_AR_BUSY = False
# ★ v2.3.13 — 자동 연속 집필이 돌고 있으면 그 결과를 세션으로 옮겨 온다 (보관 저장보다 먼저)
_ar_id = st.session_state.get("_autorun_id") or st.query_params.get("run")
_ar = _jobs.AUTORUNS.get(_ar_id) if _ar_id else None
if _ar:
    st.session_state["_autorun_id"] = _ar_id
    if _ar.get("sid") and not st.session_state.get("_sid"):
        st.session_state["_sid"] = _ar["sid"]
    # ★ v2.3.19 — 새 브라우저 세션에서 ?run=만으로 다시 붙으면 입력 칸·시즌 아크·LOCKED가 비어 있었다.
    #   (이전에는 비트·플랜만 옮겨 와서, 그 상태로 백업을 받으면 기획 자료가 빠진 백업이 됐다)
    #   세션에 기획 자료가 없으면 자동 집필이 가진 전체 상태를 먼저 되돌린다.
    if missing_planning_data(st.session_state) and not missing_planning_data(_ar["state"]):
        with _ar["lock"]:
            _full = _state_snapshot_json(_ar["state"])
        _restore_snapshot(_full)
    if _ar.get("ver", 0) != st.session_state.get("_autorun_ver"):
        with _ar["lock"]:
            for _k in AUTORUN_KEYS:
                st.session_state[_k] = copy.deepcopy(_ar["state"].get(_k))
            _ar_ver = _ar.get("ver", 0)
        st.session_state["_autorun_ver"] = _ar_ver
_AR_BUSY = bool(_ar) and not _ar.get("done")  # ★ v2.3.14 — 자동 집필 중에는 수동 생성 버튼을 막는다
if _session_has_work():
    if not st.session_state.get("_sid"):
        st.session_state["_sid"] = uuid.uuid4().hex[:16]
    # 매 실행의 첫머리에서 직전 실행까지의 상태를 서버에 보관한다 (모든 생성은 st.rerun으로 끝난다)
    _jobs.save_session(st.session_state["_sid"], _snapshot_session())
    try:
        if st.query_params.get("sid") != st.session_state["_sid"]:
            st.query_params["sid"] = st.session_state["_sid"]
    except Exception:
        pass
if st.session_state.pop("_sid_restored", False):
    st.toast("새로 고침 전의 작업을 되찾았습니다.")


# ★ v2.3.2 — 진행 중이거나 끝난 생성 작업에 다시 붙는다.
# 같은 세션에서 화면만 재실행된 경우(_job_id)와, 새로 고침으로 세션이
# 새로 생긴 경우(주소의 ?job=ID) 모두 여기서 받는다.
_rec_id = st.session_state.get("_job_id") or st.query_params.get("job")
if _rec_id:
    _rec_job = _jobs.JOBS.get(_rec_id)
    if _rec_job is None:
        # 서버가 재시작되어 작업이 사라졌다
        st.session_state.pop("_job_id", None)
        _set_job_param("")
    else:
        if st.session_state.get("_job_id") != _rec_id:
            # 새 세션 — 생성 시작 시점의 작업 상태를 먼저 되돌린다
            _restore_snapshot(_rec_job.get("snapshot") or {})
            st.session_state["_job_id"] = _rec_id
        _rec_label = _rec_job.get("label") or "생성"
        st.info(
            f"{_rec_label} — 서버에서 생성이 계속 진행되고 있습니다. "
            "이 화면이 끊기거나 새로 고쳐져도 결과는 사라지지 않습니다."
        )
        try:
            with st.spinner(f"{_rec_label} 결과를 받고 있습니다..."):
                _await_job(_rec_job)
        except RuntimeError as _rec_err:
            st.error(str(_rec_err))
        else:
            st.rerun()


# ★ v2.3.0 — 사이드바: 모델 선택 + 사용량
# 위젯이 그려지기 전이므로 key 초기값을 직접 넣을 수 있다 (value=/index= 미사용).
if st.session_state.get("model_write") not in MODEL_WRITE_OPTIONS:
    st.session_state["model_write"] = MODEL_WRITE
if st.session_state.get("model_plan") not in MODEL_PLAN_OPTIONS:
    st.session_state["model_plan"] = MODEL_PLAN

with st.sidebar:
    st.markdown("**모델**")
    st.selectbox(
        "집필 모델", MODEL_WRITE_OPTIONS, key="model_write",
        help="비트 집필·다시 쓰기에 쓰는 모델입니다. 같은 비트를 두 모델로 써서 비교할 수 있습니다.",
    )
    st.selectbox(
        "구조 모델", MODEL_PLAN_OPTIONS, key="model_plan",
        help="시즌 아크·시리즈 확장·씬 플랜에 쓰는 모델입니다.",
    )
    st.caption("4-6 계열은 2027년 2월 이후 종료 예정입니다.")

    _ulog = st.session_state.get("usage_log") or []
    if _ulog:
        _tot_in = sum(int(u.get("in", 0)) + int(u.get("cw", 0)) + int(u.get("cr", 0)) for u in _ulog)
        _tot_out = sum(int(u.get("out", 0)) for u in _ulog)
        _cost = 0.0
        _unpriced = False
        for u in _ulog:
            _price = MODEL_PRICES.get(u.get("model", ""))
            if _price:
                _rd = 0.05 if "-5-5" in (u.get("model") or "") else 0.1
                _cost += (
                    int(u.get("in", 0)) * _price[0]
                    + int(u.get("cw", 0)) * _price[0] * 2
                    + int(u.get("cr", 0)) * _price[0] * _rd
                    + int(u.get("out", 0)) * _price[1]
                ) / 1_000_000
            else:
                _unpriced = True
        st.markdown("**사용량 (이 작품 누적)**")
        st.caption(
            f"호출 {len(_ulog)}회 · 입력 {_tot_in:,} · 출력 {_tot_out:,} 토큰\n\n"
            f"추정 비용 ${_cost:,.2f}" + (" (일부 모델 단가 미등록)" if _unpriced else "")
        )
        _last = _ulog[-1]
        _last_note = f"직전 호출: 입력 {int(_last.get('in', 0)):,} · 출력 {int(_last.get('out', 0)):,}"
        if int(_last.get("cont", 0)):
            _last_note += f" · 이어쓰기 {int(_last.get('cont', 0))}회"
        if _last.get("stop") in ("max_tokens", "connection_error"):
            _last_note += " · ⚠️ 끝까지 완성되지 않음"
        st.caption(_last_note)


# ──────────────────────────────────────────────
# Stepper (5단계)
# ──────────────────────────────────────────────
STEPS = [
    ("input",   "자료입력"),
    ("arc",     "시즌아크"),
    ("plan",    "씬플랜"),
    ("write",   "집필"),
    ("export",  "다운로드"),
]


def get_current_step() -> int:
    if len(st.session_state["episode_beats"]) > 0:
        return 3
    if len(st.session_state["episode_plans"]) > 0:
        return 2
    if st.session_state["season_arc"]:
        return 1
    return 0


def get_done_step() -> int:
    ne = st.session_state["num_episodes"]
    total_beats = ne * 8
    done_beats = len(st.session_state["episode_beats"])
    if done_beats >= total_beats:
        return 4
    if done_beats > 0:
        return 3
    if len(st.session_state["episode_plans"]) > 0:
        return 2
    if st.session_state["season_arc"]:
        return 1
    return -1


def render_stepper():
    current_idx = get_current_step()
    done_idx = get_done_step()
    html_parts = []
    for i, (key, label) in enumerate(STEPS):
        if i <= done_idx and i < current_idx:
            state = "done"
        elif i == current_idx:
            state = "active"
        else:
            state = "upcoming"
        circle = "✓" if state == "done" else str(i + 1)
        html_parts.append(
            f'<div class="step-wrap">'
            f'<div class="step-circle {state}">{circle}</div>'
            f'<div class="step-label {state}">{label}</div>'
            f'</div>'
        )
        if i < len(STEPS) - 1:
            line_state = "done" if i < current_idx and i <= done_idx else "upcoming"
            html_parts.append(f'<div class="step-line {line_state}"></div>')
    st.markdown('<div class="stepper">' + ''.join(html_parts) + '</div>', unsafe_allow_html=True)


render_stepper()


# ──────────────────────────────────────────────
# 유틸리티
# ──────────────────────────────────────────────

def bk(ep: int, beat: int) -> str:
    return f"{ep}_{beat}"


def _get_locked_block() -> str:
    """현재 세션의 LOCKED/OPEN 항목으로 프롬프트 주입 블록 생성."""
    locked = st.session_state.get("locked_items", [])
    open_items = st.session_state.get("open_items", [])
    if not locked and not open_items:
        return ""
    return build_locked_block(locked, open_items)


# ★ v2.1.1 — 비트 자가검증 메모 절단 (최종 산출물 메타 노출 방지)
def _strip_beat_meta_raw(beat_text: str) -> str:
    """비트 집필 결과에서 '---' 이후 자가검증 메모를 제거한다.

    배경: 비트 집필 프롬프트([OUTPUT] 사양)는 의도적으로 각 비트 본문
    종료 후 '\\n---\\n' 구분선에 이어 자가검증 메모(비트 요약 / SCOPE /
    장르 드라이브 5점 / 표현 변주 점검 / 소품 상태 / AI ESCAPE 등)를
    출력한다. 이 메모는 집필 품질 장치이므로 화면·백업(episode_beats)에는
    그대로 유지하되, DOCX·TXT 최종 산출물에서는 본문만 남겨야 한다.

    구분 마커는 '\\n---\\n' 단일 사용 — 프롬프트 사양과 정합하며,
    백업 JSON 전 비트 검증 결과 본문 종료 직후 한 번만 등장한다.
    본문 내 '--- TITLE ---'처럼 양끝에 텍스트가 붙은 구분선은
    '\\n---\\n' 패턴과 일치하지 않으므로 안전하게 보존된다.
    """
    if not beat_text:
        return beat_text
    idx = beat_text.find("\n---\n")
    if idx > 0:
        return beat_text[:idx].rstrip()
    # ★ v2.3.8 — 구분선 표기가 다르거나('--- ', '----') 구분선 없이 '내부 메모'로 시작해도 잘라 낸다
    if "내부 메모" in beat_text:
        from prompt import split_beat_text as _split_beat_text
        _body, _memo = _split_beat_text(beat_text)
        if _memo and _body.strip():
            return _re_prop.sub(r"\n-{3,}[ \t]*$", "", _body.rstrip()).rstrip()
    return beat_text.rstrip()



def strip_beat_meta(beat_text: str) -> str:
    """출력용 본문: 내부 메모를 떼고, 대사 첫머리 말줄임표를 지운다 (★ v2.3.18 — 예전 원고도 내보낼 때 정리)."""
    return strip_leading_dialogue_ellipsis(_strip_beat_meta_raw(beat_text))

def get_all_episode_text(ep: int) -> str:
    parts = []
    for b in range(8):
        key = bk(ep, b)
        if key in st.session_state["episode_beats"]:
            # ★ v2.1.1 — 출력용 텍스트는 자가검증 메모 제거 (원본 episode_beats는 보존)
            parts.append(strip_beat_meta(st.session_state["episode_beats"][key]))
    return "\n\n".join(parts)


def get_full_season_text() -> str:
    ne = st.session_state["num_episodes"]
    parts = []
    for ep in range(1, ne + 1):
        ep_text = get_all_episode_text(ep)
        if ep_text:
            parts.append(f"{'='*60}\nEPISODE {ep}\n{'='*60}\n\n{ep_text}")
    return "\n\n\n".join(parts)


def build_txt_download(text: str, filename: str):
    st.download_button(
        label=f"📄 {filename}",
        data=text.encode("utf-8"),
        file_name=filename,
        mime="text/plain",
    )


def build_docx_download(text: str, filename: str, title: str = "",
                        include_beat_headers: bool = False,
                        auto_scene_number: bool = None):
    """v1.9 — Writer Engine 양식 빌더 호출 래퍼.

    기존 평문 빌더 자리를 한국 시나리오 표준 양식 빌더로 교체.
    text가 시즌 전체(`============================================================
EPISODE N` 마커 포함)인지 단일 EP 텍스트인지 자동 판단해
    어댑터 함수로 위임. 메타데이터(장르/부수/비트 수)는 session_state에서 자동 추출.
    
    ★ v2.0.3 — include_beat_headers 기본 False (최종 모드).
    ★ v2.0.7 — 최종 모드(include_beat_headers=False)인 경우 표지 페이지
               자동 제거 (include_cover=False 전달). 집필 모드는 표지 유지.
    """
    try:
        # session_state에서 메타데이터 추출 (있으면)
        _genre = st.session_state.get("genre", "") or ""
        _num_eps = st.session_state.get("num_episodes", 0) or 0
        _beats_count = len(st.session_state.get("episode_beats", {}) or {})

        # ★ v2.1.2 — 표지 정책을 출력 단위 기준으로 분리.
        #   에피소드별·시즌 전체 모두 표지 1장 유지 (낱장 EP는 독립 문서이므로 표지 필수,
        #   시즌 전체는 맨 앞 시즌 표지 1장 + EP 사이는 분리 간지만 — 표지 중복 없음).
        #   비트 헤더는 종전대로 집필/최종 토글(include_beat_headers)이 별도 제어.
        #   엔진 메타 줄(Series Engine vX · N비트)은 최종 모드 표지에서 자동 제외(make_series_docx_bytes 내).
        _include_cover = True

        # ★ v2.2.1 — 씬 번호 자동 재채번 (미지정 시 세션 설정 사용)
        _auto_num = (
            st.session_state.get("docx_auto_scene_number", True)
            if auto_scene_number is None else auto_scene_number
        )

        # 시즌 전체 마커 감지
        if "\nEPISODE " in text and ("=" * 30) in text:
            data = make_series_docx_bytes(
                text, title=title, mode="season",
                genre=_genre, num_episodes=_num_eps,
                beats_done_count=_beats_count,
                include_beat_headers=include_beat_headers,
                include_cover=_include_cover,
                auto_scene_number=_auto_num,
            )
        else:
            data = make_series_docx_bytes(
                text, title=title, mode="episode",
                genre=_genre, num_episodes=_num_eps,
                beats_done_count=_beats_count,
                include_beat_headers=include_beat_headers,
                include_cover=_include_cover,
                auto_scene_number=_auto_num,
            )

        st.download_button(
            label=f"📘 {filename}",
            data=data,
            file_name=filename,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )
    except ImportError:
        st.warning("python-docx가 설치되지 않았습니다. TXT 다운로드를 이용하세요.")
    except Exception as e:
        st.error(f"DOCX 생성 중 오류가 발생했습니다: {e}")


# ═══════════════════════════════════════════════════════════
# ★ v1.9 패치 A — 한국 시나리오 표준 양식 DOCX 빌더
# Writer Engine v3.x의 make_docx_bytes 자산을 Series Engine
# 컨텍스트로 이식. 양식 스타일 7종 + 메타 차단 + INSERT 시스템.
# ═══════════════════════════════════════════════════════════

# Series Engine 전용 메타 차단 키워드 (Writer Engine 100+ 키워드에 추가)
# v1.8 「수비니어샵」 SEASON1_FULL 분석으로 식별된 본문 누출 패턴
_SERIES_META_PREFIX_PATTERNS = [
    # 비트 단위 메타 헤더
    "비트 요약", "비트요약",
    "SCOPE 검증", "SCOPE검증",
    "5단계 추적", "5단계추적",
    "작동한 장르 장치", "작동한 장르 장치 목록",
    "핵심 요소 추적", "핵심요소추적",
    "관객 심리", "관객심리",
    "비밀 경제", "비밀경제",
    "빌런 추적", "빌런추적", "Villain 4Q", "Villain 추적",
    "LOCKED 검증", "LOCKED검증",
    "서사동력 추적", "서사동력추적", "서사동력",
    "보이스 점검", "보이스점검",
    "장르 드라이브 5점", "장르드라이브 5점",
    "액션 아이디어 전진", "액션 아이디어",
    "AI ESCAPE 점검", "AI ESCAPE", "AI Escape", "AI 탈출",
    "장르 강제 체크", "장르강제 체크", "Genre Enforcement",
    "본질 검증", "본질검증",
    "장르 드리프트 체크", "장르 드리프트",
    "fun_engine 작동", "fun_engine",
    "B-Story 진행", "B-Story",
    "BJND 4축", "BJND",
    # 본질 3중 선언 (Creator Engine v2.5.5+ 호환)
    "absolute_goal", "emotion_triggers", "fun_engine",
    # 장르 강제 체크 4축 (Series Engine 「수비니어샵」 64회 등장 — 매 비트마다)
    "정보 비대칭", "정보비대칭",
    "시계 장치", "시계장치",
    "도덕선 이동", "도덕선이동",
    "물리적 위협", "물리적위협",
    # 씬 플랜 단위 메타
    "맥거핀 1", "맥거핀 2", "맥거핀 3", "맥거핀 4",
    "맥거핀1", "맥거핀2", "맥거핀3", "맥거핀4",
    "맥거핀",
    "캐릭터 비밀", "캐릭터비밀",
    "핵심 장소", "핵심장소",
    "모티프",
    "열린 질문", "열린질문",
    "Dramatic Irony",
    "Zeigarnik",
    # 시리즈 단위 비밀
    "시즌 비밀", "중간 비밀", "에피소드 비밀",
    # Writer Engine 공통 메타 (중복이지만 안전망)
    "writer_notes", "plant_payoff_tag", "plant_payoff",
    "scene_meta", "quality_check",
    "Plant:", "Plant/Payoff", "Payoff:", "Payoff :",
    "Plant 유지", "Plant유지", "Payoff 회수", "Payoff회수",
    "서브플롯", "서브플롯 진행",
    "캐릭터 전술", "캐릭터전술", "캐릭터 아크",
    "비밀",
    "장르 드라이브", "장르드라이브",
    # 장르 장치 snake_case (Writer Engine 90개 — Series에서도 누출)
    "premise_engine", "comic_contradiction", "character_comic_flaw",
    "comic_escalation", "line_surprise", "status_comedy",
    "timing_precision", "callback_payoff", "scene_comic_engine",
    "joke_density",
    "fear_anticipation", "uncertainty", "sensory_unease",
    "threat_design", "dread_pacing", "violation_of_safety",
    "image_residue", "vulnerability", "false_relief",
    "terror_escalation",
    "information_asymmetry", "escalation", "clock_device",
    "suspense_peak", "plot_twist", "investigator_obstacle",
    "villain_intelligence", "moral_ambiguity", "red_herring",
    "irreversible_stakes",
    "action_spark", "physical_choreography", "setpiece_scale",
    "hero_signature", "obstacle_escalation", "stakes_personal",
    "counter_attack", "low_point", "final_confrontation",
    "kinetic_rhythm",
    "longing_distance", "touch_hesitation", "romantic_specificity",
    "emotional_subtext", "miscommunication", "emotional_reversal",
    "vulnerability_moment", "physical_chemistry", "obstacle_internal",
    "payoff_emotional",
    "world_rule", "tech_showcase", "awe_moment", "info_drip",
    "human_anchor", "rule_consequence", "visual_wonder",
    "scale_shift", "philosophical_stakes", "discovery_rhythm",
    "magic_rule", "mythic_echo", "threshold_crossing",
    "wonder_image", "sacrifice_price", "prophecy_twist",
    # 추가 본문 누출 후보 (Series Engine 진단으로 식별)
    "pressure_escalation", "threat_visibility_control",
    "desire_origin",
    # 한자 / 특수 메타
    "수미상관", "수미 상관",
    "Cold Opening", "콜드 오프닝",
]


def make_series_docx_bytes(
    text: str,
    title: str = "",
    mode: str = "season",
    genre: str = "",
    num_episodes: int = 0,
    beats_done_count: int = 0,
    fact_based: bool = False,
    historical: bool = False,
    historical_type: str = "",
    include_beat_headers: bool = False,
    include_cover: bool = True,
    auto_scene_number: bool = True,   # ★ v2.2.1
) -> bytes:
    """시리즈 시나리오 DOCX — 한국 표준 시나리오 서식.

    Series Engine episode_beats 텍스트를 받아 Writer Engine 양식으로 렌더링.

    Parameters
    ----------
    text : str
        Series Engine 본문 텍스트 (시즌 전체 또는 단일 EP).
    title : str
        커버 페이지에 표시할 제목 (작품명 또는 EP명).
    mode : "season" | "episode"
        season: 시즌 표지 + EP 분리 페이지 + 비트 헤더 처리.
        episode: 단일 EP 표지 + 비트 헤더 처리.
    genre : str
        장르 표시 (커버 페이지 부제).
    num_episodes : int
        시즌 총 EP 수 (커버 페이지 부제).
    beats_done_count : int
        완성 비트 수 (커버 페이지 진행도).
    fact_based / historical / historical_type :
        면책 자막 페이지 자동 삽입 조건.
    include_beat_headers : bool, default False
        ★ v2.0.3 — 비트헤더 출력 여부.
        True  → 집필 모드 (Beat 0~7 헤더 표시, 작가 검토용)
        False → 최종 모드 (비트 헤더 제거, 제작·연출 전달용) — 기본값
    include_cover : bool, default True
        ★ v2.0.7 — 표지 페이지 출력 여부.
        True  → 표지 페이지 출력 (시나리오 / 제목 / 부제 / 기획·제작 / 엔진버전)
        False → 표지 페이지 생략 (S#1부터 바로 시작 — 최종 전달용)
    """
    import re
    from docx import Document as DocxDocument
    from docx.shared import Pt, RGBColor, Mm, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.style import WD_STYLE_TYPE
    from docx.oxml.ns import qn
    from io import BytesIO

    doc = DocxDocument()

    # ── 페이지 설정 (A4, 20mm 마진) ──
    section = doc.sections[0]
    section.page_width = Mm(210)
    section.page_height = Mm(297)
    section.top_margin = Mm(20)
    section.bottom_margin = Mm(20)
    section.left_margin = Mm(20)
    section.right_margin = Mm(20)

    # ── 기본 스타일: 함초롬바탕 10pt ──
    style_normal = doc.styles["Normal"]
    style_normal.font.name = "함초롬바탕"
    style_normal.font.size = Pt(10)
    style_normal.paragraph_format.space_after = Pt(2)
    style_normal.paragraph_format.space_before = Pt(0)
    rpr = style_normal.element.rPr
    if rpr is None:
        rpr = style_normal.element.makeelement(qn('w:rPr'), {})
        style_normal.element.append(rpr)
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = rpr.makeelement(qn('w:rFonts'), {})
        rpr.append(rfonts)
    rfonts.set(qn('w:eastAsia'), '함초롬바탕')

    def _set_eastasia_font(rpr_elem, font_name='함초롬바탕'):
        rf = rpr_elem.find(qn('w:rFonts'))
        if rf is None:
            rf = rpr_elem.makeelement(qn('w:rFonts'), {})
            rpr_elem.append(rf)
        rf.set(qn('w:eastAsia'), font_name)

    # ── 양식 스타일 7종 + Series 전용 2종 ──

    # [1] 씬번호
    style_scene = doc.styles.add_style('씬번호', WD_STYLE_TYPE.PARAGRAPH)
    style_scene.base_style = doc.styles['Normal']
    style_scene.font.name = '함초롬바탕'
    style_scene.font.size = Pt(11)
    style_scene.font.bold = True
    style_scene.paragraph_format.space_before = Pt(24)
    style_scene.paragraph_format.space_after = Pt(6)
    style_scene.paragraph_format.line_spacing = 1.5
    _set_eastasia_font(style_scene.element.get_or_add_rPr())

    # [2] 대사
    style_dialogue = doc.styles.add_style('대사', WD_STYLE_TYPE.PARAGRAPH)
    style_dialogue.base_style = doc.styles['Normal']
    style_dialogue.font.name = '함초롬바탕'
    style_dialogue.font.size = Pt(10)
    style_dialogue.font.bold = True
    style_dialogue.paragraph_format.left_indent = Cm(1.25)
    style_dialogue.paragraph_format.space_before = Pt(8)
    style_dialogue.paragraph_format.space_after = Pt(2)
    style_dialogue.paragraph_format.line_spacing = 1.5
    _set_eastasia_font(style_dialogue.element.get_or_add_rPr())

    # [3] 대사연속
    style_dialogue_cont = doc.styles.add_style('대사연속', WD_STYLE_TYPE.PARAGRAPH)
    style_dialogue_cont.base_style = style_dialogue
    style_dialogue_cont.paragraph_format.space_before = Pt(0)
    style_dialogue_cont.paragraph_format.space_after = Pt(0)

    # [4] 지문
    style_action = doc.styles.add_style('지문', WD_STYLE_TYPE.PARAGRAPH)
    style_action.base_style = doc.styles['Normal']
    style_action.font.name = '함초롬바탕'
    style_action.font.size = Pt(10)
    style_action.font.bold = False
    style_action.paragraph_format.space_before = Pt(2)
    style_action.paragraph_format.space_after = Pt(2)
    _set_eastasia_font(style_action.element.get_or_add_rPr())

    # [5] INSERT 헤더
    style_insert_header = doc.styles.add_style('인서트헤더', WD_STYLE_TYPE.PARAGRAPH)
    style_insert_header.base_style = doc.styles['Normal']
    style_insert_header.font.name = '함초롬바탕'
    style_insert_header.font.size = Pt(9)
    style_insert_header.font.bold = True
    style_insert_header.paragraph_format.left_indent = Cm(2.55)
    style_insert_header.paragraph_format.space_before = Pt(8)
    style_insert_header.paragraph_format.space_after = Pt(2)
    _set_eastasia_font(style_insert_header.element.get_or_add_rPr())

    # [6] INSERT 본문
    style_insert_body = doc.styles.add_style('인서트본문', WD_STYLE_TYPE.PARAGRAPH)
    style_insert_body.base_style = doc.styles['Normal']
    style_insert_body.font.name = '함초롬바탕'
    style_insert_body.font.size = Pt(10)
    style_insert_body.font.italic = True
    style_insert_body.paragraph_format.left_indent = Cm(2.55)
    style_insert_body.paragraph_format.space_before = Pt(2)
    style_insert_body.paragraph_format.space_after = Pt(2)
    style_insert_body.paragraph_format.line_spacing = 1.4
    _set_eastasia_font(style_insert_body.element.get_or_add_rPr())

    # [7] INSERT 라벨
    style_insert_label = doc.styles.add_style('인서트라벨', WD_STYLE_TYPE.PARAGRAPH)
    style_insert_label.base_style = doc.styles['Normal']
    style_insert_label.font.name = '함초롬바탕'
    style_insert_label.font.size = Pt(10)
    style_insert_label.paragraph_format.left_indent = Cm(1.42)
    style_insert_label.paragraph_format.space_before = Pt(4)
    style_insert_label.paragraph_format.space_after = Pt(4)
    _set_eastasia_font(style_insert_label.element.get_or_add_rPr())

    # [Series-1] EP 분리 헤더 (Series 전용)
    style_ep_heading = doc.styles.add_style('에피소드헤더', WD_STYLE_TYPE.PARAGRAPH)
    style_ep_heading.base_style = doc.styles['Normal']
    style_ep_heading.font.name = '함초롬바탕'
    style_ep_heading.font.size = Pt(20)
    style_ep_heading.font.bold = True
    style_ep_heading.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    style_ep_heading.paragraph_format.space_before = Pt(48)
    style_ep_heading.paragraph_format.space_after = Pt(24)
    _set_eastasia_font(style_ep_heading.element.get_or_add_rPr())

    # [Series-2] 비트 구분 헤더 (Series 전용)
    style_beat_heading = doc.styles.add_style('비트헤더', WD_STYLE_TYPE.PARAGRAPH)
    style_beat_heading.base_style = doc.styles['Normal']
    style_beat_heading.font.name = '함초롬바탕'
    style_beat_heading.font.size = Pt(10)
    style_beat_heading.font.bold = True
    style_beat_heading.font.italic = True
    style_beat_heading.paragraph_format.space_before = Pt(18)
    style_beat_heading.paragraph_format.space_after = Pt(8)
    _set_eastasia_font(style_beat_heading.element.get_or_add_rPr())

    # ── 헬퍼 함수 ──
    def add_text(s, bold=False, size=None, color=None, align=None):
        p = doc.add_paragraph()
        if align:
            p.alignment = align
        r = p.add_run(s)
        r.font.name = "함초롬바탕"
        _set_eastasia_font(r._element.get_or_add_rPr())
        if bold:
            r.bold = True
        if size:
            r.font.size = size
        if color:
            r.font.color.rgb = color
        return p

    def add_scene_heading(s):
        p = doc.add_paragraph(style='씬번호')
        r = p.add_run(s)
        r.font.name = "함초롬바탕"
        _set_eastasia_font(r._element.get_or_add_rPr())
        return p

    def add_dialogue(char_name, parenthetical, line, continuation=False):
        if continuation:
            p = doc.add_paragraph(style='대사연속')
            speaker_part = "\t\t"
        else:
            p = doc.add_paragraph(style='대사')
            speaker_part = f"{char_name}\t\t"

        body_parts = []
        if parenthetical:
            body_parts.append((f"({parenthetical}) ", True))
        if line:
            import re as _re
            chunks = _re.split(r'(\([^()]*\))', line)
            for chunk in chunks:
                if not chunk:
                    continue
                if chunk.startswith('(') and chunk.endswith(')'):
                    body_parts.append((chunk, True))
                else:
                    body_parts.append((chunk, False))

        r_speaker = p.add_run(speaker_part)
        r_speaker.font.name = "함초롬바탕"
        _set_eastasia_font(r_speaker._element.get_or_add_rPr())

        for txt, is_paren in body_parts:
            r = p.add_run(txt)
            r.font.name = "함초롬바탕"
            _set_eastasia_font(r._element.get_or_add_rPr())
            if is_paren:
                r.bold = False
        return p

    def add_blank_line():
        p = doc.add_paragraph(style='지문')
        r = p.add_run("")
        r.font.name = "함초롬바탕"
        r.font.size = Pt(10)
        _set_eastasia_font(r._element.get_or_add_rPr())
        return p

    def add_insert_block(header, body_lines):
        doc.add_paragraph("")
        first_p = doc.add_paragraph(style='인서트헤더')
        r = first_p.add_run(header.strip())
        r.font.name = "함초롬바탕"
        _set_eastasia_font(r._element.get_or_add_rPr())
        for line in body_lines:
            line = line.strip()
            if not line:
                continue
            p = doc.add_paragraph(style='인서트본문')
            r = p.add_run(line)
            r.font.name = "함초롬바탕"
            r.italic = True
            _set_eastasia_font(r._element.get_or_add_rPr())
        close_p = doc.add_paragraph(style='인서트헤더')
        cr = close_p.add_run('[/INSERT]')
        cr.font.name = "함초롬바탕"
        _set_eastasia_font(cr._element.get_or_add_rPr())
        doc.add_paragraph("")
        return first_p

    def add_insert_label(s):
        label, body = _parse_insert_label(s)
        p = doc.add_paragraph(style='인서트라벨')
        r_label = p.add_run(label + ' ')
        r_label.font.name = "함초롬바탕"
        r_label.font.size = Pt(9)
        r_label.bold = True
        _set_eastasia_font(r_label._element.get_or_add_rPr())
        if body:
            r_body = p.add_run(body)
            r_body.font.name = "함초롬바탕"
            r_body.italic = True
            _set_eastasia_font(r_body._element.get_or_add_rPr())
        return p

    def add_action(s):
        items = _parse_insert_blocks(s)
        first_p = None
        for item in items:
            if item['type'] == 'insert_block':
                p = add_insert_block(item['data']['header'], item['data']['body'])
            elif item['type'] == 'insert_label':
                p = add_insert_label(item['data'])
            else:
                sub_paragraphs = _split_action_paragraph(item['data'])
                p = None
                for sub in sub_paragraphs:
                    sp = doc.add_paragraph(style='지문')
                    r = sp.add_run(sub)
                    r.font.name = "함초롬바탕"
                    _set_eastasia_font(r._element.get_or_add_rPr())
                    if p is None:
                        p = sp
            if first_p is None:
                first_p = p
        return first_p

    def add_episode_heading(ep_num):
        """EP 분리 페이지 헤더."""
        doc.add_page_break()
        p = doc.add_paragraph(style='에피소드헤더')
        r = p.add_run(f"EPISODE {ep_num}")
        r.font.name = "함초롬바탕"
        _set_eastasia_font(r._element.get_or_add_rPr())
        return p

    def add_beat_heading(s):
        """비트 구분 헤더 (예: 'EP1 — Beat 0. Cold Opening').
        
        ★ v2.0.3 — include_beat_headers=False (기본)인 경우 출력 안 함.
        최종 시나리오에는 작업 메타정보가 들어가면 안 됨.
        """
        if not include_beat_headers:
            return None  # 최종 모드 — 비트헤더 출력 안 함
        p = doc.add_paragraph(style='비트헤더')
        r = p.add_run(s)
        r.font.name = "함초롬바탕"
        _set_eastasia_font(r._element.get_or_add_rPr())
        return p

    # ── 커버 페이지 ──
    # ★ v2.0.7 — include_cover=False 시 표지 전체 스킵 (제작·연출 전달용)
    if include_cover:
        for _ in range(6):
            doc.add_paragraph("")
        add_text("시나리오", size=Pt(11), align=WD_ALIGN_PARAGRAPH.CENTER)
        doc.add_paragraph("")
        add_text(title or "<무제>", bold=True, size=Pt(24), align=WD_ALIGN_PARAGRAPH.CENTER)
        doc.add_paragraph("")

        # 부제 (시즌 + 부수 + 장르)
        subtitle_parts = []
        if mode == "season" and num_episodes:
            subtitle_parts.append(f"시즌 1 — {num_episodes}부작")
        if genre:
            subtitle_parts.append(genre)
        if subtitle_parts:
            add_text(" · ".join(subtitle_parts), size=Pt(12),
                     align=WD_ALIGN_PARAGRAPH.CENTER,
                     color=RGBColor(0x66, 0x66, 0x66))
            doc.add_paragraph("")

        doc.add_paragraph("")
        add_text("기획/제작 | 블루진픽처스", size=Pt(10),
                 align=WD_ALIGN_PARAGRAPH.CENTER,
                 color=RGBColor(0x8E, 0x8E, 0x99))
        # ★ v2.1.2 — 엔진 메타 줄(Series Engine vX · N비트)은 집필 모드에서만 표시.
        #   최종 전달본 표지는 깔끔하게 — 기획·제작 표기까지만 남김.
        if include_beat_headers:
            progress = f"  ·  {beats_done_count}비트" if beats_done_count else ""
            add_text(f"Series Engine {ENGINE_VERSION}{progress}",
                     size=Pt(9), align=WD_ALIGN_PARAGRAPH.CENTER,
                     color=RGBColor(0x8E, 0x8E, 0x99))
        doc.add_page_break()

    # ── 면책 자막 페이지 ──
    _need_disclaimer = fact_based or (
        historical and (
            "팩션" in (historical_type or "") or "퓨전" in (historical_type or "")
            or "faction" in (historical_type or "").lower()
            or "fusion" in (historical_type or "").lower()
        )
    )
    if _need_disclaimer:
        for _ in range(10):
            doc.add_paragraph("")
        add_text("본 작품에 등장하는 인물, 단체, 지명, 상호, 사건은",
                 size=Pt(11), align=WD_ALIGN_PARAGRAPH.CENTER)
        add_text("모두 허구이며, 실존하는 것과 관련이 있더라도",
                 size=Pt(11), align=WD_ALIGN_PARAGRAPH.CENTER)
        add_text("극적 구성을 위해 각색되었습니다.",
                 size=Pt(11), align=WD_ALIGN_PARAGRAPH.CENTER)
        doc.add_paragraph("")
        add_text("All characters, organizations, places, and events in this work",
                 size=Pt(9), align=WD_ALIGN_PARAGRAPH.CENTER,
                 color=RGBColor(0x8E, 0x8E, 0x99))
        add_text("are fictional. Any resemblance to actual persons or events is",
                 size=Pt(9), align=WD_ALIGN_PARAGRAPH.CENTER,
                 color=RGBColor(0x8E, 0x8E, 0x99))
        add_text("dramatized for narrative purposes.",
                 size=Pt(9), align=WD_ALIGN_PARAGRAPH.CENTER,
                 color=RGBColor(0x8E, 0x8E, 0x99))
        doc.add_page_break()

    # ── 본문 파싱 ──
    # PROP 메모 / GENRE_*_CHECK 태그 strip
    text = _strip_prop_state_memos(text)

    # ★ v2.2.1 — 씬 번호 자동 재채번
    # 모델이 매긴 S# 번호는 비트가 독립 호출이라 종종 어긋난다.
    # 최종 문서에서는 엔진이 에피소드 단위로 다시 센다.
    # EPISODE N 마커를 만나면 1로 리셋된다.
    _scene_counter = [0]
    _scene_seen = {}      # ★ v2.3.10 — {원래 번호: 새 번호} (회가 바뀌면 비운다)
    _open_flash = [False]  # ★ v2.3.10 — 대사가 든 플래시 인서트가 열려 있는가

    def _renumber_heading(line: str) -> str:
        """헤딩에서 기존 S#번호를 떼고 엔진 채번으로 갈아끼운다."""
        if not auto_scene_number:
            return line
        core = re.sub(r'^\s*S?#?\s*\d*[A-Za-z]?\s*\.?\s*', '', line, count=1)  # ★ v2.3.20 — S#20A. 도 받는다
        if not re.match(r'^(INT\.|EXT\.|INT\./EXT\.)', core, re.IGNORECASE):
            # 예상 밖 형태면 원본 유지 (안전)
            return line
        # ★ v2.3.10 — 교차 편집으로 같은 씬 번호의 헤딩이 여러 번 나오면 처음 매긴 번호를 그대로 쓴다
        _orig = re.match(r'^\s*S?#?\s*(\d+[A-Za-z]?)', line)
        _orig_no = _orig.group(1) if _orig else None
        if _orig_no and _orig_no in _scene_seen:
            return f"S#{_scene_seen[_orig_no]}. {core.strip()}"
        # ★ v2.3.20 — S#20A·S#20B는 앞 씬 번호에 글자를 붙여 둔다. 뒤 씬 번호를 밀지 않는다 (작가 원고 표기)
        if _orig_no and _orig_no[-1].isalpha() and _scene_counter[0] > 0:
            _new = f"{_scene_counter[0]}{_orig_no[-1].upper()}"
            _scene_seen[_orig_no] = _new
            return f"S#{_new}. {core.strip()}"
        _scene_counter[0] += 1
        if _orig_no:
            _scene_seen[_orig_no] = _scene_counter[0]
        return f"S#{_scene_counter[0]}. {core.strip()}"

    # 정규식 패턴
    heading_re = re.compile(
        r'^S?#?\d*[A-Za-z]?\.?\s*(INT\.|EXT\.|INT\./EXT\.)\s*(.+)',
        re.IGNORECASE,
    )
    char_re = re.compile(
        r'^\s{2,}([가-힣a-zA-Z\s]{1,15}?)\s*'
        r'(?:\((V\.O\.|O\.S\.|CONT\'D|cont\'d|v\.o\.|o\.s\.)\))?\s*$',
        re.IGNORECASE,
    )
    inline_dialogue_re = re.compile(
        r'^([가-힣a-zA-Z\s]{1,15}?)\s*'
        r'(?:\((V\.O\.|O\.S\.|CONT\'D|cont\'d|v\.o\.|o\.s\.)\))?\s*'
        r'\t{1,}\s*(?:\(([^)]*)\)\s*)?(.+)',
        re.IGNORECASE,
    )
    paren_re = re.compile(r'^\s{2,}\((.+?)\)\s*$')
    divider_re = re.compile(r'^(═{3,}|─{3,}|={3,}|---)')

    # EP 분리 마커 (Series 전용): "EPISODE N" 라인 + 위/아래 ===== 구분선
    ep_marker_re = re.compile(r'^EPISODE\s+(\d+)\s*$')
    # 비트 헤더 마커: "EP1 — Beat 0. Cold Opening" 또는 "Beat 1 — ..."
    beat_marker_re = re.compile(r'^(?:EP\d+\s*[—\-]\s*)?Beat\s+\d+', re.IGNORECASE)

    # ── 메타 차단 필터 ──
    # ★ v1.9.1 — 정규식 prefix에 마크다운 bold(**) 마커 흡수 추가
    # AI가 출력 시 ` - ⭐ **본질 검증**: ` 같은 마크다운 강조를 섞어 쓰는 경우가
    # 「수비니어샵」 실측에서 44건 누출됐기 때문에 ** 마커 양쪽 흡수가 필수.
    # ★ v1.9.2 — catastrophic backtracking 방지
    # nested quantifier (`(?:...+\**)*`) 가 `═` 39개 같은 입력에서 폭발했음.
    # prefix 부분을 단일 character class 한 번에 흡수하는 형태로 평탄화.
    META_PREFIX_PATTERNS = _SERIES_META_PREFIX_PATTERNS
    META_LINE_RE = re.compile(
        r'^[\s•·\-*⭐★─═□☑✓①②③④⑤⑥⑦⑧⑨⑩]{0,40}\s*\**\s*'
        r'(' + '|'.join(re.escape(p) for p in META_PREFIX_PATTERNS) + r')'
        r'\**(?:\s|[:\-—.(]|$)',
        re.IGNORECASE,
    )
    META_DEV_NOTATION_RE = re.compile(
        r'\((?:Beat\s*\d+|S#\s*\d+|전체|전반|후반)[^)]*'
        r'(?:plant|payoff|→|->)[^)]*\)',
        re.IGNORECASE,
    )
    META_DEV_COMMENT_RE = re.compile(
        r'^[\s•·\-*]+.*?\(S#\s*\d+(?:[/,]\s*\d+)*\)\s*(?:—|-|–)\s*'
        r'(?:미공개|미등장|미해결|공개|폭로|열린|유지|부재)',
        re.IGNORECASE,
    )
    META_IRONY_COMMENT_RE = re.compile(
        r'\(관객\s*[OX].*?(?:유진|주인공|캐릭터|클레어|관객)\s*[OX][^)]*\)\s*(?:—|-|–)\s*'
        r'(?:미공개|미등장|미해결|공개|유지)',
    )
    META_CHARACTER_SUMMARY_RE = re.compile(
        r'^[\s•·\-*]+\s*([가-힣]+(?:[·∙・]\s*[가-힣]+)*(?:\s*커플)?)\s*:',
    )
    META_BULLET_DEV_RE = re.compile(
        r'^[\s•·\-*]+.*?\((?:Beat\s*\d+|S#\s*\d+)[^)]*\)\s*:',
        re.IGNORECASE,
    )
    # Series 전용: "□ XXX: YES/NO" 형태 (장르 강제 체크 4축)
    META_CHECKBOX_RE = re.compile(
        r'^[\s]*□\s*[가-힣A-Za-z]',
    )
    # Series 전용: snake_case 그룹 라벨 ("absolute_goal:" 등)
    META_SNAKECASE_RE = re.compile(
        r'^[\s•·\-*]*\s*([a-z]+(?:_[a-z]+)+)\s*[:\-—]',
    )
    # Series 전용: "맥거핀 N:" 또는 "캐릭터의 비밀:" 식 콜론 메타
    # ★ v1.9.1 — 마크다운 ** 마커 흡수
    META_COLON_HEADER_RE = re.compile(
        r'^[\s•·\-*]*\**\s*(맥거핀\s*\d*|캐릭터\s*비밀|핵심\s*장소|모티프|열린\s*질문|'
        r'(?:[가-힣]{2,4})\s*의?\s*비밀|시즌\s*비밀|중간\s*비밀|에피소드\s*비밀)\**\s*:',
    )

    def is_meta_line(s):
        if not s:
            return False
        if META_LINE_RE.match(s):
            return True
        if re.match(r'^[\s•·\-*⭐★─═]+\s*([a-z]+_[a-z_]+)', s):
            return True
        if META_BULLET_DEV_RE.match(s):
            return True
        if META_CHARACTER_SUMMARY_RE.match(s):
            return True
        if META_DEV_NOTATION_RE.search(s):
            return True
        if META_DEV_COMMENT_RE.match(s):
            return True
        if META_IRONY_COMMENT_RE.search(s):
            return True
        if META_CHECKBOX_RE.match(s):
            return True
        if META_SNAKECASE_RE.match(s):
            return True
        if META_COLON_HEADER_RE.match(s):
            return True
        return False

    # ── 캐릭터명 형식 붕괴 복구 (v2.0.1 강화) ──
    # AI가 다양한 형식으로 출력한 캐릭터+대사 분리를 한 단락으로 복구.
    # 처리 케이스:
    #   A) "캐릭터\n\n대사"     — 빈 줄 사이
    #   B) "캐릭터\n대사"        — 빈 줄 없이 연속  
    #   C) "캐릭터\n(괄호)\n대사" — 행동 지시 분리
    #   D) "캐릭터 (V.O.)\n대사" — V.O./O.S./F 같은 변형
    # 모두 "캐릭터\t\t대사" 또는 "캐릭터\t\t(괄호) 대사" 단일 라인으로 통합.
    # Series 전용 — 캐릭터명 자동 추출
    _series_char_pattern = re.compile(
        r'^([가-힣]{2,8}|[A-Z][a-zA-Z]+|[가-힣]{2,8}\s*#?\d*|남자|여자|위반자|손님|국과수[가-힣\s]*|팀장|반장)'
        r'\s*(\(\s*[VOF]\.?[OS]?\.?\s*\)|\(\s*F\s*\))?$'
    )

    def _is_likely_char_name(s):
        """줄 단독으로 등장한 텍스트가 캐릭터명일 가능성 판정."""
        s = s.strip()
        if not s or len(s) > 20:
            return False
        # 끝의 V.O. / O.S. / F 등 제거 후 본체 검사
        s_clean = re.sub(r'\s*\(\s*[VOF]\.?[OS]?\.?\s*\)\s*$', '', s).strip()
        s_clean = re.sub(r'\s*\(\s*F\s*\)\s*$', '', s_clean).strip()
        if not s_clean or len(s_clean) > 12:
            return False
        # 한글 2~8자 또는 영문 (대문자 시작)
        if not re.match(r'^([가-힣]{2,8}|[A-Z][a-zA-Z]+)(\s*#?\d+)?$', s_clean):
            # 특수 캐릭터명 화이트리스트
            if s_clean not in {'위반자', '손님', '남자', '여자', '팀장', '반장',
                              '운영자', '국과수 김 주임', '국과수 담당자', '집행자'}:
                return False
        # 흔한 비-캐릭터 명사 배제
        excluded = {'그리고', '하지만', '그러나', '그래서', '그러면', '왜냐하면',
                    '결국', '갑자기', '마침내', '여전히', '아직도', '이제는',
                    '그날', '그때', '그곳', '여기', '저기', '거기',
                    '인사동', '서울', '한국', '오늘', '내일', '어제',
                    '카운터', '카메라', '서랍', '계단', '복도', '문턱',
                    '아이템', '매뉴얼', '계약서', '정산서', '영수증', '청구서', '처방전'}
        if s_clean in excluded:
            return False
        return True

    _broken_lines = text.split("\n")
    _fixed_lines = []
    _j = 0
    while _j < len(_broken_lines):
        _cur = _broken_lines[_j].strip()
        
        # 캐릭터명 후보가 아니면 그대로 통과
        if not _is_likely_char_name(_cur):
            _fixed_lines.append(_broken_lines[_j])
            _j += 1
            continue
        
        # 다음 비어있지 않은 줄 찾기
        _next_idx = _j + 1
        while _next_idx < len(_broken_lines) and not _broken_lines[_next_idx].strip():
            _next_idx += 1
        
        # 다음 콘텐츠 줄이 없으면 그대로
        if _next_idx >= len(_broken_lines):
            _fixed_lines.append(_broken_lines[_j])
            _j += 1
            continue
        
        _next_content = _broken_lines[_next_idx].strip()
        
        # 다음 줄이 씬번호/비트헤더/EP헤더면 캐릭터명만 있는 거 — 합치지 않음
        if (_next_content.startswith("S#") or _next_content.startswith("EP") or
            _next_content.startswith("Beat") or _next_content.startswith("===") or
            _next_content.startswith("━━") or _next_content.startswith("───")):
            _fixed_lines.append(_broken_lines[_j])
            _j += 1
            continue
        
        # 다음 줄도 캐릭터명이면 합치지 않음
        if _is_likely_char_name(_next_content):
            _fixed_lines.append(_broken_lines[_j])
            _j += 1
            continue
        
        # 케이스 C: 다음이 (괄호) 행동 지시 + 그 다음이 실제 대사
        if (_next_content.startswith("(") and _next_content.endswith(")")
                and len(_next_content) <= 40):
            # 그 다음 비어있지 않은 줄 찾기
            _after_paren = _next_idx + 1
            while _after_paren < len(_broken_lines) and not _broken_lines[_after_paren].strip():
                _after_paren += 1
            if (_after_paren < len(_broken_lines) and
                _broken_lines[_after_paren].strip() and
                not _is_likely_char_name(_broken_lines[_after_paren].strip())):
                _fixed_lines.append(
                    f"{_cur}\t\t{_next_content} {_broken_lines[_after_paren].strip()}"
                )
                _j = _after_paren + 1
                continue
        
        # 일반 케이스: 캐릭터 + 다음 줄 대사 합치기
        _fixed_lines.append(f"{_cur}\t\t{_next_content}")
        _j = _next_idx + 1
    lines = _fixed_lines

    # ── 본문 변환 루프 ──
    i = 0
    prev_block_type = None  # "scene" | "action" | "dialogue" | "insert" | "ep" | "beat"

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # 빈 줄
        if not stripped:
            i += 1
            continue

        # ── Series 전용 EP 분리 마커 ──
        # 위 라인이 ===== 구분선, 현 라인이 "EPISODE N", 다음 라인이 ===== 면 EP 분리
        if ep_marker_re.match(stripped):
            ep_match = ep_marker_re.match(stripped)
            ep_num = ep_match.group(1)
            _scene_counter[0] = 0   # ★ v2.2.1 — 회별 S#1 리셋
            _scene_seen.clear()
            add_episode_heading(ep_num)
            prev_block_type = "ep"
            i += 1
            continue

        # ── Series 전용 비트 헤더 마커 ──
        # "EP1 — Beat 0. Cold Opening" 또는 "═══════ Beat 1 ═══════" 식
        if beat_marker_re.match(stripped):
            add_beat_heading(stripped)
            prev_block_type = "beat"
            i += 1
            continue

        # ── WRITER_NOTES 마커 블록 스킵 ──
        if "<WRITER_NOTES_BEGIN>" in stripped or "WRITER_NOTES_BEGIN" in stripped:
            i += 1
            while i < len(lines):
                if ("<WRITER_NOTES_END>" in lines[i] or "WRITER_NOTES_END" in lines[i]):
                    i += 1
                    break
                i += 1
            continue

        if "<SPACE_DIVERSITY_CHECK>" in stripped or "SPACE_DIVERSITY_CHECK" in stripped:
            i += 1
            while i < len(lines):
                if "</SPACE_DIVERSITY_CHECK>" in lines[i] or (
                    "SPACE_DIVERSITY_CHECK" in lines[i] and "</" in lines[i]
                ):
                    i += 1
                    break
                i += 1
            continue

        if stripped.startswith("[BLOCK 2:") or stripped.startswith("[BLOCK 2 "):
            i = len(lines)
            continue
        if stripped == "[BLOCK 1: 시나리오 본문]" or stripped.startswith("[BLOCK 1:"):
            i += 1
            continue
        if stripped.startswith("━━━"):
            i += 1
            continue

        # 구분선 스킵 (--- / ═══ / === 등)
        # ★ v1.9.1 — 보수적 스킵 변경
        # 기존: divider 만나면 무조건 다음 헤딩까지 모두 스킵 → '--- TITLE ---' 같은
        #       정상 본문 다음 줄들도 사라지는 부작용
        # 개선: 다음 줄이 명백한 메모 신호(내부 메모/비트 요약/snake_case 등)일 때만
        #       블록 스킵. 아니면 구분선만 한 줄 버리고 다음 줄부터 정상 처리.
        if divider_re.match(stripped):
            # 다음 비-빈 줄 확인
            _peek_j = i + 1
            while _peek_j < len(lines) and not lines[_peek_j].strip():
                _peek_j += 1
            _next_line = lines[_peek_j].strip() if _peek_j < len(lines) else ""

            # 다음 줄이 명백한 메모 신호인지 판정
            _is_memo_block = False
            if _next_line:
                if "내부 메모" in _next_line:
                    _is_memo_block = True
                elif "비트 요약" in _next_line or "비트요약" in _next_line:
                    _is_memo_block = True
                elif is_meta_line(_next_line):
                    _is_memo_block = True
                elif re.match(r'^[\s•·\-*]*\**[a-z]+_[a-z]+', _next_line):
                    _is_memo_block = True

            if _is_memo_block:
                # 메모 블록 — 다음 헤딩까지 스킵
                i += 1
                while i < len(lines):
                    memo_line = lines[i].strip()
                    if heading_re.match(memo_line):
                        break
                    if ep_marker_re.match(memo_line):
                        break
                    if beat_marker_re.match(memo_line):
                        break
                    if "Beat " in memo_line and "—" in memo_line:
                        break
                    i += 1
                continue
            else:
                # 단순 구분선 — 그 줄만 버림
                i += 1
                continue

        # "내부 메모" 블록 스킵
        if "내부 메모" in stripped:
            i += 1
            while i < len(lines):
                memo_line = lines[i].strip()
                if heading_re.match(memo_line):
                    break
                if ep_marker_re.match(memo_line):
                    break
                if beat_marker_re.match(memo_line):
                    break
                i += 1
            continue

        # 개별 메타 라인 차단
        if is_meta_line(stripped):
            i += 1
            continue

        # "═" 또는 "Beat N — ..." 형태의 Beat 헤더 (메타 표기)
        # — beat_marker_re는 이미 위에서 처리되었으므로 여기는 보조 스킵
        if stripped.startswith("═"):
            i += 1
            continue

        # ── 씬 헤딩 ──
        m = heading_re.match(stripped)
        if m:
            add_scene_heading(_renumber_heading(stripped))
            prev_block_type = "scene"
            i += 1
            continue

        # ── 인라인 대사 ──
        im = inline_dialogue_re.match(stripped)
        if im:
            char_name = im.group(1).strip()
            vo_marker = im.group(2) or ""
            inline_paren = im.group(3) or ""
            inline_text = im.group(4).strip()
            if vo_marker:
                char_name = f"{char_name} ({vo_marker})"
            if prev_block_type in ("action", "insert"):
                add_blank_line()
            add_dialogue(char_name, inline_paren, inline_text)
            prev_block_type = "dialogue"
            i += 1
            continue

        # ── 캐릭터명 + 들여쓰기 대사 ──
        cm = char_re.match(line)
        if cm:
            char_name = cm.group(1).strip()
            vo_marker = cm.group(2) or ""
            if vo_marker:
                char_name = f"{char_name} ({vo_marker})"
            parenthetical = ""
            dialogue_lines = []
            if prev_block_type in ("action", "insert"):
                add_blank_line()
            i += 1

            if i < len(lines):
                pm = paren_re.match(lines[i])
                if pm:
                    parenthetical = pm.group(1)
                    i += 1

            while i < len(lines):
                dl = lines[i]
                ds = dl.strip()
                if not ds:
                    break
                if heading_re.match(ds):
                    break
                if ep_marker_re.match(ds):
                    break
                if beat_marker_re.match(ds):
                    break
                if char_re.match(dl):
                    break
                if inline_dialogue_re.match(ds):
                    break
                dialogue_lines.append(ds)
                i += 1

            if dialogue_lines:
                merged_parts = []
                current_dialogue = []
                for dl in dialogue_lines:
                    dl_s = dl.strip()
                    if (dl_s.startswith("(") and dl_s.endswith(")")
                            and len(dl_s) > 2):
                        if current_dialogue:
                            merged_parts.append(("dialogue", " ".join(current_dialogue)))
                            current_dialogue = []
                        merged_parts.append(("action", dl_s))
                    else:
                        current_dialogue.append(dl_s)
                if current_dialogue:
                    merged_parts.append(("dialogue", " ".join(current_dialogue)))

                first = True
                for part_type, part_text in merged_parts:
                    if part_type == "dialogue":
                        if first:
                            add_dialogue(char_name, parenthetical, part_text)
                            parenthetical = ""
                            first = False
                        else:
                            add_dialogue(char_name, "", part_text, continuation=True)
                    else:
                        add_blank_line()
                        add_action(part_text)
                        add_blank_line()
                        first = True
                if first:
                    add_dialogue(char_name, parenthetical, "")
            else:
                add_dialogue(char_name, parenthetical, "")
            prev_block_type = "dialogue"
            continue

        # ★ v2.3.8 — 탭으로 시작하는 대사 둘째 줄 ("\t\t(끊기 전에) ...")은 앞 대사의 연속이다.
        #   이전에는 지문 서식으로 나가서 들여쓰기가 어긋났다.
        if prev_block_type == "dialogue" and re.match(r'^\t+\S', line):
            _cm2 = re.match(r'^\((.+?)\)\s*(.*)$', stripped)
            if _cm2:
                add_dialogue("", _cm2.group(1), _cm2.group(2), continuation=True)
            else:
                add_dialogue("", "", stripped, continuation=True)
            i += 1
            continue

        # ★ v2.3.8 — INSERT 블록은 [/INSERT]까지 한 덩어리로 모아서 넘긴다.
        #   이전에는 한 줄씩 넘겨서 'INSERT — 제목' 줄만으로 빈 블록이 닫히고
        #   ([/INSERT]가 먼저 찍히고) 내용이 그 뒤에 지문으로 나갔다.
        if re.match(r'^INSERT\s*[—\-:]', stripped, re.IGNORECASE):
            _blk = [stripped]
            _j = i + 1
            _closed = False
            while _j < len(lines) and _j - i <= 40:
                _bs = lines[_j].strip()
                if re.match(r'^\[/INSERT\]?$', _bs, re.IGNORECASE):
                    _blk.append(_bs)
                    _j += 1
                    _closed = True
                    break
                if heading_re.match(_bs) or inline_dialogue_re.match(_bs):
                    break
                _blk.append(_bs)
                _j += 1
            if _closed:
                if prev_block_type == "dialogue":
                    add_blank_line()
                add_insert_block(_blk[0], [b for b in _blk[1:-1] if b])
                prev_block_type = "insert"
                i = _j
                continue
            # ★ v2.3.10 — 안에 대사나 씬이 든 인서트(플래시 인서트): 머리말만 찍고 안쪽은 평소대로 처리한다
            if prev_block_type == "dialogue":
                add_blank_line()
            _hp = doc.add_paragraph(style='인서트헤더')
            _hr = _hp.add_run(stripped)
            _hr.font.name = "함초롬바탕"
            _set_eastasia_font(_hr._element.get_or_add_rPr())
            _open_flash[0] = True
            prev_block_type = "insert"
            i += 1
            continue

        if _open_flash[0] and re.match(r'^\[/INSERT\]?$', stripped, re.IGNORECASE):
            _cp = doc.add_paragraph(style='인서트헤더')
            _cr = _cp.add_run('[/INSERT]')
            _cr.font.name = "함초롬바탕"
            _set_eastasia_font(_cr._element.get_or_add_rPr())
            _open_flash[0] = False
            prev_block_type = "insert"
            i += 1
            continue

        # ── 일반 지문 ──
        if prev_block_type == "dialogue":
            add_blank_line()
        add_action(stripped)
        prev_block_type = "action"
        i += 1

    # ── 푸터 ──
    section = doc.sections[0]
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = fp.add_run(f"BLUE JEANS SERIES ENGINE {ENGINE_VERSION} · BLUE JEANS PICTURES")
    fr.font.size = Pt(7)
    fr.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

    doc.add_page_break()
    add_text(f"© 2026 BLUE JEANS PICTURES · Series Engine {ENGINE_VERSION}",
             size=Pt(8), align=WD_ALIGN_PARAGRAPH.CENTER,
             color=RGBColor(0x8E, 0x8E, 0x99))

    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)
    return buf.getvalue()


# ══════════════════════════════════════════════

# ──────────────────────────────────────────────
# 모드 선택 (집필 / 리라이트)
# ──────────────────────────────────────────────
mode = st.radio(
    "모드",
    ["✍️ 집필", "🔄 리라이트"],
    horizontal=True,
    help="집필: 시즌 아크 → 씬 플랜 → 비트 집필 | 리라이트: 기존 비트를 프로듀서 노트·캐스팅 반영하여 구조적 재작성",
)

# ══════════════════════════════════════════════
# 🔄 리라이트 모드 (독립형 — 세션 비의존)
# ══════════════════════════════════════════════
if mode == "🔄 리라이트":
    st.markdown(
        '<div class="section-header">🔄 구조적 리라이트 <span class="en">STRUCTURAL REWRITE · NETFLIX MODE</span></div>',
        unsafe_allow_html=True,
    )
    st.caption(
        "기존 대본 + 기획서 + 프로듀서/캐스팅/모니터링 노트를 붙여넣어 구조적으로 재작성합니다. "
        "집필 모드와 독립적으로 작동합니다."
    )

    # ══════════════════════════════════════════════
    # ★ v2.0.5 — 리라이트 자동 로더 (Creator JSON + Series JSON)
    # ══════════════════════════════════════════════
    def _rw_build_subsequent_summary(beats_dict, from_ep):
        """후속 EP 비트들을 헤더 + 첫 300자 스니펫으로 압축. 토큰 폭주 방지."""
        if not beats_dict:
            return ""
        parts = []
        try:
            sorted_keys = sorted(beats_dict.keys(), key=lambda k: tuple(int(x) for x in k.split("_")))
        except (ValueError, IndexError):
            sorted_keys = list(beats_dict.keys())
        for k in sorted_keys:
            try:
                ep_part, bt_part = k.split("_")
                ep_int = int(ep_part)
                if ep_int <= from_ep:
                    continue
                v = beats_dict.get(k, "")
                if not v:
                    continue
                beat_name = ""
                if int(bt_part) < len(EPISODE_BEATS):
                    beat_name = EPISODE_BEATS[int(bt_part)].get("name", "")
                snippet = v.strip()[:300].replace("\n", " ")
                parts.append(f"[EP{ep_int} Beat{bt_part} — {beat_name}] {snippet}...")
            except (ValueError, IndexError):
                continue
        return "\n\n".join(parts)

    def _rw_sync_beat_from_loaded():
        """EP/Beat 셀렉터 변경 시 호출. 로드된 Series JSON에서 해당 비트 텍스트를 꺼내 pending에 적재."""
        loaded_beats = st.session_state.get("_rw_loaded_beats")
        if not loaded_beats:
            return
        ep = st.session_state.get("rw_ep_num", 1)
        bt = st.session_state.get("rw_beat_num", 0)
        key_str = f"{ep}_{bt}"
        beat_text = loaded_beats.get(key_str, "")
        subsequent_text = _rw_build_subsequent_summary(loaded_beats, ep)
        loaded_plans = st.session_state.get("_rw_loaded_plans", {})
        plan_text = loaded_plans.get(str(ep), "")

        pending = st.session_state.get("_pending_widget_sync", {}) or {}
        pending["rw_beat_text"] = beat_text
        pending["rw_ep_plan"] = plan_text
        pending["rw_subsequent"] = subsequent_text
        st.session_state["_pending_widget_sync"] = pending

    with st.expander("⚡ JSON 자동 로드 (Creator Engine / Series Engine)", expanded=False):
        st.markdown(
            '<div class="small-meta">'
            '<b>Creator Engine JSON</b>: 기획서 5칸(로그라인·GNS·캐릭터·세계관·톤) + LOCKED 자동 채움.<br>'
            '<b>Series Engine JSON</b>: 시즌 아크 · 씬 플랜 · 비트 본문 · 후속 EP를 EP/Beat 선택에 따라 자동 갱신.<br>'
            '외부 대본 리라이트는 이 단계 건너뛰고 아래 칸을 직접 채우세요.'
            '</div>',
            unsafe_allow_html=True,
        )

        col_rwj1, col_rwj2 = st.columns(2)

        # ── Creator Engine JSON ──
        with col_rwj1:
            st.markdown("**📋 Creator Engine JSON**")
            rw_creator_file = st.file_uploader(
                "Creator Engine JSON 파일",
                type=["json"],
                key="rw_creator_uploader",
                label_visibility="collapsed",
            )
            rw_load_creator_btn = st.button(
                "📂 Creator JSON 적용",
                use_container_width=True,
                disabled=(rw_creator_file is None),
                key="rw_load_creator_btn",
            )
            if rw_creator_file is not None:
                st.caption(f"선택됨: `{rw_creator_file.name}`")

            if rw_load_creator_btn and rw_creator_file is not None:
                try:
                    raw = rw_creator_file.read().decode("utf-8")
                    creator_data = json.loads(raw)
                    loaded = extract_from_creator_json_series(creator_data)

                    pending = st.session_state.get("_pending_widget_sync", {}) or {}

                    if loaded.get("logline"):
                        pending["rw_logline"] = loaded["logline"]
                    if loaded.get("gns"):
                        pending["rw_gns"] = loaded["gns"]
                    if loaded.get("characters"):
                        pending["rw_characters"] = loaded["characters"]
                    if loaded.get("world"):
                        pending["rw_world"] = loaded["world"]
                    if loaded.get("tone"):
                        pending["rw_tone"] = loaded["tone"]

                    # 작품 제목도 inputs.title에 주입 (사이드바·파일명용)
                    loaded_title = (loaded.get("title") or "").strip()
                    if loaded_title:
                        st.session_state["inputs"]["title"] = loaded_title
                        pending["input_title"] = loaded_title

                    locked_ext = loaded.get("locked_5_extended", "")
                    if locked_ext:
                        pending["rw_locked"] = locked_ext

                    if pending:
                        st.session_state["_pending_widget_sync"] = pending

                    meta = creator_data.get("_meta", {})
                    ce_ver = meta.get("engine_version", "?")
                    title = loaded.get("title", "(무제)")
                    filled = sum(1 for f in ["logline", "gns", "characters", "world", "tone"] if loaded.get(f))

                    st.success(
                        f"✅ Creator Engine {ce_ver} 로드 완료.\n\n"
                        f"**프로젝트**: {title}\n\n"
                        f"**기획서 필드**: {filled}개 / 5칸 채움"
                    )
                    st.rerun()
                except json.JSONDecodeError as e:
                    st.error(f"JSON 파싱 실패: {e}")
                except Exception as e:
                    st.error(f"로드 중 오류: {e}")

        # ── Series Engine JSON ──
        with col_rwj2:
            st.markdown("**📺 Series Engine JSON**")
            rw_series_file = st.file_uploader(
                "Series Engine 백업 JSON",
                type=["json"],
                key="rw_series_uploader",
                label_visibility="collapsed",
            )
            rw_load_series_btn = st.button(
                "📂 Series JSON 적용",
                use_container_width=True,
                disabled=(rw_series_file is None),
                key="rw_load_series_btn",
            )
            if rw_series_file is not None:
                st.caption(f"선택됨: `{rw_series_file.name}`")

            if rw_load_series_btn and rw_series_file is not None:
                try:
                    raw = rw_series_file.read().decode("utf-8")
                    series_data = json.loads(raw)
                    sess = series_data.get("session", {})
                    meta = series_data.get("_meta", {})

                    if not sess:
                        st.error("session 키가 없습니다. Series Engine 백업이 맞는지 확인하세요.")
                    else:
                        pending = st.session_state.get("_pending_widget_sync", {}) or {}

                        loaded_genre = sess.get("genre", "")
                        if loaded_genre and loaded_genre in GENRE_RULES:
                            pending["rw_genre"] = loaded_genre

                        # 작품 제목 복원 (inputs.title 또는 _meta.project_title)
                        sess_inputs = sess.get("inputs", {}) or {}
                        loaded_title = (sess_inputs.get("title") or "").strip() or (meta.get("project_title") or "").strip()
                        if loaded_title:
                            st.session_state["inputs"]["title"] = loaded_title
                            pending["input_title"] = loaded_title

                        exp_chars = sess.get("expanded_characters", "")
                        if exp_chars:
                            pending["rw_characters"] = exp_chars

                        season_arc = sess.get("season_arc", "")
                        if season_arc:
                            pending["rw_season_arc"] = season_arc

                        locked_list = sess.get("locked_items", []) or []
                        open_list = sess.get("open_items", []) or []
                        if locked_list:
                            pending["rw_locked"] = "\n".join(locked_list)
                        if open_list:
                            pending["rw_open"] = "\n".join(open_list)

                        prod_notes = sess.get("producer_notes_write", "")
                        if prod_notes:
                            pending["rw_producer"] = prod_notes

                        beats_dict = sess.get("episode_beats", {}) or {}
                        plans_dict = sess.get("episode_plans", {}) or {}
                        st.session_state["_rw_loaded_beats"] = beats_dict
                        st.session_state["_rw_loaded_plans"] = plans_dict

                        cur_ep = st.session_state.get("rw_ep_num", 1)
                        cur_bt = st.session_state.get("rw_beat_num", 0)
                        key_str = f"{cur_ep}_{cur_bt}"
                        if key_str in beats_dict:
                            pending["rw_beat_text"] = beats_dict[key_str]
                        if str(cur_ep) in plans_dict:
                            pending["rw_ep_plan"] = plans_dict[str(cur_ep)]

                        subseq_text = _rw_build_subsequent_summary(beats_dict, cur_ep)
                        if subseq_text:
                            pending["rw_subsequent"] = subseq_text

                        if pending:
                            st.session_state["_pending_widget_sync"] = pending

                        se_ver = meta.get("engine_version", "?")
                        saved_at = meta.get("saved_at", "?")
                        eps_planned = meta.get("episodes_planned", 0)
                        beats_written = meta.get("beats_written", 0)
                        title_display = loaded_title or "(제목 없음)"

                        st.success(
                            f"✅ Series Engine {se_ver} 백업 로드 완료.\n\n"
                            f"**작품**: {title_display}\n\n"
                            f"**저장 시각**: {saved_at}\n\n"
                            f"**장르**: {loaded_genre} / **씬 플랜**: {eps_planned}개 EP / **집필 비트**: {beats_written}개\n\n"
                            f"EP/Beat 셀렉터를 바꾸면 해당 비트 본문이 자동으로 따라옵니다."
                        )
                        st.rerun()
                except json.JSONDecodeError as e:
                    st.error(f"JSON 파싱 실패: {e}")
                except Exception as e:
                    st.error(f"로드 중 오류: {e}")

        if st.session_state.get("_rw_loaded_beats"):
            n_beats = len(st.session_state["_rw_loaded_beats"])
            n_plans = len(st.session_state.get("_rw_loaded_plans", {}))
            st.info(f"📺 Series JSON 로드됨: 비트 {n_beats}개, 씬 플랜 {n_plans}개 메모리 보관 중")
            if st.button("🗑️ Series JSON 로드 데이터 비우기", key="rw_clear_loaded"):
                st.session_state.pop("_rw_loaded_beats", None)
                st.session_state.pop("_rw_loaded_plans", None)
                st.rerun()

    # ── ① 기획서 (Creator Engine 산출물) ──
    st.markdown(
        '<div class="section-header">📋 기획서 <span class="en">CREATOR ENGINE OUTPUT</span></div>',
        unsafe_allow_html=True,
    )
    st.caption("Creator Engine에서 완성한 기획서를 붙여넣으세요. 없는 항목은 비워도 됩니다.")

    with st.expander("📝 기획서 붙여넣기", expanded=True):
        rw_logline = st.text_area("로그라인", height=80, placeholder="Logline Pack", key="rw_logline")
        rw_gns = st.text_area("GNS + 서사동력", height=100, placeholder="Goal/Need/Strategy + narrative_drive", key="rw_gns")
        rw_characters = st.text_area("캐릭터 + 바이블", height=180, placeholder="characters + extended_characters + Bible (tactics·secret·speech_pattern)", key="rw_characters")
        col_rw_a, col_rw_b = st.columns(2)
        with col_rw_a:
            rw_world = st.text_area("세계관", height=100, placeholder="World Building", key="rw_world")
        with col_rw_b:
            rw_tone = st.text_area("톤 문서", height=100, placeholder="Tone Document", key="rw_tone")

    # ── ② 기존 대본 ──
    st.markdown(
        '<div class="section-header">📖 기존 대본 <span class="en">EXISTING SCRIPT</span></div>',
        unsafe_allow_html=True,
    )
    st.caption("리라이트할 에피소드의 대본을 붙여넣으세요. 시즌 아크와 씬 플랜도 있으면 결과가 훨씬 좋습니다.")

    rw_genre = st.selectbox("장르", list(GENRE_RULES.keys()), key="rw_genre")

    col_ep, col_bt = st.columns(2)
    with col_ep:
        st.session_state.setdefault("rw_ep_num", 1)
        rw_ep_num = st.number_input(
            "에피소드 번호", min_value=1, max_value=12,
            key="rw_ep_num",
            on_change=_rw_sync_beat_from_loaded,  # ★ v2.0.5
        )
    with col_bt:
        rw_beat_num = st.selectbox(
            "비트 번호",
            list(range(8)),
            format_func=lambda x: f"Beat {x} — {EPISODE_BEATS[x]['name']}" if x < len(EPISODE_BEATS) else f"Beat {x}",
            key="rw_beat_num",
            on_change=_rw_sync_beat_from_loaded,  # ★ v2.0.5
        )

    rw_beat_text = st.text_area(
        f"EP{rw_ep_num} Beat {rw_beat_num} 기존 대본",
        height=300,
        placeholder="리라이트할 비트의 시나리오 텍스트를 여기에 붙여넣으세요.",
        key="rw_beat_text",
    )

    with st.expander("📑 시즌 아크 · 씬 플랜 (선택사항 — 있으면 품질 ↑)", expanded=False):
        rw_season_arc = st.text_area("시즌 아크", height=150, placeholder="시즌 아크 설계 텍스트 (없으면 비워두세요)", key="rw_season_arc")
        rw_episode_plan = st.text_area(f"EP{rw_ep_num} 씬 플랜", height=150, placeholder="해당 에피소드의 씬 플랜 (없으면 비워두세요)", key="rw_ep_plan")

    # ── ③ 후속 에피소드 (연속성 유지용) ──
    with st.expander("📌 후속 에피소드 텍스트 (연속성 유지용 — 선택사항)", expanded=False):
        st.caption(
            "리라이트 대상 이후의 에피소드(EP5~8 등) 텍스트를 붙여넣으면 "
            "리라이트가 후속 에피소드와 모순되지 않도록 검증합니다."
        )
        rw_subsequent = st.text_area(
            "후속 에피소드 텍스트",
            height=200,
            placeholder="EP5~EP8의 대본 텍스트 (요약도 가능)",
            key="rw_subsequent",
        )

    # ── ④ LOCKED / OPEN ──
    with st.expander("🔒 설정 잠금 (LOCKED / OPEN)", expanded=False):
        col_rl, col_ro = st.columns(2)
        with col_rl:
            rw_locked = st.text_area(
                "🔒 LOCKED (변경 불가)", height=120,
                placeholder="서재중: 29세, 묘적사 현장 요원\n기획의도: 20대 취업난이 입사 동기에 반영",
                key="rw_locked",
            )
        with col_ro:
            rw_open = st.text_area(
                "🟢 OPEN (창작 가능)", height=120,
                placeholder="캐릭터 외형, 말투 디테일\n장면별 연출",
                key="rw_open",
            )

    rw_locked_items = [l.strip() for l in rw_locked.strip().split("\n") if l.strip()] if rw_locked.strip() else []
    rw_open_items = [l.strip() for l in rw_open.strip().split("\n") if l.strip()] if rw_open.strip() else []
    rw_locked_block = build_locked_block(rw_locked_items, rw_open_items) if rw_locked_items or rw_open_items else ""

    # ── ⑤ 리라이트 노트 ──
    st.markdown(
        '<div class="section-header">📝 리라이트 노트 <span class="en">REWRITE NOTES</span></div>',
        unsafe_allow_html=True,
    )

    producer_notes = st.text_area(
        "🎬 프로듀서 / 넷플릭스 노트",
        height=150,
        placeholder=(
            "예:\n"
            "- EP1 오프닝이 너무 느리다. 3분 안에 사건으로.\n"
            "- 재중의 감정 변화가 급격하다. EP2까지 서서히.\n"
            "- B-Story 대선 카운트다운이 더 눈에 보여야."
        ),
        key="rw_producer",
    )

    col_n1, col_n2 = st.columns(2)
    with col_n1:
        casting_notes = st.text_area(
            "🎭 캐스팅 노트", height=120,
            placeholder="서재중 역: ○○○ 확정. 절제된 연기.\n최이호 역: △△△. 카리스마+유머.",
            key="rw_casting",
        )
    with col_n2:
        monitoring_notes = st.text_area(
            "📋 모니터링 / 내부 리뷰", height=120,
            placeholder="S#5 심문 씬이 가장 강하다. 유지.\nS#8~10 늘어진다. 압축 필요.",
            key="rw_monitoring",
        )

    # ── ⑥ 실행 ──
    has_text = bool(rw_beat_text.strip())
    has_notes = any([producer_notes.strip(), casting_notes.strip(), monitoring_notes.strip()])

    if not has_text:
        st.info("리라이트할 기존 대본 텍스트를 붙여넣으세요.")
    elif not has_notes:
        st.info("프로듀서 노트, 캐스팅 노트, 모니터링 의견 중 하나 이상을 입력하세요.")

    if st.button(
        f"🔄 EP{rw_ep_num} Beat {rw_beat_num} 구조적 리라이트 실행",
        type="primary",
        use_container_width=True,
        disabled=not (has_text and has_notes),
    ):
        prompt = build_structural_rewrite_prompt(
            beat_text=rw_beat_text,
            ep_num=rw_ep_num,
            beat_num=rw_beat_num,
            season_arc=rw_season_arc,
            episode_plan=rw_episode_plan,
            genre=rw_genre,
            character_bible=rw_characters,
            producer_notes=producer_notes,
            casting_notes=casting_notes,
            monitoring_notes=monitoring_notes,
            subsequent_eps_context=rw_subsequent,
            locked_block=rw_locked_block,
        )
        with st.spinner(f"EP{rw_ep_num} Beat {rw_beat_num}을 구조적으로 리라이트하고 있습니다..."):
            result = stream_response(SYSTEM_PROMPT, prompt, MAX_TOKENS_BEAT)

        # 결과를 세션에 저장 (다운로드용)
        if "rw_results" not in st.session_state:
            st.session_state["rw_results"] = {}
        st.session_state["rw_results"][f"EP{rw_ep_num}_Beat{rw_beat_num}"] = result
        st.rerun()

    # ── 리라이트 결과 표시 + 다운로드 ──
    rw_results = st.session_state.get("rw_results", {})
    if rw_results:
        st.markdown("---")
        st.markdown(
            '<div class="section-header">📥 리라이트 결과 <span class="en">REWRITE RESULTS</span></div>',
            unsafe_allow_html=True,
        )
        timestamp = datetime.now().strftime("%Y%m%d")
        for label, text in rw_results.items():
            with st.expander(f"✅ {label}", expanded=False):
                st.markdown(text[:5000] + ("..." if len(text) > 5000 else ""))
            build_txt_download(text, f"{label}_rewrite_{timestamp}.txt")

        if st.button("🗑️ 리라이트 결과 초기화"):
            st.session_state["rw_results"] = {}
            st.rerun()

    st.markdown("---")
    st.caption(f"© 2026 BLUE JEANS PICTURES · Series Engine {ENGINE_VERSION}")
    st.stop()


# ══════════════════════════════════════════════
# ✍️ 집필 모드 (아래부터 기존 파이프라인)
# ══════════════════════════════════════════════

# STEP 1: 자료 입력
# ══════════════════════════════════════════════

st.markdown(
    '<div class="section-header">📋 자료 입력 <span class="en">STEP 1 · INPUT</span></div>',
    unsafe_allow_html=True,
)

col_s1, col_s2, col_s3 = st.columns(3)
with col_s1:
    st.session_state["num_episodes"] = st.selectbox(
        "🎞️ 에피소드 수", [6, 8],
        index=1 if st.session_state["num_episodes"] == 8 else 0,
    )
with col_s2:
    dur_options = [40, 50, 55, 60]
    # ★ v2.3.0 — 백업에 목록 밖의 분량(예: 55)이 들어 있어도 앱이 멈추지 않게 한다.
    #   (r17 입력 JSON duration=55 복원 시 ValueError로 앱 전체가 죽던 문제)
    try:
        _dur_now = int(st.session_state.get("duration") or 50)
    except (TypeError, ValueError):
        _dur_now = 50
    if _dur_now not in dur_options:
        dur_options = sorted(dur_options + [_dur_now])
    st.session_state["duration"] = st.selectbox(
        "⏱️ 에피소드 분량 (분)", dur_options,
        index=dur_options.index(_dur_now),
    )
with col_s3:
    genre_options = list(GENRE_RULES.keys())
    st.session_state["genre"] = st.selectbox(
        "🎬 장르", genre_options,
        index=genre_options.index(st.session_state["genre"]) if st.session_state["genre"] in genre_options else 0,
    )

# LOCKED / OPEN 설정
with st.expander("🔒 설정 잠금 (LOCKED / OPEN)", expanded=False):
    st.caption(
        "LOCKED = 파이프라인 전 과정에서 절대 변경 불가. "
        "OPEN = AI가 자유롭게 창작 가능. 한 줄에 하나씩 입력하세요."
    )
    col_lock, col_open = st.columns(2)
    with col_lock:
        # ★ v1.8 패치: value= 제거 → setdefault로 초기값 주입 (안티패턴 회피)
        st.session_state.setdefault(
            "locked_input", "\n".join(st.session_state["locked_items"])
        )
        locked_input = st.text_area(
            "🔒 LOCKED (변경 불가)",
            height=150,
            placeholder=(
                "한 줄에 하나씩:\n"
                "서재중: 29세, 묘적사 현장 요원\n"
                "기획의도: 20대 취업난이 재중의 입사 동기에 반영\n"
                "B-Story: 대선 D-47부터 선거일까지 카운트다운"
            ),
            key="locked_input",
        )
    with col_open:
        st.session_state.setdefault(
            "open_input", "\n".join(st.session_state["open_items"])
        )
        open_input = st.text_area(
            "🟢 OPEN (창작 가능)",
            height=150,
            placeholder=(
                "한 줄에 하나씩:\n"
                "캐릭터 외형, 습관, 말투 디테일\n"
                "장면별 시각 연출과 감정 변화\n"
                "대사의 구체적 워딩"
            ),
            key="open_input",
        )
    st.session_state["locked_items"] = [l.strip() for l in locked_input.strip().split("\n") if l.strip()] if locked_input.strip() else []
    st.session_state["open_items"] = [l.strip() for l in open_input.strip().split("\n") if l.strip()] if open_input.strip() else []

INPUT_FIELDS = [
    ("logline",    "① 로그라인",           "Creator Engine의 Logline Pack (시리즈용, 시즌 질문 포함)"),
    ("intention",  "② 기획의도",           "Creator Engine의 KEY POINTS"),
    ("gns",        "③ GNS + 서사동력",     "Goal / Need / Strategy + narrative_drive (desire_origin·arc_direction·goal_need_gap)"),
    ("characters", "④ 캐릭터 + 바이블",    "characters(4인) + extended_characters + 바이블 (tactics·secret·speech_pattern·sample_lines)"),
    ("world",      "⑤ 세계관",             "World Building"),
    ("structure",  "⑥ 구조",               "Synopsis + Storyline + Beat Sheet (시즌 아크 기준)"),
    ("scenes",     "⑦ 장면 설계",          "에피소드별 핵심 장면"),
    ("treatment",  "⑧ 트리트먼트",         "에피소드별 분할 트리트먼트"),
    ("tone",       "⑨ 톤 문서",            "Tone Document (시리즈 톤 지속성 규칙 포함)"),
    # ★ v2.3.0 — 기준 원고. 집필 프롬프트에만 실린다 (설계 단계에는 싣지 않음).
    ("style_reference", "⑩ 기준 원고 (작가 문장)",
     "작가가 직접 쓰거나 고친 원고 몇 씬을 붙여 넣으세요. 집필 문장의 호흡·대사 길이·어휘가 이 원고를 따릅니다. 비워 두면 규칙만으로 집필합니다."),
]

# ★ v1.8 — Creator Engine JSON 자동 로더
with st.expander("⚡ Creator Engine JSON 업로드 (자동 채우기)", expanded=False):
    st.markdown(
        '<div class="small-meta">Creator Engine에서 내려받은 .json 파일을 업로드하면 '
        '아래 9칸이 자동으로 채워집니다.</div>',
        unsafe_allow_html=True,
    )
    json_file = st.file_uploader("Creator Engine JSON 파일", type=["json"], key="creator_json_uploader")
    col_j1, col_j2 = st.columns([1, 2])
    with col_j1:
        load_json_btn = st.button("📂 JSON 적용", use_container_width=True,
                                   disabled=(json_file is None), key="json_load_btn")
    with col_j2:
        if json_file is not None:
            st.caption(f"선택됨: `{json_file.name}`")

    if load_json_btn and json_file is not None:
        try:
            raw = json_file.read().decode("utf-8")
            creator_data = json.loads(raw)
            loaded = extract_from_creator_json_series(creator_data)

            # ★ v1.8 패치: 위젯 key는 위에서 이미 그려졌을 수 있으므로 pending dict에 모음
            pending = st.session_state.get("_pending_widget_sync", {}) or {}

            # 9칸 입력에 주입
            for key, _, _ in INPUT_FIELDS:
                if loaded.get(key):
                    st.session_state["inputs"][key] = loaded[key]
                    pending[f"input_{key}"] = loaded[key]

            # ★ v2.0.5: 작품 제목 자동 주입 (Creator JSON의 project.title)
            loaded_title = (loaded.get("title", "") or "").strip()
            if loaded_title:
                st.session_state["inputs"]["title"] = loaded_title
                pending["input_title"] = loaded_title

            # v1.8: LOCKED 5종 확장 — Creator JSON에서 추출된 LOCKED 항목 자동 추가
            locked_ext = loaded.get("locked_5_extended", "")
            if locked_ext:
                existing = st.session_state.get("locked_items", [])
                new_items = [l.strip() for l in locked_ext.split("\n") if l.strip()]
                # 중복 방지
                for item in new_items:
                    if item not in existing:
                        existing.append(item)
                st.session_state["locked_items"] = existing
                # 위젯 key 동기화 (pending)
                pending["locked_input"] = "\n".join(existing)

            if pending:
                st.session_state["_pending_widget_sync"] = pending

            # 메타 정보
            meta = creator_data.get("_meta", {})
            ce_ver = meta.get("engine_version", "?")
            stage = meta.get("stage", "?")
            title = loaded.get("title", "(무제)")
            locked_count = len(locked_ext.split("\n")) if locked_ext else 0

            st.success(
                f"✅ Creator Engine {ce_ver} / {stage} 단계 로드 완료.\n\n"
                f"**프로젝트**: {title}\n\n"
                f"**로드된 필드**: {sum(1 for k, _, _ in INPUT_FIELDS if loaded.get(k))}개 / 9칸\n\n"
                f"**LOCKED 확장**: {locked_count}개 항목 추가" if locked_count else
                f"✅ Creator Engine {ce_ver} / {stage} 단계 로드 완료.\n\n"
                f"**프로젝트**: {title}\n\n"
                f"**로드된 필드**: {sum(1 for k, _, _ in INPUT_FIELDS if loaded.get(k))}개 / 9칸"
            )
            st.rerun()
        except json.JSONDecodeError as e:
            st.error(f"JSON 파싱 실패: {e}")
        except Exception as e:
            st.error(f"로드 중 오류: {e}")

with st.expander("📝 Creator Engine 결과 붙여넣기 (9칸 + 기준 원고)", expanded=not st.session_state["season_arc"]):
    # ★ v2.0.5 — 작품 제목 (백업 파일명·사이드바·PDF 푸터에 사용)
    _title_widget_key = "input_title"
    st.session_state.setdefault(_title_widget_key, st.session_state["inputs"].get("title", ""))
    st.text_input(
        "🎬 작품 제목",
        placeholder="예: 클레어의 서울 / 수비니어샵 / 왕게임 시즌 2",
        key=_title_widget_key,
        help="백업 JSON 파일명, 사이드바, PDF 푸터에 표시됩니다. 비워두면 장르 기반 파일명으로 폴백.",
    )
    st.session_state["inputs"]["title"] = st.session_state[_title_widget_key]

    for key, label, placeholder in INPUT_FIELDS:
        height = 200 if key == "characters" else 120
        # ★ v1.8 패치: value= 제거 → setdefault로 초기값 주입 (안티패턴 회피)
        widget_key = f"input_{key}"
        # ★ v2.3.0 — 구버전 백업에는 없는 칸이 있을 수 있다 (KeyError 방지)
        st.session_state["inputs"].setdefault(key, "")
        st.session_state.setdefault(widget_key, st.session_state["inputs"][key])
        st.text_area(
            label,
            height=height, placeholder=placeholder, key=widget_key,
        )
        # 위젯 값 → inputs 딕셔너리 동기화 (다른 영역에서 inputs[key]를 직접 읽으므로 유지)
        st.session_state["inputs"][key] = st.session_state[widget_key]


# ══════════════════════════════════════════════
# STEP 2: 시즌 아크
# ══════════════════════════════════════════════

st.markdown(
    '<div class="section-header">🏗️ 시즌 아크 설계 <span class="en">STEP 2 · SEASON ARC</span></div>',
    unsafe_allow_html=True,
)

ne = st.session_state["num_episodes"]
dur = st.session_state["duration"]
genre = st.session_state["genre"]

if st.session_state["season_arc"]:
    # ★ v2.3.0 — 시즌 아크 완결성 검사
    _arc_chk = check_season_arc(st.session_state["season_arc"], ne)
    if not _arc_chk["ok"]:
        _arc_msgs = []
        if _arc_chk["missing_eps"]:
            _arc_msgs.append("빠진 회차: " + ", ".join(f"EP{n}" for n in _arc_chk["missing_eps"]))
        if _arc_chk["missing_sections"]:
            _arc_msgs.append("빠진 항목 번호: " + ", ".join(str(n) for n in _arc_chk["missing_sections"]))
        st.error(
            "시즌 아크가 끝까지 완성되지 않았습니다. " + " / ".join(_arc_msgs)
            + "\n\n이 상태로 씬 플랜을 만들면 빠진 회차는 근거 없이 쓰입니다. 아래에서 다시 설계하세요."
        )
    with st.expander("✅ 시즌 아크 (완료)" if _arc_chk["ok"] else "⚠️ 시즌 아크 (미완성)", expanded=False):
        _regen_arc_ok = st.checkbox("시즌 아크를 지우고 다시 설계합니다", key="regen_arc_confirm")
        if st.button("🔄 시즌 아크 다시 설계", key="regen_arc_btn", disabled=not _regen_arc_ok):
            st.session_state["season_arc"] = ""
            st.rerun()
        st.markdown(st.session_state["season_arc"])
        col_d1, col_d2 = st.columns(2)
        with col_d1:
            build_txt_download(st.session_state["season_arc"], "season_arc.txt")
        with col_d2:
            build_docx_download(
                st.session_state["season_arc"], "season_arc.docx",
                title=f"시즌 아크 — {ne}부작 · {genre}",
            )
else:
    has_input = any(v.strip() for v in st.session_state["inputs"].values())

    st.markdown(
        f'<div class="callout">'
        f'<div class="cl">시즌 설정</div>'
        f'{ne}부작 · 에피소드당 {dur}분 · {genre}'
        f'</div>',
        unsafe_allow_html=True,
    )

    if st.button(f"🎬 {ne}부작 시즌 아크 설계 시작", disabled=not has_input, type="primary", use_container_width=True):
        prompt = build_season_arc_prompt(
            st.session_state["inputs"], ne, dur, genre,
            locked_block=_get_locked_block(),
            monitoring_feedback=st.session_state.get("monitoring_feedback", ""),
            showrunner_notes=st.session_state.get("showrunner_notes", ""),
        )
        with st.spinner("시즌 아크를 설계하고 있습니다..."):
            result = stream_response(PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_ARC, model=_plan_model(), label="시즌 아크", target=["season_arc"])
        st.session_state["season_arc"] = result
        st.rerun()

    # ★ v2.0.4 — 외부 피드백 + 쇼러너 노트 입력 (시즌 아크 미완성 상태에서만 노출)
    with st.expander("🗒️ 외부 모니터링 의견 / 쇼러너 노트 (선택, 시즌 아크 설계에 반영)", expanded=False):
        st.caption(
            "외부 검토자 모니터링 의견 또는 작가 메모를 입력하시면 시즌 아크 설계 시 자동으로 반영됩니다. "
            "비워두면 기존 자료만으로 설계합니다."
        )

        # 기존값 → setdefault로 안전하게 widget 초기화
        st.session_state.setdefault("monitoring_feedback", "")
        st.session_state.setdefault("showrunner_notes", "")

        st.text_area(
            "외부 모니터링 의견",
            height=200,
            placeholder=(
                "예시:\n"
                "검토자 총평: ...\n"
                "컨셉/주제: ...\n"
                "이야기 구조: ...\n"
                "캐릭터: ...\n"
                "대사·톤: ...\n"
                "기타: ..."
            ),
            key="monitoring_feedback",
            help="외부 검토자가 보낸 모니터링 의견을 그대로 붙여넣으세요. 6항목 형태로 구조화되어 있으면 더 정확합니다.",
        )

        st.text_area(
            "쇼러너 / 작가 노트 (최우선 반영)",
            height=150,
            placeholder=(
                "예시:\n"
                "- 검토자 의견 중 '진영 간 갈등 명확화'는 반영하되 '주인공 사진기억능력'은 수용하지 않음.\n"
                "- 정섬-덕문 과거사를 EP3 후반에 명시적으로 회수할 것.\n"
                "- 시즌 2 시드 30%만 남기고 시즌 1은 자체 완결성 강화."
            ),
            key="showrunner_notes",
            help="외부 의견 중 수용/거부 결정, 시즌 아크 설계 시 반드시 반영할 사항 등을 자유 형식으로 작성.",
        )


# ══════════════════════════════════════════════
# STEP 2.5: 시리즈 확장 (v1.7 — 캐릭터·사건 보강 + 핵심 요소 + Plant-Payoff)
# ══════════════════════════════════════════════

if st.session_state["season_arc"]:
    st.markdown(
        '<div class="section-header">🔧 시리즈 확장 <span class="en">STEP 2.5 · SERIES EXPANSION</span></div>',
        unsafe_allow_html=True,
    )

    # ── 2.5a: 캐릭터 확장 ──
    if not st.session_state.get("expanded_characters"):
        st.caption("① 시즌 아크를 분석하여 부족한 캐릭터를 생성합니다.")
        if st.button("👤 캐릭터 확장 분석", type="primary", use_container_width=True, key="char_expand"):
            prompt = build_character_expansion_prompt(
                st.session_state["inputs"],
                st.session_state["season_arc"],
                genre, ne,
                locked_block=_get_locked_block(),
            )
            with st.spinner("캐릭터 확장을 분석하고 있습니다..."):
                result = stream_response(PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_EXPAND, model=_plan_model(), label="시리즈 확장", target=["expanded_characters"])
            st.session_state["expanded_characters"] = result
            st.rerun()
    else:
        with st.expander("👤 캐릭터 확장 (완료)", expanded=False):
            st.markdown(st.session_state["expanded_characters"])

    # ── 2.5b: 사건 보강 ──
    if st.session_state.get("expanded_characters") and not st.session_state.get("expanded_events"):
        st.caption("② 시즌 아크와 기존 트리트먼트를 대조하여 부족한 사건을 보강합니다.")
        if st.button("📋 사건 보강 분석", type="primary", use_container_width=True, key="event_expand"):
            prompt = build_event_expansion_prompt(
                st.session_state["inputs"],
                st.session_state["season_arc"],
                genre, ne,
                locked_block=_get_locked_block(),
            )
            with st.spinner("사건을 보강하고 있습니다..."):
                result = stream_response(PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_EXPAND, model=_plan_model(), label="시리즈 확장", target=["expanded_events"])
            st.session_state["expanded_events"] = result
            st.rerun()
    elif st.session_state.get("expanded_events"):
        with st.expander("📋 사건 보강 (완료)", expanded=False):
            st.markdown(st.session_state["expanded_events"])

    # ── 2.5c: 핵심 요소 추출 + Plant-Payoff 맵 ──
    if st.session_state.get("expanded_events") and not st.session_state["story_elements"]:
        st.caption("③ 맥거핀 · 비밀 · 전술 · 장소 · 모티프 · Plant-Payoff 맵을 추출합니다.")
        if st.button("🔍 핵심 요소 + Plant-Payoff 추출", type="primary", use_container_width=True, key="extract_elements"):
            prompt = build_extract_elements_prompt(
                st.session_state["inputs"],
                st.session_state["season_arc"],
                genre,
                locked_block=_get_locked_block(),
            )
            with st.spinner("핵심 요소를 추출하고 있습니다..."):
                result = stream_response(PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_EXPAND, model=_plan_model(), label="시리즈 확장", target=["story_elements"])
            st.session_state["story_elements"] = result
            st.rerun()
    elif st.session_state["story_elements"]:
        with st.expander("🔍 핵심 요소 + Plant-Payoff (완료)", expanded=False):
            st.markdown(st.session_state["story_elements"])


# ══════════════════════════════════════════════
# STEP 3: 에피소드별 씬 플랜
# ══════════════════════════════════════════════

if st.session_state["season_arc"]:
    st.markdown(
        '<div class="section-header">📑 에피소드별 씬 플랜 <span class="en">STEP 3 · SCENE PLAN</span></div>',
        unsafe_allow_html=True,
    )

    ep_html = '<div class="ep-tabs">'
    for ep in range(1, ne + 1):
        if ep in st.session_state["episode_plans"]:
            ep_html += f'<div class="ep-tab done">EP{ep} ✓</div>'
        else:
            prev_done = (ep == 1) or ((ep - 1) in st.session_state["episode_plans"])
            cls = "current" if prev_done else "pending"
            ep_html += f'<div class="ep-tab {cls}">EP{ep}</div>'
    ep_html += '</div>'
    st.markdown(ep_html, unsafe_allow_html=True)

    for ep in range(1, ne + 1):
        if ep in st.session_state["episode_plans"]:
            # ★ v2.3.0 — 씬 플랜 완결성 검사
            _plan_chk = check_episode_plan(st.session_state["episode_plans"][ep])
            _plan_title = f"✅ EP{ep} 씬 플랜" if _plan_chk["ok"] else f"⚠️ EP{ep} 씬 플랜 (점검 필요)"
            with st.expander(_plan_title, expanded=False):
                if not _plan_chk["ok"]:
                    _plan_msgs = []
                    if _plan_chk["missing_beats"]:
                        _plan_msgs.append("빠진 비트: " + ", ".join(f"Beat {b}" for b in _plan_chk["missing_beats"]))
                    if _plan_chk["dialogue_lines"] > 12:
                        _plan_msgs.append(f"대사 줄 {_plan_chk['dialogue_lines']}개 (설계가 아니라 대본으로 쓰임)")
                    if not _plan_chk["has_footer"]:
                        _plan_msgs.append("마지막 점검 목록 없음 (중간에 끊김)")
                    st.error(
                        f"EP{ep} 씬 플랜이 완성되지 않았습니다. " + " / ".join(_plan_msgs)
                        + f" · 마지막 씬 번호 S#{_plan_chk['max_scene']}"
                    )
                # ★ v2.3.8 — 극화 설계 검사 (정보·경고. 집필을 막지는 않는다)
                _head = _plan_chk.get("head") or {}
                _pl = _plan_chk.get("protagonist_line") or {}
                if _head.get("goal"):
                    st.markdown(
                        f"**에피소드 목표** — {_head['goal']}  \n"
                        f"**막는 힘** — {_head.get('obstacle') or '(적히지 않음)'}  \n"
                        f"**마지막 씬 전에는 말하지 않는 정보** — {_head.get('withheld') or '(적히지 않음)'}"
                    )
                else:
                    st.warning(
                        "이 씬 플랜에는 에피소드 목표가 없습니다 (v2.3.8 이전에 만든 플랜). "
                        "주인공의 행동선을 세우려면 플랜을 다시 생성하십시오."
                    )
                if _pl.get("typed_scenes"):
                    _pb = _pl.get("pursuit_by_beat") or {}
                    st.caption(
                        "주인공 추구 씬 — "
                        + " · ".join(
                            f"B{b}: " + (", ".join(f"S#{n}" for n in _pb.get(b, [])) or "없음")
                            for b in range(8)
                        )
                    )
                    for _run in _pl.get("no_pursuit_runs") or []:
                        st.warning(
                            "주인공이 얻으려다 막히는 씬이 없는 비트가 이어집니다: "
                            + ", ".join(f"Beat {b}" for b in _run)
                            + ". 이 구간에서 주인공이 무엇을 쫓는지 빈칸 결정 칸에 적고 플랜을 다시 생성하십시오."
                        )
                    if _pl.get("solo_intro_scenes"):
                        st.caption(
                            "소개만 하는 씬: "
                            + ", ".join(f"S#{n}" for n in _pl["solo_intro_scenes"])
                            + " (추구·적대 씬 안으로 넣는 것이 원칙)"
                        )
                _gaps = _plan_chk.get("gaps") or []
                if _gaps:
                    st.markdown(f"**빈칸 {len(_gaps)}건** — 기획 자료에 없어서 엔진이 채우지 않은 곳입니다.")
                    for _g in _gaps:
                        st.markdown(f"- {_g}")
                st.session_state.setdefault(
                    f"gap_dec_input_{ep}",
                    (st.session_state.get("gap_decisions") or {}).get(str(ep), ""),
                )
                _gd_text = st.text_area(
                    f"EP{ep} 빈칸에 대한 작가 결정 (한 줄에 하나)",
                    height=120,
                    placeholder="예: 한지석은 복면의 남자가 휘두른 망치에 왼쪽 관자놀이를 맞고 쓰러진다\n"
                                "예: 박철은 캄보디아 여권으로 외국인 심사대를 지난다",
                    key=f"gap_dec_input_{ep}",
                    help="여기 적은 내용은 사실로 취급되어 씬 플랜 재생성과 비트 집필에 그대로 전달됩니다. "
                         "비워 두면 엔진은 그 대목을 '화면에 보이는 결과'까지만 씁니다.",
                )
                _gd_all = dict(st.session_state.get("gap_decisions") or {})
                _gd_all[str(ep)] = (_gd_text or "").strip()
                st.session_state["gap_decisions"] = _gd_all

                _regen_plan_ok = st.checkbox(
                    f"EP{ep} 씬 플랜을 지우고 다시 생성합니다", key=f"regen_plan_confirm_{ep}"
                )
                if st.button(f"🔄 EP{ep} 씬 플랜 다시 생성", key=f"regen_plan_btn_{ep}", disabled=not _regen_plan_ok):
                    del st.session_state["episode_plans"][ep]
                    st.rerun()
                st.markdown(st.session_state["episode_plans"][ep])
                build_txt_download(st.session_state["episode_plans"][ep], f"EP{ep}_scene_plan.txt")

                # v1.7.1: 에피소드별 인물 추가 (게스트/카메오/기능적 조연)
                ep_char_key = f"ep_char_{ep}"
                if st.session_state.get("ep_characters", {}).get(ep):
                    st.markdown("---")
                    st.markdown(f"**👤 EP{ep} 추가 인물**")
                    st.markdown(st.session_state["ep_characters"][ep])
                
                if st.button(f"👤 EP{ep} 인물 추가/갱신", key=f"ep_char_btn_{ep}", use_container_width=True):
                    prompt = build_episode_character_prompt(
                        st.session_state["inputs"],
                        st.session_state["season_arc"],
                        st.session_state["episode_plans"][ep],
                        ep, genre,
                        existing_characters=st.session_state["inputs"].get("characters", ""),
                        expanded_characters=st.session_state.get("expanded_characters", ""),
                        locked_block=_get_locked_block(),
                    )
                    with st.spinner(f"EP{ep} 인물을 설계하고 있습니다..."):
                        result = stream_response(PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_EXPAND, model=_plan_model(), label="시리즈 확장", target=["ep_characters", ep])
                    if "ep_characters" not in st.session_state:
                        st.session_state["ep_characters"] = {}
                    st.session_state["ep_characters"][ep] = result
                    st.rerun()

    next_ep = None
    for ep in range(1, ne + 1):
        if ep not in st.session_state["episode_plans"]:
            next_ep = ep
            break

    if next_ep:
        prev_plan = st.session_state["episode_plans"].get(next_ep - 1, "")
        prev_last_scene = ""
        if next_ep > 1 and bk(next_ep - 1, 7) in st.session_state["episode_beats"]:
            full = st.session_state["episode_beats"][bk(next_ep - 1, 7)]
            prev_last_scene = full[-1500:] if len(full) > 1500 else full

        beats_ref = SEASON_BEATS_8 if ne == 8 else SEASON_BEATS_6
        season_beat_info = ""
        for b in beats_ref:
            if b["ep"] == next_ep:
                season_beat_info = f"{b['beat']} — {b['role']}"
                break

        st.markdown(
            f'<div class="callout">'
            f'<div class="cl">EP{next_ep}</div>'
            f'{season_beat_info}'
            f'</div>',
            unsafe_allow_html=True,
        )

        if st.button(
            f"📝 EP{next_ep} 씬 플랜 생성",
            key=f"gen_plan_{next_ep}",
            type="primary",
            use_container_width=True,
            disabled=_AR_BUSY or bool(missing_planning_data(st.session_state)),
        ):
            prompt = build_episode_plan_prompt(
                st.session_state["inputs"],
                st.session_state["season_arc"],
                next_ep, ne, dur, genre,
                prev_episode_plan=prev_plan,
                prev_episode_last_scene=prev_last_scene,
                locked_block=_get_locked_block(),
                author_decisions=_gap_decision(next_ep),  # ★ v2.3.8
            )
            with st.spinner(f"EP{next_ep} 씬 플랜을 작성하고 있습니다..."):
                result = stream_response(PLAN_SYSTEM_PROMPT, prompt, MAX_TOKENS_PLAN, model=_plan_model(), label=f"EP{next_ep} 씬 플랜", target=["episode_plans", next_ep])
            st.session_state["episode_plans"][next_ep] = result
            st.rerun()


# ══════════════════════════════════════════════
# STEP 4: 비트별 집필
# ══════════════════════════════════════════════

if st.session_state["episode_plans"]:
    st.markdown(
        '<div class="section-header">✍️ 비트별 집필 <span class="en">STEP 4 · WRITING</span></div>',
        unsafe_allow_html=True,
    )

    _plan_miss = missing_planning_data(st.session_state)
    if _plan_miss:
        st.error("⛔ 기획 자료가 비어 있어 씬 플랜·비트 집필을 막았습니다 — " + ", ".join(_plan_miss)
                 + ". 기획 자료 없이 쓰면 기획안과 다른 이야기가 나옵니다. 입력 칸과 시즌 아크가 든 백업을 불러오세요.")
    # ★ v2.3.13 — 자동 연속 집필
    _ar_now = _jobs.AUTORUNS.get(st.session_state.get("_autorun_id") or "")
    _ar_running = bool(_ar_now) and not _ar_now.get("done")
    with st.expander("🚀 자동 연속 집필 (여러 회를 한 번에)", expanded=_ar_running):
        _ne_ar = int(st.session_state.get("num_episodes", 8) or 8)
        _first_open = next(
            (e for e in range(1, _ne_ar + 1)
             if any(bk(e, b) not in st.session_state["episode_beats"] for b in range(8))),
            _ne_ar,
        )
        if _ar_now:
            _status = "진행 중" if _ar_running else "끝남"
            st.markdown(
                f"**EP{_ar_now['from']}~EP{_ar_now['to']} · {_status}** · 시작 {_ar_now['at']} · "
                f"이번 실행 비용 \\${_ar_now['cost']:.2f} / 상한 \\${_ar_now['cap']:.0f}"
            )
            if _ar_now.get("now"):
                st.caption(f"지금 쓰는 것: {_ar_now['now']}")
            if _ar_now.get("end_reason"):
                st.success(_ar_now["end_reason"])
            if _ar_now.get("error"):
                st.error("멈춤 — " + _ar_now["error"])
            if _ar_now.get("log"):
                st.caption("\n\n".join(_l.replace("$", "\\$") for _l in _ar_now["log"][-12:]))
            _c1, _c2 = st.columns(2)
            with _c1:
                if st.button("🔄 진행 상황 새로 보기", key="ar_refresh", use_container_width=True):
                    st.rerun()
            with _c2:
                if _ar_running and st.button("⏹ 중지 (진행 중인 호출만 마침)", key="ar_stop", use_container_width=True):
                    _ar_now["stop_req"] = True
                    st.rerun()
            if _ar_running:
                st.caption("화면을 닫거나 휴대폰이 잠겨도 서버에서 계속 씁니다. 다시 열면 이 주소로 결과를 이어 받습니다. "
                           "진행 중에는 아래의 비트 집필 버튼을 누르지 마세요.")
        if not _ar_running:
            st.caption(
                "시작 회부터 끝 회까지 씬 플랜(없는 회만)과 비트 8개를 차례로 씁니다. 이미 쓴 비트는 건너뜁니다. "
                "작가가 정하지 않은 빈칸은 채우지 않고 넘어갑니다. 통독 점검은 끝난 뒤 회마다 따로 누릅니다."
            )
            st.session_state.setdefault("ar_from", int(_first_open))
            st.session_state.setdefault("ar_to", _ne_ar)
            st.session_state.setdefault("ar_cap", 60)
            st.session_state.setdefault("ar_review_mode", "점검만")
            _a1, _a2, _a3 = st.columns(3)
            with _a1:
                st.number_input("시작 회", min_value=1, max_value=_ne_ar, step=1, key="ar_from")
            with _a2:
                st.number_input("끝 회", min_value=1, max_value=_ne_ar, step=1, key="ar_to")
            with _a3:
                st.number_input("비용 상한 ($)", min_value=1, max_value=500, step=5, key="ar_cap")
            st.radio(
                "회를 다 쓴 뒤 (이미 쓴 회를 범위에 넣으면 이것만 합니다)",
                ["안 함", "점검만", "점검 후 걸린 비트 고쳐 쓰기"],
                key="ar_review_mode", horizontal=True,
                help="점검만: 통독 점검 결과(걸린 문장 목록)만 남기고 원고는 그대로 둡니다. "
                     "고쳐 쓰기: 걸린 비트를 한 번씩 고쳐 씁니다 (비트당 $0.4~1.3).",
            )
            _ar_miss = missing_planning_data(st.session_state)
            if _ar_miss:
                st.error("기획 자료가 비어 있어 자동 집필을 시작할 수 없습니다 — " + ", ".join(_ar_miss)
                         + ". 입력 칸과 시즌 아크가 든 백업을 불러오세요.")
            _ar_ok = int(st.session_state["ar_to"]) >= int(st.session_state["ar_from"]) and not st.session_state.get("_job_id") and not _ar_miss
            if st.button("🚀 자동 연속 집필 시작", key="ar_start", type="primary",
                         use_container_width=True, disabled=not _ar_ok):
                if not st.session_state.get("_sid"):
                    st.session_state["_sid"] = uuid.uuid4().hex[:16]
                _run = start_autorun(st.session_state["ar_from"], st.session_state["ar_to"], st.session_state["ar_cap"], review={"점검만": "check", "점검 후 걸린 비트 고쳐 쓰기": "fix"}.get(st.session_state.get("ar_review_mode"), ""))
                st.session_state["_autorun_id"] = _run["id"]
                try:
                    st.query_params["run"] = _run["id"]
                except Exception:
                    pass
                st.rerun()

    # ★ v2.2.1 — 작품별 표현 면제 문구
    with st.expander("⚖️ 표현 면제 문구 (플롯 필수 계량·규격)", expanded=False):
        st.caption(
            "계량 표기는 기본적으로 차단됩니다. 그런데 작품에 따라 물증으로 "
            "반드시 정확히 표기해야 하는 수치가 있습니다. 여기 등록한 문구는 "
            "차단 대상에서 빠지고, 대신 **에피소드당 1회**만 허용됩니다. "
            "두 번째부터는 '같은 규격'으로 받으라고 모델에게 지시합니다."
        )
        st.session_state.setdefault(
            "expression_exemptions_input",
            "\n".join(st.session_state.get("expression_exemptions") or []),
        )
        _exempt_text = st.text_area(
            "면제 문구 (한 줄에 하나)",
            height=110,
            placeholder="가로 8센티\n세로 12센티\n120센티",
            key="expression_exemptions_input",
        )
        st.session_state["expression_exemptions"] = [
            _l.strip() for _l in (_exempt_text or "").split("\n") if _l.strip()
        ]
        if st.session_state["expression_exemptions"]:
            st.caption(
                f"등록 {len(st.session_state['expression_exemptions'])}건 · "
                f"EP당 각 {EXEMPT_LIMIT_PER_EP}회 허용"
            )

    # v1.7: 프로듀서 노트 (집필모드)
    with st.expander("🎬 프로듀서 노트 (집필 시 반영)", expanded=False):
        st.caption("여기에 입력한 노트가 모든 비트 집필에 자동 주입됩니다.")
        st.session_state["producer_notes_write"] = st.text_area(
            "프로듀서 노트",
            value=st.session_state.get("producer_notes_write", ""),
            height=100,
            placeholder="예: 대사를 더 날카롭게, B-Story 비중을 늘려라, EP3부터 긴장감 ↑",
            key="producer_notes_write_input",
        )

    available_eps = sorted(st.session_state["episode_plans"].keys())
    selected_ep = st.selectbox(
        "집필할 에피소드 선택",
        available_eps,
        format_func=lambda x: f"EP{x}",
        key="write_ep_select",
    )

    if selected_ep:
        next_beat = None
        beat_html = '<div class="beat-row">'
        for b in range(8):
            key = bk(selected_ep, b)
            if key in st.session_state["episode_beats"]:
                beat_html += f'<div class="beat-dot done">✓</div>'
            elif next_beat is None:
                beat_html += f'<div class="beat-dot current">{b}</div>'
                next_beat = b
            else:
                beat_html += f'<div class="beat-dot pending">{b}</div>'
        beat_html += '</div>'
        st.markdown(beat_html, unsafe_allow_html=True)

        st.caption(" · ".join([f"B{b['beat']}={b['name']}" for b in EPISODE_BEATS]))

        # ★ v2.2.0 — 직전 집필 비트 자동 검증 결과 (표시 전용 · 차단 없음)
        _val = st.session_state.get("_beat_validation") or {}
        if _val and _val.get("ep") == selected_ep:
            _vr = _val.get("result") or {}
            _errs = _vr.get("errors") or []
            _warns = _vr.get("warnings") or []
            _infos = _vr.get("infos") or []
            if _errs or _warns or _infos:
                with st.expander(
                    f"🔎 Beat {_val.get('beat')} 자동 검증 — "
                    f"오류 {len(_errs)} · 경고 {len(_warns)} · 알림 {len(_infos)}",
                    expanded=bool(_errs),
                ):
                    st.caption(
                        "검출만 합니다. 원고는 정상 저장되었고 자동 수정·자동 재생성은 하지 않습니다. "
                        "다시 쓸지는 아래 '마지막 비트 다시 쓰기'로 판단하십시오."
                    )
                    for _cid, _cname, _n, _sample in _errs:
                        st.error(f"[{_cid}] {_cname} — {_n}건\n\n예: {_sample[:120]}")
                    for _cid, _cname, _n, _sample in _warns:
                        st.warning(f"[{_cid}] {_cname} — {_n}건\n\n예: {_sample[:120]}")
                    if _infos:
                        st.info(
                            "[C8] 누적 상한 도달\n\n"
                            + "\n".join(f"· {_k} — {_msg}" for _k, _msg in _infos)
                        )

        for b in range(8):
            key = bk(selected_ep, b)
            if key in st.session_state["episode_beats"]:
                beat_name = EPISODE_BEATS[b]["name"] if b < len(EPISODE_BEATS) else f"Beat {b}"
                with st.expander(f"✅ Beat {b} — {beat_name}", expanded=False):
                    st.markdown(st.session_state["episode_beats"][key])

        if next_beat is not None:
            beat_info = EPISODE_BEATS[next_beat] if next_beat < len(EPISODE_BEATS) else EPISODE_BEATS[-1]

            st.markdown(
                f'<div class="callout" style="border-left-color:var(--y)">'
                f'<div class="cl">EP{selected_ep} · Beat {next_beat}</div>'
                f'{beat_info["name"]} — {beat_info["minutes"]} — {beat_info["role"]}'
                f'</div>',
                unsafe_allow_html=True,
            )

            prev_beat_text = ""
            if next_beat > 0:
                prev_beat_text = st.session_state["episode_beats"].get(bk(selected_ep, next_beat - 1), "")
            elif selected_ep > 1:
                prev_beat_text = st.session_state["episode_beats"].get(bk(selected_ep - 1, 7), "")

            char_bible = st.session_state["inputs"].get("characters", "")
            # v1.7.1: 에피소드별 추가 인물 정보를 캐릭터 바이블에 합산
            ep_extra_chars = st.session_state.get("ep_characters", {}).get(selected_ep, "")
            # ★ v2.3.0 — 부가 정보는 바이블 뒤에 붙이지 않고 따로 모아 전달한다
            char_extras = ""
            if ep_extra_chars:
                char_extras += f"\n\n[EP{selected_ep} 추가 인물 — 게스트/카메오/기능적 조연]\n{ep_extra_chars}"
            # 시즌 확장 캐릭터도 합산
            expanded_chars = st.session_state.get("expanded_characters", "")
            if expanded_chars:
                char_extras += f"\n\n[시리즈 확장 캐릭터]\n{expanded_chars[:6000]}"

            # v1.8: Profession Pack — 캐릭터 직업 디테일 자동 주입
            profession_block = ""
            try:
                # 캐릭터 바이블에서 직업 정보 감지
                prof_text = st.session_state["inputs"].get("characters", "")
                if prof_text:
                    profession_block = build_multi_profession_block([
                        {"name": "", "occupation": prof_text}
                    ])
                    if profession_block:
                        char_extras += f"\n\n{profession_block[:3000]}"
            except Exception:
                pass

            # v1.8: Period Pack — 시대 디테일 자동 주입
            period_block = ""
            try:
                locked_text = "\n".join(st.session_state.get("locked_items", []))
                world_text = st.session_state["inputs"].get("world", "")
                combined_text = f"{locked_text}\n{world_text}"
                if combined_text.strip():
                    period_block = build_period_block_auto(combined_text)
                    if period_block:
                        char_extras += f"\n\n{period_block[:2000]}"
            except Exception:
                pass

            # ★ v2.3.0 — 이 비트의 씬 플랜 구간이 있는지 확인. 없으면 집필을 막는다.
            _beat_plan_sec = extract_beat_plan_section(
                st.session_state["episode_plans"][selected_ep], next_beat
            )
            _can_write = True
            if not _beat_plan_sec:
                st.error(
                    f"EP{selected_ep} 씬 플랜에 Beat {next_beat} 구간이 없습니다. "
                    "플랜 없이 쓰면 모델이 사건을 지어냅니다. STEP 3에서 씬 플랜을 다시 생성하세요."
                )
                _can_write = st.checkbox(
                    "씬 플랜 구간 없이 집필합니다 (권장하지 않음)",
                    key=f"force_write_{selected_ep}_{next_beat}",
                )

            if st.button(
                f"🖊️ EP{selected_ep} Beat {next_beat} [{beat_info['name']}] 집필",
                key=f"write_{selected_ep}_{next_beat}",
                type="primary",
                use_container_width=True,
                disabled=(not _can_write) or _AR_BUSY or bool(missing_planning_data(st.session_state)),
            ):
                # v1.7: 비트 구조 유형 추적
                prev_struct = st.session_state.get("beat_structure_types", {}).get(
                    bk(selected_ep, next_beat - 1), ""
                ) if next_beat > 0 else ""
                # v1.8: 적응형 컨텍스트 관리 — EP 진행에 따라 정보량 자동 조절
                ep_summary = ""
                if selected_ep > 1:
                    # 적응형: EP 진행에 따라 이전 에피소드 정보량 조절
                    ep_summaries = st.session_state.get("episode_summaries", {})
                    # 아직 요약이 없는 에피소드는 생성
                    for prev_ep in range(1, selected_ep):
                        if prev_ep not in ep_summaries:
                            s = summarize_episode_context(st.session_state["episode_beats"], prev_ep)
                            if s:
                                if "episode_summaries" not in st.session_state:
                                    st.session_state["episode_summaries"] = {}
                                st.session_state["episode_summaries"][prev_ep] = s
                    ep_summary = build_adaptive_context(
                        st.session_state["episode_beats"],
                        selected_ep,
                        st.session_state.get("episode_summaries", {}),
                    )

                # v1.8: 비트 간 중복 방지 — 이전 비트 정보를 inputs에 임시 추가
                inputs_with_beats = dict(st.session_state["inputs"])
                inputs_with_beats["_episode_beats"] = st.session_state.get("episode_beats", {})

                # ★ v2.0 — 시즌 표현 누적 DB (없으면 빈 dict)
                # ★ v2.2.0 — 구버전 평면 스키마는 여기서 층위 스키마로 변환
                st.session_state["season_expression_db"] = migrate_expression_db(
                    st.session_state.get("season_expression_db")
                )
                _season_expr_db = st.session_state["season_expression_db"]

                prompt = build_write_episode_beat_prompt(
                    inputs_with_beats,
                    st.session_state["season_arc"],
                    st.session_state["episode_plans"][selected_ep],
                    selected_ep, next_beat, ne, dur, genre,
                    prev_beat_text=prev_beat_text,
                    character_bible=char_bible,
                    story_elements=st.session_state.get("story_elements", ""),
                    locked_block=_get_locked_block(),
                    producer_notes=st.session_state.get("producer_notes_write", ""),
                    prev_beat_structure_type=prev_struct,
                    episode_context_summary=ep_summary,
                    season_expression_db=_season_expr_db,  # v2.0
                    # ★ v2.0.8 — EP 첫 비트(Beat 0)인 경우 씬 번호 S#1부터 리셋
                    is_first_beat_of_episode=(next_beat == 0),
                    # ★ v2.0.9 — 세계관/스케일 전문 주입 (글로벌 스케일 축소 방지)
                    world_setting=st.session_state.get("inputs", {}).get("world", ""),
                    # ★ v2.3.0 — 확장 인물·직업팩·시대팩 분리 전달
                    character_extras=char_extras,
                    # ★ v2.3.8 — 빈칸: 작가 결정은 사실로, 미결정은 '채우지 않는다'로
                    author_decisions=_gap_decision(selected_ep),
                    open_gaps=_open_gaps(selected_ep),
                )
                with st.spinner(f"EP{selected_ep} Beat {next_beat}을 집필하고 있습니다..."):
                    result = stream_response(
                        SYSTEM_PROMPT, prompt, MAX_TOKENS_BEAT,
                        label=f"EP{selected_ep} Beat {next_beat} 집필",
                        target=["episode_beats", bk(selected_ep, next_beat)],
                    )
                # ★ v2.3.17 — 찍을 수 없는 지문은 그 문장만 바로 고친다
                _neg = find_negative_action_lines(result)
                if _neg:
                    with st.spinner(f"찍을 수 없는 지문 {len(_neg)}건을 고치고 있습니다..."):
                        _rep = stream_response(SYSTEM_PROMPT, build_negative_fix_prompt(_neg), 4000,
                                               label=f"EP{selected_ep} Beat {next_beat} 지문 손질")
                    result, _ = apply_negative_fixes(result, _neg, _rep)
                result = strip_leading_dialogue_ellipsis(result)
                st.session_state["episode_beats"][bk(selected_ep, next_beat)] = result

                # ★ v2.0 — 시즌 표현 누적 DB 갱신
                _exempt = st.session_state.get("expression_exemptions") or []
                update_season_expression_db(
                    st.session_state["season_expression_db"],
                    result, selected_ep, next_beat, exemptions=_exempt,
                )

                # ★ v2.2.0 — 집필 직후 금지 패턴 자동 검증 (표시 전용, 차단 없음)
                # st.rerun() 직후에도 결과가 보이도록 세션에 저장한다.
                st.session_state["_beat_validation"] = {
                    "ep": selected_ep,
                    "beat": next_beat,
                    "result": validate_beat_output(
                        result, selected_ep, next_beat,
                        st.session_state["season_expression_db"],
                        exemptions=_exempt,
                    ),
                }

                # v1.7: 비트 구조 유형 자동 추출
                if "beat_structure_types" not in st.session_state:
                    st.session_state["beat_structure_types"] = {}
                for code in ["INV", "CON", "REV", "EMO", "ACT", "SIL"]:
                    if f"[{code}]" in result:
                        st.session_state["beat_structure_types"][bk(selected_ep, next_beat)] = code
                        break
                st.rerun()
        else:
            st.markdown(
                f'<div class="callout" style="border-left-color:var(--g)">'
                f'<div class="cl">🎉 완료</div>'
                f'EP{selected_ep} 전체 집필 완료!'
                f'</div>',
                unsafe_allow_html=True,
            )

        # 다시 쓰기
        st.markdown("---")
        last_done = None
        for b in range(7, -1, -1):
            if bk(selected_ep, b) in st.session_state["episode_beats"]:
                last_done = b
                break

        if last_done is not None:
            st.markdown('<div class="cl">🔄 마지막 비트 다시 쓰기</div>', unsafe_allow_html=True)
            rewrite_instruction = st.text_area(
                f"EP{selected_ep} Beat {last_done} 수정 지시",
                placeholder="예: 대사를 더 날카롭게, 클리프행어를 Betrayal로 변경, S#15 삭제...",
                height=80,
                key="rewrite_inst",
            )
            if st.button(
                f"🔄 Beat {last_done} 다시 쓰기",
                key="rewrite_btn",
                disabled=not rewrite_instruction.strip() if isinstance(rewrite_instruction, str) else True,
            ):
                original = st.session_state["episode_beats"][bk(selected_ep, last_done)]
                prompt = build_rewrite_prompt(original, rewrite_instruction, genre, character_bible=char_bible, locked_block=_get_locked_block())
                with st.spinner(f"Beat {last_done}을 다시 쓰고 있습니다..."):
                    result = stream_response(SYSTEM_PROMPT, prompt, MAX_TOKENS_REWRITE)
                st.session_state["episode_beats"][bk(selected_ep, last_done)] = strip_leading_dialogue_ellipsis(result)
                # ★ v2.2.0 — 비트가 교체되었으므로 표현 누적 DB를 전체 재계산.
                # 증분 누적만 하면 옛 원고의 어휘가 DB에 남아 카운터가 어긋난다.
                _exempt = st.session_state.get("expression_exemptions") or []
                _seed_names = (st.session_state.get("season_expression_db") or {}).get("_names") or []
                st.session_state["season_expression_db"] = rebuild_expression_db(
                    st.session_state.get("episode_beats", {}),
                    exemptions=_exempt,
                    seed_names=_seed_names,
                )
                st.session_state["_beat_validation"] = {
                    "ep": selected_ep,
                    "beat": last_done,
                    "result": validate_beat_output(
                        result, selected_ep, last_done,
                        st.session_state["season_expression_db"],
                        exemptions=_exempt,
                    ),
                }
                st.rerun()

        # ★ v2.3.8 — 씬 분량 측정 + 통독 점검
        _ep_beats_all = st.session_state.get("episode_beats", {})
        _written = [b for b in range(8) if bk(selected_ep, b) in _ep_beats_all]
        if _written:
            _plan_now = st.session_state["episode_plans"][selected_ep]
            _types_now = plan_scene_types(_plan_now)
            with st.expander(f"📏 EP{selected_ep} 씬 분량 (집필된 비트)", expanded=False):
                _rows, _total, _thin = [], 0, []
                for _b in _written:
                    for _sc in measure_scenes(_ep_beats_all[bk(selected_ep, _b)]):
                        _t = _types_now.get(_sc["num"], "")
                        _lo, _hi = SCENE_LENGTH_BY_TYPE.get(_t, (0, 0))
                        _flag = ""
                        if _lo and _sc["chars"] < _lo * 0.8:
                            _flag = "얇음"
                            _thin.append(_sc["num"])
                        _rows.append({
                            "비트": _b, "씬": f"S#{_sc['num']}", "유형": _t or "-",
                            "글자 수": _sc["chars"], "대사 줄": _sc["dialogue"],
                            "기준": f"{_lo:,}~{_hi:,}" if _lo else "-", "판정": _flag,
                        })
                        _total += _sc["chars"]
                _ep_bud = episode_char_budget(st.session_state.get("duration", 50))
                st.caption(
                    f"본문 합계 {_total:,}자 (회 기준 약 {_ep_bud:,}자, {_total / max(_ep_bud, 1):.0%}) · 씬 {len(_rows)}개"
                    + (f" · 기준보다 얇은 씬: {', '.join(f'S#{n}' for n in _thin)}" if _thin else "")
                )
                st.dataframe(_rows, hide_index=True)
                _bad_names = []
                for _b in _written:
                    for _w in find_banned_names(_ep_beats_all[bk(selected_ep, _b)]):
                        _bad_names.append(f"Beat {_b}: {_w}")
                if _bad_names:
                    st.warning("실제 방송사·신문사 이름이 들어 있습니다 — " + " / ".join(_bad_names))

            # ★ v2.3.17 — 이미 쓴 회의 찍을 수 없는 지문을 한 번에 손질 (회당 호출 1회, 문장만 고친다)
            _neg_by_beat = {_b: find_negative_action_lines(_ep_beats_all[bk(selected_ep, _b)]) for _b in _written}
            _neg_total = sum(len(v) for v in _neg_by_beat.values())
            if _neg_total:
                if st.button(
                    f"🧹 EP{selected_ep} 찍을 수 없는 지문 손질 — {_neg_total}건 ('~하지 않는다' 지문만 고칩니다)",
                    key=f"negfix_btn_{selected_ep}", use_container_width=True, disabled=_AR_BUSY,
                ):
                    _items, _owner = [], []
                    for _b, _lst in _neg_by_beat.items():
                        for _it in _lst:
                            _items.append(_it)
                            _owner.append(_b)
                    with st.spinner(f"EP{selected_ep}의 지문 {_neg_total}건을 고치고 있습니다..."):
                        _rep = stream_response(SYSTEM_PROMPT, build_negative_fix_prompt(_items), 8000,
                                               label=f"EP{selected_ep} 지문 손질 ({_neg_total}건)")
                    # 답의 번호를 비트별 번호로 나눠 반영한다
                    _fix_lines = {}
                    for _ln in (_rep or "").split("\n"):
                        _m = re.match(r"\s*(\d+)\s*[).]\s*(.+?)\s*$", _ln)
                        if _m:
                            _fix_lines[int(_m.group(1))] = _m.group(2)
                    _beats_new = dict(st.session_state["episode_beats"])
                    for _b in _neg_by_beat:
                        _sub, _sub_rep = [], []
                        for _i, (_it, _ob) in enumerate(zip(_items, _owner), 1):
                            if _ob == _b and _i in _fix_lines:
                                _sub.append(_it)
                                _sub_rep.append(f"{len(_sub)}) {_fix_lines[_i]}")
                        if _sub:
                            _beats_new[bk(selected_ep, _b)], _ = apply_negative_fixes(
                                _beats_new[bk(selected_ep, _b)], _sub, "\n".join(_sub_rep))
                    st.session_state["episode_beats"] = _beats_new
                    st.rerun()
            st.markdown('<div class="cl">📖 통독 점검</div>', unsafe_allow_html=True)
            st.caption(
                "집필과 다른 호출이 원고를 처음부터 읽고, 규칙을 어긴 문장을 그대로 옮겨 적습니다. "
                "속마음 지문, 미리 샌 정보, 씬마다 달라진 주소·부상·시각, 기획안에 없는 사건, 주인공의 행동이 없는 비트를 찾습니다."
            )
            _reviews = st.session_state.get("episode_reviews") or {}
            _review_now = _reviews.get(str(selected_ep), "")
            if st.button(
                f"📖 EP{selected_ep} 통독 점검" + (" 다시 하기" if _review_now else ""),
                key=f"review_btn_{selected_ep}",
                use_container_width=True,
            ):
                _script = assemble_episode_script(_ep_beats_all, selected_ep)
                _bible = st.session_state["inputs"].get("characters", "")
                _speech = select_character_blocks(_bible, focus_text=_script) if _bible else ""
                _gap_txt = "\n".join(f"- {g}" for g in _open_gaps(selected_ep))
                _dec = _gap_decision(selected_ep)
                if _dec:
                    _gap_txt = (_gap_txt + "\n" if _gap_txt else "") + "[작가가 정한 사실]\n" + _dec
                _rv_prompt = build_episode_review_prompt(
                    _script, selected_ep,
                    plan_head=extract_plan_head(_plan_now),
                    fact_ledger=latest_fact_ledger(_ep_beats_all, selected_ep, max(_written) + 1),
                    locked_block=_get_locked_block(),
                    gap_block=_gap_txt,
                    speech_rules=_speech,
                    author_storyline=extract_episode_storyline(
                        st.session_state["inputs"].get("structure", ""), selected_ep
                    ),
                )
                with st.spinner(f"EP{selected_ep}을 통독하고 있습니다..."):
                    _rv = stream_response(
                        PLAN_SYSTEM_PROMPT, _rv_prompt, MAX_TOKENS_PLAN,
                        model=_plan_model(), label=f"EP{selected_ep} 통독 점검",
                        target=["episode_reviews", str(selected_ep)],
                    )
                _reviews = dict(st.session_state.get("episode_reviews") or {})
                _reviews[str(selected_ep)] = _rv
                st.session_state["episode_reviews"] = _reviews
                st.rerun()

            if _review_now:
                with st.expander(f"📖 EP{selected_ep} 통독 점검 결과", expanded=True):
                    st.text(_review_now)
                    build_txt_download(_review_now, f"EP{selected_ep}_review.txt")
            if True:
                _beat_scene_map = {
                    _b: [x["num"] for x in measure_scenes(_ep_beats_all[bk(selected_ep, _b)])]
                    for _b in _written
                }
                # ★ v2.3.10 — 통독 점검에서 걸린 문장 + 코드가 잰 얇은 추구·적대 씬
                _fix_targets = [
                    (
                        _b,
                        (review_findings_for_beat(_review_now, _beat_scene_map[_b]) if _review_now else [])
                        + length_findings(_ep_beats_all[bk(selected_ep, _b)], _types_now),
                    )
                    for _b in _written
                ]
                _fix_targets = [(b, f) for b, f in _fix_targets if f]
                if _fix_targets:
                    st.caption(
                        "걸린 씬이 있는 비트만 고쳐 씁니다. 걸리지 않은 씬은 그대로 둡니다. "
                        "(통독 점검에서 걸린 문장 + 기준보다 얇은 추구·적대 씬)"
                    )
                    _fix_extra = st.text_area(
                        "고쳐 쓸 때 덧붙일 지시 (선택)",
                        height=68,
                        key=f"fix_extra_{selected_ep}",
                        placeholder="예: S#10의 총격은 지우고 플랜대로만 쓴다",
                    )
                    for _b, _fnd in _fix_targets:
                        if st.button(
                            f"🩹 Beat {_b} 고쳐 쓰기 — 걸린 문장 {len(_fnd)}건",
                            key=f"fix_btn_{selected_ep}_{_b}",
                        ):
                            _orig = _ep_beats_all[bk(selected_ep, _b)]
                            _fx_prompt = build_fix_beat_prompt(
                                _orig, _fnd, selected_ep, _b,
                                fact_ledger=latest_fact_ledger(_ep_beats_all, selected_ep, max(_written) + 1),
                                locked_block=_get_locked_block(),
                                character_block=select_character_blocks(
                                    st.session_state["inputs"].get("characters", ""), focus_text=_orig
                                ) if st.session_state["inputs"].get("characters") else "",
                                plan_section=extract_beat_plan_section(_plan_now, _b),
                                plan_head=extract_plan_head(_plan_now),
                                extra_instruction=_fix_extra or "",
                            )
                            with st.spinner(f"Beat {_b}의 걸린 씬을 고쳐 쓰고 있습니다..."):
                                _fixed = stream_response(
                                    SYSTEM_PROMPT, _fx_prompt, MAX_TOKENS_REWRITE,
                                    label=f"EP{selected_ep} Beat {_b} 고쳐 쓰기",
                                    target=["episode_beats", bk(selected_ep, _b)],
                                )
                            st.session_state["episode_beats"][bk(selected_ep, _b)] = strip_leading_dialogue_ellipsis(_fixed)
                            _exempt = st.session_state.get("expression_exemptions") or []
                            _seed_names = (st.session_state.get("season_expression_db") or {}).get("_names") or []
                            st.session_state["season_expression_db"] = rebuild_expression_db(
                                st.session_state.get("episode_beats", {}),
                                exemptions=_exempt,
                                seed_names=_seed_names,
                            )
                            st.rerun()
                elif _review_now:
                    st.caption("통독 점검에서 걸린 씬이 없습니다.")


# ══════════════════════════════════════════════
# STEP 5: 다운로드
# ══════════════════════════════════════════════

has_any_beats = len(st.session_state["episode_beats"]) > 0

if has_any_beats:
    st.markdown(
        '<div class="section-header">💾 다운로드 <span class="en">STEP 5 · EXPORT</span></div>',
        unsafe_allow_html=True,
    )

    # ★ v2.0.1 — 파일명 규칙: 각본_제목_v1.0_날짜_시간.확장자
    # 제목은 Creator Engine 입력의 title 또는 logline 첫 어구에서 추출.
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")

    # 작품 제목 추출 (안전 가드)
    def _extract_title():
        """작품 제목을 안전하게 추출. 우선순위:
        1. inputs['title'] 명시값
        2. logline 앞부분 (가제 표기 제거 후 첫 어구)
        3. fallback: '제목미정'
        """
        _inp = st.session_state.get("inputs", {}) or {}
        # 1. title 명시 입력
        _title = (_inp.get("title") or "").strip()
        if _title:
            return _sanitize_filename(_title)
        # 2. logline에서 작품명 추출 시도
        _logline = (_inp.get("logline") or "").strip()
        if _logline:
            import re as _re_t
            # "제목:", "가제:", "「제목」", "<제목>", "[제목]" 패턴
            for _pat in [
                r'「([^」]+)」', r'<([^>]+)>', r'\[([^\]]+)\]',
                r'^(?:제목|가제)\s*[:：]\s*([^\n]+?)(?:\(|$|,|\n)',
            ]:
                _m = _re_t.search(_pat, _logline)
                if _m:
                    return _sanitize_filename(_m.group(1).strip())
        # 3. fallback
        return "제목미정"

    def _sanitize_filename(s: str) -> str:
        """파일명에 쓸 수 없는 문자 제거 + 공백 정리."""
        import re as _re_s
        s = _re_s.sub(r'[\\/:*?"<>|]', '', s)
        s = _re_s.sub(r'\s+', '_', s.strip())
        # 너무 길면 자르기
        if len(s) > 30:
            s = s[:30]
        return s or "제목미정"

    _work_title = _extract_title()
    _version_tag = "v1.0"  # 추후 버전 입력 UI 추가 시 확장

    # ★ v2.0.3 — DOCX 출력 모드 선택
    _output_mode = st.radio(
        "DOCX 출력 모드",
        options=["최종 모드 (제작·연출 전달용)", "집필 모드 (작가 검토용)"],
        index=0,
        horizontal=True,
        key="docx_output_mode",
        help=(
            "최종 모드: 비트 헤더(Beat 0~7) 제거 — 시나리오 표준 양식. 제작·투자·연출 전달용.\n"
            "집필 모드: 비트 헤더 포함 — 작가가 구조 단위로 검토할 때 사용."
        ),
    )
    _include_beats = "집필 모드" in _output_mode

    # ★ v2.2.1 — 씬 번호 자동 재채번
    st.session_state.setdefault(
        "docx_auto_scene_number_input",
        st.session_state.get("docx_auto_scene_number", True),
    )
    st.session_state["docx_auto_scene_number"] = st.checkbox(
        "씬 번호 DOCX 자동 재채번",
        key="docx_auto_scene_number_input",
        help=(
            "비트는 독립 호출로 집필되므로 모델이 매긴 S# 번호가 어긋날 수 있습니다. "
            "이 옵션을 켜면 최종 문서에서 엔진이 에피소드 단위로 S#1부터 다시 채번합니다. "
            "원고 본문의 번호는 무시되고 순서만 사용됩니다."
        ),
    )

    st.markdown('<div class="cl">에피소드별</div>', unsafe_allow_html=True)
    dl_cols = st.columns(min(ne, 4))
    for idx, ep in enumerate(range(1, ne + 1)):
        ep_text = get_all_episode_text(ep)
        if ep_text:
            with dl_cols[idx % min(ne, 4)]:
                _ep_fname_base = f"각본_{_work_title}_EP{ep}_{_version_tag}_{timestamp}"
                build_txt_download(ep_text, f"{_ep_fname_base}.txt")
                build_docx_download(
                    ep_text, f"{_ep_fname_base}.docx", title=f"EPISODE {ep}",
                    include_beat_headers=_include_beats,
                )

    full_text = get_full_season_text()
    if full_text:
        st.markdown('<div class="cl" style="margin-top:1rem">시즌 전체</div>', unsafe_allow_html=True)
        col_f1, col_f2 = st.columns(2)
        _season_fname_base = f"각본_{_work_title}_{_version_tag}_{timestamp}"
        with col_f1:
            build_txt_download(full_text, f"{_season_fname_base}.txt")
        with col_f2:
            build_docx_download(
                full_text, f"{_season_fname_base}.docx",
                title=f"시즌 1 — {ne}부작 · {genre}",
                include_beat_headers=_include_beats,
            )


# ══════════════════════════════════════════════
# ★ v1.8 — 프로젝트 세션 백업 (중단 시 복구)
# ══════════════════════════════════════════════

# 백업 대상 키
# ★ v2.3.2 — _BACKUP_KEYS는 파일 위쪽(stream_response 앞)에서 정의한다.


def _export_session_backup() -> bytes:
    """현재 세션 상태를 JSON bytes로 직렬화."""
    _inputs_snap = st.session_state.get("inputs", {}) or {}
    payload = {
        "_meta": {
            "engine": "Series Engine",
            "engine_version": ENGINE_VERSION,
            "saved_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
            "project_title": (_inputs_snap.get("title") or "").strip(),  # ★ v2.0.5
            "genre": st.session_state.get("genre", ""),
            "num_episodes": st.session_state.get("num_episodes", 8),
            "season_arc_done": bool(st.session_state.get("season_arc")),
            "episodes_planned": len(st.session_state.get("episode_plans", {})),
            "beats_written": len(st.session_state.get("episode_beats", {})),
        },
        "session": {k: st.session_state.get(k) for k in _BACKUP_KEYS},
    }
    # 딕셔너리 키를 str로 변환 (JSON 호환)
    for dict_key in ["episode_plans", "episode_beats", "beat_structure_types", "episode_summaries", "ep_characters"]:
        val = payload["session"].get(dict_key, {})
        if isinstance(val, dict):
            payload["session"][dict_key] = {str(k): v for k, v in val.items()}
    return json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")


def _import_session_backup(raw_bytes: bytes) -> dict:
    """JSON bytes를 받아 세션에 복원."""
    data = json.loads(raw_bytes.decode("utf-8"))
    session_data = data.get("session", {})
    meta = data.get("_meta", {})

    # ★ v2.0.6 패치: 위젯 key로 사용되는 신규 백업 키는 직접 대입 금지.
    # STEP 2 영역에서 이미 instantiate된 text_area들이라
    # 직접 st.session_state[k] = v 하면 StreamlitAPIException 발생.
    _WIDGET_KEYS_IN_BACKUP = {"monitoring_feedback", "showrunner_notes"}

    for k in _BACKUP_KEYS:
        if k in session_data:
            v = session_data[k]
            # 딕셔너리 키를 int로 복원 (에피소드 번호)
            if k in ["episode_plans", "ep_characters"] and isinstance(v, dict):
                v = {int(kk): vv for kk, vv in v.items()}
            # 위젯 key 항목은 pending으로 우회 (아래에서 처리)
            if k in _WIDGET_KEYS_IN_BACKUP:
                continue
            st.session_state[k] = v

    # ★ v1.8 패치: 위젯 key는 이미 그려진 상태라 직접 수정 불가.
    # _pending_widget_sync에 모아두고 rerun 후 페이지 최상단에서 적용.
    pending = {}
    # 9칸 입력 영역
    inputs_restored = session_data.get("inputs", {})
    if isinstance(inputs_restored, dict):
        for ik, iv in inputs_restored.items():
            if iv:
                pending[f"input_{ik}"] = iv
    # LOCKED / OPEN 입력 영역
    locked_restored = session_data.get("locked_items", [])
    if isinstance(locked_restored, list) and locked_restored:
        pending["locked_input"] = "\n".join(locked_restored)
    open_restored = session_data.get("open_items", [])
    if isinstance(open_restored, list) and open_restored:
        pending["open_input"] = "\n".join(open_restored)

    # ★ v2.0.6 — v2.0.4 신규 위젯도 pending으로 우회 (text_area는 빈 문자열도 안전)
    for _wk in _WIDGET_KEYS_IN_BACKUP:
        if _wk in session_data:
            pending[_wk] = session_data[_wk] or ""

    # ★ v2.3.8 — 빈칸 결정 칸
    _gd = session_data.get("gap_decisions") or {}
    if isinstance(_gd, dict):
        for _gk, _gv in _gd.items():
            pending[f"gap_dec_input_{_gk}"] = _gv or ""

    if pending:
        st.session_state["_pending_widget_sync"] = pending

    # ★ v2.2.1 — 면제 문구는 위젯 key로도 쓰이므로 pending 경유로 복원한다.
    _exempt_restored = session_data.get("expression_exemptions") or []
    if isinstance(_exempt_restored, list):
        pending_now = st.session_state.get("_pending_widget_sync") or {}
        pending_now["expression_exemptions_input"] = "\n".join(_exempt_restored)
        st.session_state["_pending_widget_sync"] = pending_now

    # ★ v2.2.0 — 구버전 백업(v2.0/v2.1)의 평면 season_expression_db를
    # 층위 스키마로 승격. 문장 누적값은 보존되고 명사/골격 층은 비어서 시작한다.
    st.session_state["season_expression_db"] = migrate_expression_db(
        st.session_state.get("season_expression_db")
    )
    # 복원 직후에는 직전 검증 결과가 무의미하므로 비운다.
    st.session_state["_beat_validation"] = {}

    return meta


def _sanitize_for_filename(text: str, max_len: int = 30) -> str:
    """★ v2.0.5 — 백업 파일명용 sanitize (모듈 스코프).
    OS 호환: 위험 문자 제거, 공백→언더스코어, 길이 제한.
    """
    if not text:
        return ""
    for bad in ['/', '\\', ':', '*', '?', '"', '<', '>', '|', '\n', '\r', '\t']:
        text = text.replace(bad, "")
    text = "_".join(text.split())
    text = text.strip("._")
    return text[:max_len]


def _make_backup_filename() -> str:
    # ★ v2.0.5 — 작품 제목 우선 패턴
    inputs = st.session_state.get("inputs", {}) or {}
    title = _sanitize_for_filename((inputs.get("title") or "").strip())
    genre = _sanitize_for_filename(st.session_state.get("genre", ""), max_len=20)
    ne = st.session_state.get("num_episodes", 8)
    eps = len(st.session_state.get("episode_plans", {}))
    beats = len(st.session_state.get("episode_beats", {}))
    ts = datetime.now().strftime("%Y%m%d_%H%M")
    if title:
        return f"SeriesEngine_{title}_{genre}_{ne}ep_{eps}plans_{beats}beats_{ts}.json"
    return f"SeriesEngine_{genre}_{ne}ep_{eps}plans_{beats}beats_{ts}.json"


st.markdown("---")
with st.expander("💾 프로젝트 세션 백업 (중단 시 복구용)", expanded=False):
    st.markdown(
        '<div class="small-meta">현재 작업 중인 모든 입력칸·시즌 아크·씬 플랜·집필된 비트를 JSON으로 저장하거나 불러옵니다. '
        '비트 집필 도중 멈추거나 다음 날 이어서 작업할 때 사용하세요.</div>',
        unsafe_allow_html=True,
    )

    col_b1, col_b2 = st.columns(2)

    # ── 저장 ──
    with col_b1:
        st.markdown("**📥 백업 저장**")
        _bk_bytes = _export_session_backup()
        _bk_fname = _make_backup_filename()
        st.download_button(
            label=f"💾 JSON 다운로드",
            data=_bk_bytes,
            file_name=_bk_fname,
            mime="application/json",
            use_container_width=True,
            key="backup_download_btn",
        )
        st.caption(f"`{_bk_fname}`")

    # ── 불러오기 ──
    with col_b2:
        st.markdown("**📤 백업 불러오기**")
        backup_file = st.file_uploader(
            "백업 JSON 파일", type=["json"],
            key="backup_uploader",
            label_visibility="collapsed",
        )
        load_backup_btn = st.button(
            "📂 백업 적용 (현재 작업 덮어쓰기)",
            use_container_width=True,
            disabled=(backup_file is None),
            key="backup_load_btn",
        )

        if load_backup_btn and backup_file is not None:
            try:
                meta = _import_session_backup(backup_file.read())
                saved_ver = meta.get("engine_version", "?")
                saved_at = meta.get("saved_at", "?")
                eps_planned = meta.get("episodes_planned", "?")
                beats_written = meta.get("beats_written", "?")
                proj_title = (meta.get("project_title") or "").strip() or "(제목 없음)"  # ★ v2.0.5

                st.success(
                    f"✅ 백업 복원 완료\n\n"
                    f"**작품**: {proj_title}\n\n"
                    f"**저장 시각**: {saved_at}\n\n"
                    f"**엔진 버전**: {saved_ver}\n\n"
                    f"**씬 플랜**: {eps_planned}개 EP\n\n"
                    f"**집필 비트**: {beats_written}개"
                )
                st.rerun()
            except json.JSONDecodeError as e:
                st.error(f"JSON 파싱 실패: {e}")
            except Exception as e:
                st.error(f"복원 중 오류: {e}")


# ══════════════════════════════════════════════
# 전체 초기화
# ══════════════════════════════════════════════

st.markdown("---")
with st.expander("⚠️ 전체 초기화", expanded=False):
    st.warning("모든 진행 사항이 삭제됩니다.")
    if st.button("🗑️ 전체 초기화 실행"):
        for k, v in DEFAULTS.items():
            if isinstance(v, dict):
                st.session_state[k] = dict(v)
            else:
                st.session_state[k] = v
        # ★ v2.3.9 — 보관해 둔 세션도 지운다 (초기화 뒤 새로 고침으로 되살아나지 않게)
        _jobs.drop_session(st.session_state.pop("_sid", ""))
        try:
            if "sid" in st.query_params:
                del st.query_params["sid"]
        except Exception:
            pass
        st.rerun()

st.markdown("---")
st.caption(f"© 2026 BLUE JEANS PICTURES · Series Engine {ENGINE_VERSION}")
