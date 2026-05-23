import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function", autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)

def test_criar_cliente_valido():
    payload = {"cliente_nome": "João Silva", "cliente_email": "joao.silva@example.com", "tipo_solicitacao": "Atualização cadastral", "valor_patrimonio": 250000}
    response = client.post("/clientes", json=payload)
    assert response.status_code == 201
    assert response.json()["nome"] == "João Silva"

def test_webhook_prioridade_alta():
    client.post("/clientes", json={"cliente_nome": "Rich User", "cliente_email": "rich@example.com", "tipo_solicitacao": "Investimento", "valor_patrimonio": 200000})
    response = client.post("/webhooks/pipefy/card-updated", json={"event_id": "evt_001", "card_id": "456", "cliente_email": "rich@example.com", "timestamp": "2026-05-18T12:00:00Z"})
    assert response.status_code == 200
    assert response.json()["cliente"]["prioridade"] == "prioridade_alta"

def test_webhook_idempotencia_duplicada():
    client.post("/clientes", json={"cliente_nome": "Clone", "cliente_email": "clone@example.com", "tipo_solicitacao": "Investimento", "valor_patrimonio": 100000})
    payload = {"event_id": "evt_unique", "card_id": "999", "cliente_email": "clone@example.com", "timestamp": "2026-05-18T12:00:00Z"}
    assert client.post("/webhooks/pipefy/card-updated", json=payload).status_code == 200
    assert client.post("/webhooks/pipefy/card-updated", json=payload).status_code == 409
