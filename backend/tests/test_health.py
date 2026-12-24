import pytest
from fastapi.testclient import TestClient

from specquote.main import app

client = TestClient(app)


def test_liveness() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.integration
def test_readiness_reports_pgvector() -> None:
    response = client.get("/health/ready")

    assert response.status_code == 200
    assert response.json()["pgvector"]
