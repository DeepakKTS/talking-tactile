"""The permission allowlist (INFO 7375 final project, Dec 17, 2026).

Contract: packet/plan.md, "Contract 3: the permission allowlist". One table of allowed
(caller, model id, endpoint) in app/meta/permissions.py, checked inside LiveCaller before the
budget check and before anything is sent. An unlisted call raises PermissionRefusedError and
writes one log line naming the caller, the model id and the endpoint (no key, no headers, no
body): nothing sent, no ledger line, the call cap unused. A job fails as stage_failed with the
same detail in its error message; a request gets the server's 500, whose body says only that
the request failed. Mock replay goes through the same LiveCaller, so it is refused offline too.

Each test here fails on the code at the contract commit's parent (a0fc964) and is marked
xfail(strict=True) until the implementation commit removes the mark. The tests that pass there
(every row goes ahead, every product call site sends a listed pair, one way in) come with the
implementation commit, unmarked (packet/plan.md, Contract 3). The transports are
httpx.MockTransport or the ReplayTransport, so nothing here reaches the network.
"""

import asyncio
import logging
from pathlib import Path
from typing import Any

import httpx
import pytest

from app.meta.live import Ledger, LiveCaller, WorstCase
from tests.test_budget_stop import BUDGET, RULES, Counting, caller, lines
from tests.test_live_ledger import KEY

MODELS = RULES.meta.models
SPARK, SAM, VOICE = MODELS.spark, MODELS.sam, MODELS.voice
CHAT, RESPONSES, TRANSCRIBE = "/chat/completions", "/responses", "/asr/transcribe"
CONTRACT = "contract 3 (permission allowlist) is written; the implementation is not"
REFUSED = "PermissionRefusedError"
GATE_LOG = "app.meta.permissions"  # the logger of the one refusal line
BODY_MARKER = "allowlist-test-body-7f3a"  # sent in every request body here; must never be logged

PRODUCT = {
    ("s1", SPARK, CHAT),
    ("s2", SAM, RESPONSES),
    ("fix", SAM, RESPONSES),
    ("ask", SPARK, CHAT),
    ("ask", VOICE, TRANSCRIBE),
}
DEV = {
    ("smoke", SPARK, CHAT),
    ("smoke", SAM, RESPONSES),
    ("smoke", VOICE, TRANSCRIBE),
    ("latency_spike", SPARK, CHAT),
    ("latency_spike", VOICE, TRANSCRIBE),
    ("s2_bakeoff", SPARK, CHAT),
    ("s2_bakeoff", SAM, RESPONSES),
    ("sam_diagnostic", SAM, RESPONSES),
}
WORST: dict[str, WorstCase] = {
    CHAT: {"output_tokens": 1000},
    RESPONSES: {"images": 1},
    TRANSCRIBE: {"audio_seconds": 2.0},
}


async def send(live: LiveCaller, who: str, model: str, path: str) -> Any:
    """One call of the (caller, model, endpoint) given, with the method that endpoint takes."""
    kw: dict[str, Any] = {
        "caller": who,
        "model": model,
        "describe": "allowlist test",
        "worst_case": WORST.get(path, {"output_tokens": 1000}),
    }
    if path == TRANSCRIBE:
        files = {"audio": ("q.wav", b"RIFF", "audio/wav"), "note": (None, BODY_MARKER)}
        return await live.post_multipart(path, files, **kw)
    body = {"model": model, "note": BODY_MARKER}
    if path == RESPONSES:
        return await live.post_sse(path, body, **kw)
    return await live.post_json(path, body, **kw)


def refusal_line(caplog: pytest.LogCaptureFixture, who: str, model: str, path: str) -> None:
    """Exactly one log line from the gate, naming the caller, the model id and the endpoint, and
    nothing in any captured log holds the key, an auth header or the request body."""
    gate = [r for r in caplog.records if r.name == GATE_LOG]
    assert len(gate) == 1, [r.getMessage() for r in gate]
    line = gate[0].getMessage()
    for part in (who, model, path):
        assert part in line, line
    everything = caplog.text
    for secret in (KEY, "Bearer", "Authorization", "authorization", BODY_MARKER):
        assert secret not in everything, secret


@pytest.mark.xfail(strict=True, reason=CONTRACT)
def test_the_table_is_the_product_calls_and_the_four_dev_tools() -> None:
    from app.meta import permissions  # noqa: PLC0415

    assert permissions.allowed(MODELS) == PRODUCT | DEV
    kinds = {(row.caller, row.kind) for row in permissions.ALLOWED}
    assert {c for c, k in kinds if k == "dev"} == {
        "smoke",
        "latency_spike",
        "s2_bakeoff",
        "sam_diagnostic",
    }
    assert {c for c, k in kinds if k == "product"} == {"s1", "s2", "fix", "ask"}


UNLISTED = {
    "unknown caller": ("stranger", SPARK, CHAT),
    "wrong model": ("s1", SAM, CHAT),
    "wrong endpoint": ("s1", SPARK, RESPONSES),
    "contributor id": ("s1", f"{SPARK}-contributor", CHAT),
}


@pytest.mark.xfail(strict=True, reason=CONTRACT)
@pytest.mark.parametrize("kind", list(UNLISTED))
def test_an_unlisted_call_is_refused_before_anything_else(
    tmp_path: Path, caplog: pytest.LogCaptureFixture, kind: str
) -> None:
    """Refused before the budget check: with no budget left, the refusal is still the
    allowlist's, not the budget's. One log line, nothing sent, no ledger line, the call cap
    unused, nothing held."""
    caplog.set_level(logging.INFO)
    handler = Counting()
    live = caller(tmp_path, handler, spent=BUDGET)
    with pytest.raises(Exception) as err:
        asyncio.run(send(live, *UNLISTED[kind]))
    assert type(err.value).__name__ == REFUSED, repr(err.value)
    for part in UNLISTED[kind]:
        assert part in str(err.value)
    refusal_line(caplog, *UNLISTED[kind])
    assert handler.sent == 0
    assert lines(tmp_path) == []
    assert live.calls == 0
    assert live.meter.held_usd == 0


@pytest.mark.xfail(strict=True, reason=CONTRACT)
def test_ask_with_sam_is_refused(tmp_path: Path, caplog: pytest.LogCaptureFixture) -> None:
    """Deepak's Phase 2 decision: the question path may not call SAM."""
    caplog.set_level(logging.INFO)
    handler = Counting()
    live = caller(tmp_path, handler, spent=0.0)
    with pytest.raises(Exception) as err:
        asyncio.run(send(live, "ask", SAM, RESPONSES))
    assert type(err.value).__name__ == REFUSED, repr(err.value)
    refusal_line(caplog, "ask", SAM, RESPONSES)
    assert handler.sent == 0
    assert lines(tmp_path) == []


@pytest.mark.xfail(strict=True, reason=CONTRACT)
def test_a_refused_pair_is_refused_in_mock_replay_too(caplog: pytest.LogCaptureFixture) -> None:
    """Mock mode replays through a LiveCaller on a ReplayTransport, so the table applies
    offline: ask with SAM on the heart's replay is refused before the transport is asked."""
    from app.meta.mock import MockMetaClient  # noqa: PLC0415

    caplog.set_level(logging.INFO)

    heart = "913ba16a635188097dbb235741e05e376d23cca17bdb1789aec79a1497a67ada"
    replay = MockMetaClient(RULES.meta)._replay(heart)
    assert replay is not None
    with pytest.raises(Exception) as err:
        asyncio.run(send(replay._caller, "ask", SAM, RESPONSES))
    assert type(err.value).__name__ == REFUSED, repr(err.value)
    assert replay._caller.calls == 0
    refusal_line(caplog, "ask", SAM, RESPONSES)


@pytest.mark.xfail(strict=True, reason=CONTRACT)
def test_a_refused_call_fails_its_job_as_stage_failed_with_the_detail(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    """A refusal is a code error, so a job fails as stage_failed (not a Meta error code), and
    the job's error message carries the caller, the model id and the endpoint."""
    from app.meta.cache_check import make_runner  # noqa: PLC0415
    from app.meta.live_client import LiveMetaClient  # noqa: PLC0415
    from app.meta.smoke import HEART  # noqa: PLC0415
    from app.pipeline.jobs import JobOptions  # noqa: PLC0415

    class Rogue(LiveMetaClient):
        """S1 sent under a caller name the table does not hold."""

        def for_job(self) -> "Rogue":
            return self

        async def understand(self, *args: Any, **kw: Any) -> Any:
            await send(self._caller, "stranger", SPARK, CHAT)
            raise AssertionError("the unlisted call was sent")

    caplog.set_level(logging.INFO)
    handler = Counting()
    ledger = Ledger(tmp_path / "ledger.jsonl")
    live = caller(tmp_path, handler, spent=0.0)
    runner = make_runner(tmp_path, Rogue(RULES.meta, lambda: live), ledger)
    job = runner.submit(HEART.read_bytes(), 0, JobOptions())
    done = asyncio.run(runner.run(job.id))
    assert (done.status, done.stage, done.error_code) == ("failed", "s1", "stage_failed")
    for part in ("stranger", SPARK, CHAT):
        assert part in (done.error_message or ""), done.error_message
    assert handler.sent == 0
    assert lines(tmp_path) == []
    refusal_line(caplog, "stranger", SPARK, CHAT)


@pytest.mark.xfail(strict=True, reason=CONTRACT)
def test_a_refused_call_in_a_request_is_a_plain_500(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    """A request gets the server's 500. Its body says only that the request failed: no caller,
    no model id, no endpoint. The detail is in the one log line."""
    from app.main import create_app  # noqa: PLC0415
    from app.meta.mock import MockMetaClient  # noqa: PLC0415
    from tests.test_ask import FID, FakeClient, asker  # noqa: PLC0415

    handler = Counting()
    live = caller(tmp_path, handler, spent=0.0)

    class Rogue(FakeClient):
        """An answer sent to SAM, which the question path may not call."""

        async def answer(self, *args: Any) -> dict[str, Any]:
            await send(live, "ask", SAM, RESPONSES)
            raise AssertionError("the unlisted call was sent")

    async def body() -> httpx.Response:
        app = create_app(data_dir=tmp_path / "app", client=MockMetaClient(RULES.meta))
        app.state.figure_service().asker = lambda: asker(Rogue({}))
        transport = httpx.ASGITransport(app=app, raise_app_exceptions=False)
        async with httpx.AsyncClient(transport=transport, base_url="http://t") as http:
            return await http.post("/api/ask", json={"figure_id": FID, "question": "What is this?"})

    caplog.set_level(logging.INFO)
    r = asyncio.run(body())
    assert r.status_code == 500, r.text
    assert r.json() == {
        "error": {"code": "internal", "message": "Something went wrong.", "retryable": True}
    }
    for part in ('"ask"', SAM, RESPONSES, "sam", "responses"):
        assert part not in r.text, part
    assert handler.sent == 0
    refusal_line(caplog, "ask", SAM, RESPONSES)
