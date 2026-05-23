from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class ClienteCreate(BaseModel):
    cliente_nome: str = Field(..., min_length=2)
    cliente_email: EmailStr
    tipo_solicitacao: str
    valor_patrimonio: float = Field(..., ge=0)

class ClienteResponse(BaseModel):
    id: int
    nome: str
    email: str
    status: str
    prioridade: Optional[str] = None

    class Config:
        from_attributes = True

class PipefyWebhookInput(BaseModel):
    event_id: str
    card_id: str
    cliente_email: EmailStr
    timestamp: datetime
