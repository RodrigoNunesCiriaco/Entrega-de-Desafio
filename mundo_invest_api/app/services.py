from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from . import models, schemas
from .pipefy_client import PipefyClient

class BusinessService:
    @staticmethod
    def criar_cliente(db: Session, cliente_data: schemas.ClienteCreate):
        email_normalizado = cliente_data.cliente_email.lower().strip()
        
        db_cliente = db.query(models.Cliente).filter(models.Cliente.email == email_normalizado).first()
        if db_cliente:
            raise HTTPException(status_code=400, detail="E-mail já cadastrado.")
            
        novo_cliente = models.Cliente(
            nome=cliente_data.cliente_nome,
            email=email_normalizado,
            tipo_solicitacao=cliente_data.tipo_solicitacao,
            valor_patrimonio=cliente_data.valor_patrimonio,
            status="Aguardando Análise"
        )
        db.add(novo_cliente)
        db.commit()
        db.refresh(novo_cliente)
        
        mutation_payload = PipefyClient.generate_create_card_mutation(
            nome=novo_cliente.nome, email=novo_cliente.email, patrimonio=novo_cliente.valor_patrimonio
        )
        PipefyClient.simulate_send_to_pipefy(mutation_payload, "createCard")
        return novo_cliente

    @staticmethod
    def processar_webhook_pipefy(db: Session, webhook_data: schemas.PipefyWebhookInput):
        # 1. Trava contra duplicidade (Idempotência)
        evento_existente = db.query(models.WebhookEvent).filter(models.WebhookEvent.event_id == webhook_data.event_id).first()
        if evento_existente:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Evento já processado (Duplicidade detectada).")
            
        # 2. Busca o cliente pelo e-mail enviado pelo Pipefy
        email_busca = webhook_data.cliente_email.lower().strip()
        cliente = db.query(models.Cliente).filter(models.Cliente.email == email_busca).first()
        if not cliente:
            raise HTTPException(status_code=404, detail="Cliente não encontrado para o e-mail informado.")
            
        # 3. Regra de negócio: Patrimônio igual ou maior que 200 mil é prioridade ALTA
        if cliente.valor_patrimonio >= 200000:
            prioridade_calculada = "prioridade_alta"
        else:
            prioridade_calculada = "prioridade_normal"
            
        # 4. Simula o envio de atualização de volta para o Pipefy
        update_payload = PipefyClient.generate_update_card_field_mutation(card_id=webhook_data.card_id, prioridade=prioridade_calculada)
        PipefyClient.simulate_send_to_pipefy(update_payload, "updateCardField")
        
        # 5. Atualiza o status do cliente no banco local da API
        cliente.status = "Processado"
        cliente.prioridade = prioridade_calculada
        
        novo_evento = models.WebhookEvent(event_id=webhook_data.event_id, card_id=webhook_data.card_id)
        db.add(novo_evento)
        db.commit()
        db.refresh(cliente)
        
        # Retorna o resultado final estruturado para o Swagger
        return {
            "message": "Webhook processado com sucesso.",
            "cliente": {
                "id": cliente.id,
                "nome": cliente.nome,
                "email": cliente.email,
                "status": cliente.status,
                "prioridade": cliente.prioridade
            }
        }