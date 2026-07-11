from app.extensions import db
from app.models.item import Item


def listar_items():
    return Item.query.all()


def obter_item(item_id):
    return Item.query.get(item_id)


def criar_item(item):
    db.session.add(item)
    db.session.commit()
    return item


def atualizar_item(item, dados):
    for chave, valor in dados.items():
        setattr(item, chave, valor)
    db.session.commit()
    return item


def remover_item(item):
    db.session.delete(item)
    db.session.commit()
