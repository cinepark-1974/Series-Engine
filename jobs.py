# ─────────────────────────────────────────────────────────────
# BLUE JEANS SERIES ENGINE — jobs.py
# ★ v2.3.2 — 생성 작업 서버 측 실행기
#
# 원인: Streamlit은 브라우저 연결이 끊기거나 화면이 새로 고쳐지면 실행 중이던
#       스크립트를 버린다. 시즌 아크처럼 10분 넘게 걸리는 생성은 그 사이에
#       세션이 초기화되어, 비용만 쓰고 결과를 잃었다 (2026-12-02 실측 2회).
# 해결: API 호출을 화면과 분리된 스레드에서 끝까지 돌린다. 화면은 진행 상황을
#       들여다보기만 한다. 화면이 끊겨도 작업은 계속되고, 주소의 ?job=ID로
#       다시 붙으면 결과와 그때의 작업 상태(스냅샷)를 되찾는다.
#
# 이 모듈은 Streamlit을 쓰지 않는다. 프로세스가 살아 있는 동안 JOBS가 유지된다.
# ─────────────────────────────────────────────────────────────
import threading
import time
import uuid
from datetime import datetime

MODULE_BUILD = "v2.3.20"   # main.py가 이전 모듈이 남아 있는지 확인하는 값
JOBS = {}

MAX_CONTINUATIONS = 4   # 출력 한도에서 끊겼을 때 이어쓰기 최대 횟수
MAX_RETRIES = 2         # 연결 끊김·과부하 재시도 최대 횟수
RETRYABLE_STATUS = {408, 409, 429, 500, 502, 503, 504, 529}
# ★ v2.3.5 — 5.x 계열 모델은 추론(thinking)이 항상 켜져 있고, 추론 토큰도 max_tokens에 포함된다.
#   (platform.claude.com Opus 5.5 migration guide, 2026-12-03 확인. 추론은 끌 수 없다.)
#   실측: opus-5-5에 max_tokens 16,000을 주자 추론이 한도를 다 써서 본문이 0자였다.
#   본문 한도 위에 추론 몫을 따로 얹는다.
THINKING_HEADROOM = 32000
MAX_TOKENS_CEILING = 64000
MAX_EMPTY_RETRIES = 2   # 추론만 하고 본문 없이 한도에 걸렸을 때 한도를 올려 재시도하는 횟수


def always_thinks(model: str) -> bool:
    """추론이 항상 켜져 있는 모델인지 (모델 ID의 세대 숫자로 판별: claude-<계열>-5-x)."""
    parts = (model or "").split("-")
    return len(parts) >= 3 and parts[0] == "claude" and parts[2].isdigit() and int(parts[2]) >= 5


# ★ v2.3.10 — Opus 5 계열은 최대 출력이 128K다. 설계 호출에서 추론만으로 48K·64K를
#   다 쓰고 본문 없이 끝나 두 번 다시 호출한 일이 있었다 (EP1 씬 플랜 한 번에 입력 29만·출력 20만 토큰).
#   처음부터 넉넉히 주어 헛도는 호출을 없앤다. 다른 5.x 모델은 기존 한도를 유지한다.
OPUS5_HEADROOM = 80000
OPUS5_CEILING = 120000


def _is_opus5(model: str) -> bool:
    return (model or "").startswith("claude-opus-5")


def ceiling_for(model: str) -> int:
    return OPUS5_CEILING if _is_opus5(model) else MAX_TOKENS_CEILING


def effective_max_tokens(model: str, max_tokens: int) -> int:
    if always_thinks(model):
        if _is_opus5(model):
            return min(max_tokens + OPUS5_HEADROOM, OPUS5_CEILING)
        return min(max_tokens + THINKING_HEADROOM, MAX_TOKENS_CEILING)
    return max_tokens


CONTINUE_INSTRUCTION = (
    "직전 출력이 분량 한도에서 끊겼다. 끊긴 지점 바로 다음 글자부터 이어서 쓴다. "
    "이미 쓴 내용을 반복하지 않는다. 인사말·설명·머리말 없이 본문만 쓴다. "
    "남은 항목을 끝까지 완성한다."
)


def is_retryable_error(exc: BaseException) -> bool:
    """연결 끊김·시간 초과·과부하처럼 다시 시도하면 되는 오류인지 판별."""
    try:
        import anthropic
        if isinstance(exc, (anthropic.APIConnectionError, anthropic.APITimeoutError)):
            return True
        if isinstance(exc, anthropic.APIStatusError):
            return getattr(exc, "status_code", 0) in RETRYABLE_STATUS
    except Exception:
        pass
    # 스트리밍 도중 끊기면 HTTP 라이브러리 예외가 그대로 올라온다.
    # SDK 버전에 따라 httpx / httpx2 / httpcore 중 하나다.
    return type(exc).__module__.split(".")[0].startswith(("httpx", "httpcore"))


def join_continuation(prev: str, nxt: str) -> str:
    """이어쓰기 결과를 붙인다. 모델이 끊긴 지점 앞부분을 다시 쓴 경우 겹친 만큼 덜어낸다."""
    if not prev:
        return nxt
    if not nxt:
        return prev
    max_k = min(200, len(prev), len(nxt))
    for k in range(max_k, 7, -1):
        if prev.endswith(nxt[:k]):
            return prev + nxt[k:]
    return prev + nxt


def purge_old(max_age_sec: int = 6 * 3600):
    """오래된 작업을 지운다 (찾아가지 않은 결과가 메모리에 쌓이지 않도록)."""
    now = time.time()
    for jid in [j for j, v in list(JOBS.items()) if now - v.get("started", now) > max_age_sec]:
        JOBS.pop(jid, None)
    for sid in [s for s, v in list(SESSIONS.items()) if now - v.get("at", now) > SESSION_KEEP_SEC]:
        SESSIONS.pop(sid, None)


# ★ v2.3.9 — 세션 보관. 새로 고침으로 세션이 새로 생겨도 주소의 ?sid=ID로 작업을 되찾는다.
#   (서버 메모리에만 둔다. 앱이 재배포·재시작되면 사라지므로 JSON 백업을 대신하지는 않는다.)
SESSIONS = {}
# ★ v2.3.13 — 자동 연속 집필 작업 (화면과 상관없이 서버에서 회차를 이어 쓴다)
AUTORUNS = {}
SESSION_KEEP_SEC = 12 * 3600
SESSION_MAX = 40


def save_session(sid: str, snapshot: dict):
    if not sid:
        return
    SESSIONS[sid] = {"at": time.time(), "snapshot": snapshot}
    if len(SESSIONS) > SESSION_MAX:
        oldest = sorted(SESSIONS.items(), key=lambda kv: kv[1].get("at", 0))[: len(SESSIONS) - SESSION_MAX]
        for k, _ in oldest:
            SESSIONS.pop(k, None)


def load_session(sid: str):
    item = SESSIONS.get(sid) if sid else None
    return item.get("snapshot") if item else None


def drop_session(sid: str):
    SESSIONS.pop(sid, None)


CACHE_BREAK = "<<<CACHE_BREAK>>>"


def user_content(prompt: str):
    """★ v2.3.11 — 경계 표시가 있으면 그 앞을 캐시 블록으로 보낸다 (1시간 보관).
    비트 사이에 작가가 원고를 읽는 시간이 5분을 넘기 쉬워서 1시간으로 둔다."""
    if CACHE_BREAK not in (prompt or ""):
        return prompt
    pre, post = prompt.split(CACHE_BREAK, 1)
    return [
        {"type": "text", "text": pre, "cache_control": {"type": "ephemeral", "ttl": "1h"}},
        {"type": "text", "text": post},
    ]


def _continuation_messages(prompt: str, full: str) -> list:
    return [
        {"role": "user", "content": user_content(prompt)},
        {"role": "assistant", "content": full},
        {"role": "user", "content": CONTINUE_INSTRUCTION},
    ]


def _run(client, job: dict, system: str, prompt: str, max_tokens: int, model: str):
    full = job["text"]
    messages = _continuation_messages(prompt, full) if full else [{"role": "user", "content": user_content(prompt)}]
    continuations = 0
    retries = 0
    empty_retries = 0
    max_tokens = effective_max_tokens(model, max_tokens)
    try:
        while True:
            chunk = []
            stop_reason = ""
            try:
                with client.messages.stream(
                    model=model, max_tokens=max_tokens, system=system, messages=messages,
                ) as stream:
                    for text in stream.text_stream:
                        chunk.append(text)
                        job["text"] = full + "".join(chunk)
                    final = stream.get_final_message()
                stop_reason = getattr(final, "stop_reason", "") or ""
                usage = getattr(final, "usage", None)
                if usage is not None:
                    job["in"] += getattr(usage, "input_tokens", 0) or 0
                    job["out"] += getattr(usage, "output_tokens", 0) or 0
                    job["cw"] = job.get("cw", 0) + (getattr(usage, "cache_creation_input_tokens", 0) or 0)
                    job["cr"] = job.get("cr", 0) + (getattr(usage, "cache_read_input_tokens", 0) or 0)
            except Exception as exc:
                if not is_retryable_error(exc):
                    raise
                part = "".join(chunk)
                retries += 1
                if len(part) >= 300:
                    full = join_continuation(full, part)
                    job["text"] = full
                if retries > MAX_RETRIES:
                    if full:
                        job["stop"] = "connection_error"
                        break
                    raise
                time.sleep(2 * retries)
                if full:
                    messages = _continuation_messages(prompt, full)
                continue

            full = join_continuation(full, "".join(chunk))
            job["text"] = full
            job["stop"] = stop_reason
            if stop_reason == "max_tokens" and not full.strip() and empty_retries < MAX_EMPTY_RETRIES:
                # 본문 없이 한도에 걸렸다 = 추론이 한도를 다 썼다. 한도를 올려 다시 한다.
                empty_retries += 1
                max_tokens = min(max_tokens * 2, ceiling_for(model))
                continue
            if stop_reason == "max_tokens" and continuations < MAX_CONTINUATIONS and full:
                continuations += 1
                job["cont"] = continuations
                messages = _continuation_messages(prompt, full)
                continue
            break
    except BaseException as exc:  # 스레드 안의 모든 실패를 작업에 기록한다
        job["error"] = "%s: %s" % (type(exc).__name__, exc)
        if not job.get("stop"):
            job["stop"] = "error"
    finally:
        job["finished"] = time.time()
        job["done"] = True


def start_job(client, system: str, prompt: str, max_tokens: int, model: str,
              label: str = "", target=None, snapshot=None, resume_text: str = "") -> dict:
    """생성 작업을 백그라운드 스레드로 시작하고 작업 객체를 돌려준다."""
    job = {
        "id": uuid.uuid4().hex,
        "label": label,
        "target": list(target) if target else None,
        "snapshot": snapshot,
        "model": model,
        "text": resume_text or "",
        "done": False,
        "error": "",
        "stop": "",
        "cont": 0,
        "in": 0,
        "out": 0,
        "started": time.time(),
        "at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
    }
    JOBS[job["id"]] = job
    thread = threading.Thread(
        target=_run, args=(client, job, system, prompt, max_tokens, model), daemon=True,
    )
    thread.start()
    return job
