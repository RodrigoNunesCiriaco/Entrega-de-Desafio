from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import engine, Base, get_db
from . import schemas, services

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Mundo Invest - Client Management API")

@app.post("/clientes", response_model=schemas.ClienteResponse, status_code=201)
def criar_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    return services.BusinessService.criar_cliente(db, cliente)

@app.post("/webhooks/pipefy/card-updated", status_code=200)
def webhook_pipefy_card_updated(webhook_data: schemas.PipefyWebhookInput, db: Session = Depends(get_db)):
    return services.BusinessService.processar_webhook_pipefy(db, webhook_data)
