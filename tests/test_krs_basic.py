import pytest

from app.krs_manager import KRSStatus, transition_status, InvalidTransition


def test_transition_valid():
    assert transition_status(KRSStatus.DRAFT, "submit") == KRSStatus.SUBMITTED
    assert transition_status(KRSStatus.SUBMITTED, "approve") == KRSStatus.APPROVED
    assert transition_status(KRSStatus.SUBMITTED, "reject") == KRSStatus.REVISION
    assert transition_status(KRSStatus.REVISION, "resubmit") == KRSStatus.SUBMITTED


def test_transition_invalid():
    with pytest.raises(InvalidTransition):
        transition_status(KRSStatus.DRAFT, "approve")

    with pytest.raises(InvalidTransition):
        transition_status(KRSStatus.APPROVED, "submit")
