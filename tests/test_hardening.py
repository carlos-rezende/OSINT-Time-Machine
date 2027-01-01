"""Regressão: validação de domínio e limite do store de jobs."""
import pytest
from fastapi import HTTPException

from app.api.routes import _validate_domain
from app import jobs


def test_valid_domain_normalized():
    assert _validate_domain("  Example.COM ") == "example.com"


@pytest.mark.parametrize("bad", ["", "semponto", "a b.com", "x/../y.com", "ex.com/p", "-bad.com"])
def test_invalid_domain_rejected(bad):
    with pytest.raises(HTTPException):
        _validate_domain(bad)


def test_job_store_is_bounded(monkeypatch):
    monkeypatch.setattr(jobs, "MAX_JOBS", 5)
    jobs._jobs.clear()
    ids = [jobs.create_job(f"d{i}.com") for i in range(8)]
    assert len(jobs._jobs) <= 5
    # os últimos criados permanecem; os primeiros foram descartados
    assert ids[-1] in jobs._jobs
    assert ids[0] not in jobs._jobs
