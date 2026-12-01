"""Redundant claims of the main answer (answer_generation.redundant_claims): a claim that repeats
another on the same provisions is dropped, its issues and direct-answer links move to the claim
that stays, and nothing else is touched. MockLLM and saved runs only; no model call."""

import dataclasses
import json

import pytest

import src.answer_benchmark_run as run
from src.answer_generation import (
    DIRECT_SHOWN,
    TASK,
    ComparableClaim,
    DirectAnswer,
    Outcome,
    Quote,
    RejectedClaim,
    generate_answer,
    redundant_claims,
)
from src.claim_repair import TASK as REPAIR_TASK
from src.llm import MockLLM
from src.models import VerificationStatus
from src.support_verification import TASK as VERIFY_TASK
from tests.test_answer_generation import (
    EVIDENCE,
    INFORM,
    Q1,
    Q2,
    Q3,
    QUESTION,
    analysis,
    claim,
    reply,
)
from tests.test_support_verification import WIDE, rewrites, verdicts

S = VerificationStatus
RULE = "Il titolare comunica la violazione all'interessato senza ingiustificato ritardo."
NO = "No: il titolare comunica la violazione solo se il rischio è elevato."


def made(cid, text, *quotes, kind="source_statement", provision="act/33", label="33"):
    return ComparableClaim(cid, kind, text, tuple((provision, label, q) for q in quotes))


def ask(*claims, verify, repair=None, direct=None, question_type="open"):
    script = {TASK: [reply(*claims, direct=direct)], VERIFY_TASK: list(verify)}
    if repair is not None:
        script[REPAIR_TASK] = [repair]
    typed = dataclasses.replace(analysis(), question_type=question_type)
    return generate_answer(QUESTION, typed, EVIDENCE, MockLLM(script), verify_support=True)


def widened(**extra):
    """A source statement on Q3 and an inference on the same words, which the repair pass widens:
    the kind of pair seen in the live answer of 2026-12-01."""
    return ask(claim(RULE, ("E2", Q3), issues=("I1",)),
               {**INFORM, "kind": "inference"},
               verify=[verdicts(C1="supported", C2="partially_supported"),
                       verdicts(C2="supported")],
               repair=rewrites(C2=[(INFORM["text"], [1], {1: WIDE})]), **extra)


# --- In the pipeline -----------------------------------------------------------------------------


def test_a_widened_claim_stays_and_the_claim_it_repeats_is_dropped():
    result = widened()
    [kept] = result.claims
    assert (kept.claim_id, kept.text, kept.verification) == ("C2", INFORM["text"], S.SUPPORTED)
    assert kept.quotes == (Quote("E2", WIDE, widened_from=Q3),)  # no new evidence, no new mark
    assert kept.issue_ids == ("I2", "I1")  # the dropped claim's issue moved: both are covered
    assert result.outcome == Outcome.ANSWER
    assert result.rejected_claims == (RejectedClaim(
        ("I1",), "source_statement", RULE, (Quote("E2", Q3),), ("redundant_with:C2",)),)
    assert "redundant_claim_dropped: C1 (kept C2)" in result.warnings
    assert [ref.evidence_id for ref in result.citations] == ["E2"]


def test_two_unrelated_claims_on_the_same_provision_both_stay():
    result = ask(claim("Il titolare notifica la violazione al Garante.", ("E1", Q1)),
                 claim("Il termine è di settantadue ore, ove possibile.",
                       ("E1", "ove possibile, " + Q2), issues=("I2",)),
                 verify=[verdicts(C1="supported", C2="supported")])
    assert [c.claim_id for c in result.claims] == ["C1", "C2"] and not result.rejected_claims


def test_a_direct_answer_resting_on_the_dropped_claim_moves_to_the_kept_one():
    result = widened(question_type="yes_no", direct={"value": "no", "text": NO, "claims": [1]})
    assert result.direct_answer == DirectAnswer("no", NO, ("C2",), DIRECT_SHOWN)
    assert result.outcome == Outcome.ANSWER
    both = widened(question_type="yes_no", direct={"value": "no", "text": NO, "claims": [1, 2]})
    assert both.direct_answer.claim_ids == ("C2",)  # named once


def test_a_claim_held_apart_is_not_compared():
    result = ask(claim(RULE, ("E2", Q3), issues=("I1",)), {**INFORM, "kind": "inference"},
                 verify=[verdicts(C1="supported", C2="partially_supported")],
                 repair=rewrites(C2=[]))
    assert [(c.claim_id, c.verification) for c in result.claims] == [
        ("C1", S.SUPPORTED), ("C2", S.PARTIALLY_SUPPORTED)]


# --- The rule ------------------------------------------------------------------------------------

SHORT = "entro 72 ore dal momento in cui ne è venuto a conoscenza"
LONG = "senza ingiustificato ritardo e, ove possibile, " + SHORT


@pytest.mark.parametrize("dropped, kept", [
    # The same words, quoted in part, with the reference written differently.
    ("Il titolare notifica la violazione entro 72 ore (art. 33, par. 1).",
     "Il titolare notifica la violazione, ove possibile, entro 72 ore."),
    ("Il titolare notifica la violazione entro 72 ore.",
     "Secondo l'articolo 33 il titolare notifica la violazione entro 72 ore, se possibile."),
])
def test_a_repetition_is_dropped_into_the_more_complete_claim(dropped, kept):
    assert redundant_claims([made("C1", dropped, SHORT), made("C2", kept, LONG)]) == {"C1": "C2"}
    assert redundant_claims([made("C2", kept, LONG), made("C1", dropped, SHORT)]) == {"C1": "C2"}


@pytest.mark.parametrize("text", [
    "Il titolare notifica la violazione entro 72 ore, non entro 96.",  # a number, a negation
    "Il titolare notifica la violazione soltanto entro 72 ore.",  # a limiter
    "Il responsabile informa il titolare della violazione appena ne viene a conoscenza.",
])
def test_the_same_quotation_with_another_statement_is_kept(text):
    other = made("C1", "Il titolare notifica la violazione, ove possibile, entro 72 ore.", LONG)
    assert redundant_claims([other, made("C2", text, SHORT, kind="inference")]) == {}


def test_claims_on_different_provisions_are_never_merged():
    text = "Il titolare notifica la violazione entro 72 ore."
    other = made("C2", text, LONG, provision="act/34", label="34")
    assert redundant_claims([made("C1", text, SHORT), other]) == {}
    # One provision in common is not enough: both must cite exactly the same ones.
    two = ComparableClaim("C3", "source_statement", text,
                          (("act/33", "33", LONG), ("act/34", "34", LONG)))
    assert redundant_claims([made("C1", text, SHORT), two]) == {}


def test_a_longer_text_on_a_narrower_quotation_is_kept():
    wide = made("C1", "Il titolare notifica la violazione entro 72 ore.", LONG)
    narrow = made("C2", "Il titolare notifica la violazione entro 72 ore e conserva la relativa "
                        "documentazione completa per ogni verifica.", SHORT)
    assert redundant_claims([wide, narrow]) == {}


def test_of_two_claims_redundant_with_each_other_the_source_statement_stays():
    text = "Il titolare notifica la violazione entro 72 ore."
    assert redundant_claims([made("C1", text, SHORT, kind="inference"),
                             made("C2", text, SHORT)]) == {"C1": "C2"}
    assert redundant_claims([made("C1", text, SHORT), made("C2", text, SHORT)]) == {"C2": "C1"}


def test_claims_are_dropped_only_into_one_that_stays():
    text = "Il titolare notifica la violazione, ove possibile, entro 72 ore"
    three = [made("C1", text + ".", SHORT), made("C2", text + ".", LONG),
             made("C3", text + " dalla conoscenza.", "notifica la violazione " + LONG)]
    moved = redundant_claims(three)
    assert moved == {"C1": "C3", "C2": "C3"} and not set(moved.values()) & set(moved)


# --- Saved runs ----------------------------------------------------------------------------------


def saved(run_id, qid):
    path = run.RUNS_DIR / run_id / f"{qid}.json"
    return json.loads(path.read_text(encoding="utf-8"))["result"]


def moves(run_id, qid):
    before, after = saved(run_id, qid), run.rescore_result(saved(run_id, qid))
    new = [w for w in after["warnings"] if w not in before["warnings"]]
    return [w.removeprefix("redundant_claim_dropped: ") for w in new]


@pytest.mark.parametrize("run_id, qid, dropped", [
    ("2026-11-26-direct-answer", "a04", ["C4.1 (kept C1)", "C4.2 (kept C3)"]),
    ("2026-11-26-direct-answer", "a08", ["C10.1 (kept C1)"]),
    ("2026-11-26-repair-v2", "a10", ["C1 (kept C5.1)"]),  # into the widened claim
    # The same quotations, but another statement: dropping it would lose content.
    ("2026-11-17-final", "a08", []),  # "processing without consent can therefore be lawful"
    ("2026-11-17-research-t9", "a12", []),  # "non di 96 ore"
    ("2026-11-26-repair-v2", "a16", []),  # the right to erasure; the controller's duty
])
def test_what_the_rule_drops_from_saved_answers(run_id, qid, dropped):
    assert moves(run_id, qid) == dropped


def test_rescoring_moves_the_links_and_keeps_everything_else():
    before = saved("2026-11-26-direct-answer", "a08")
    after = run.rescore_result(before)
    assert "C10.1" in before["direct_answer"]["claim_ids"]
    assert after["direct_answer"]["claim_ids"] == ["C1", "C2", "C3", "C4", "C10.2"]
    kept = {c["claim_id"]: c for c in after["claims"]}
    assert all(kept[c["claim_id"]]["quotes"] == c["quotes"]
               and kept[c["claim_id"]]["text"] == c["text"]
               for c in before["claims"] if c["claim_id"] in kept)
    assert after["citations"] == before["citations"] and after["outcome"] == before["outcome"]
    assert run.rescore_result(after) == after  # nothing more to drop
