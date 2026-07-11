from app.extensions import db
from app.models.base import BaseModel


class Item(BaseModel):
    __tablename__ = "items"

    nome = db.Column(db.String(120), nullable=False)
    descricao = db.Column(db.String(255))
    quantidade = db.Column(db.Integer, nullable=False, default=0)
    preco = db.Column(db.Numeric(10, 2), nullable=False, default=0)
