from flask import request, jsonify

from app.api.v1 import api_v1_bp
from app.schemas.item import item_schema, items_schema
from app.services import item_service


@api_v1_bp.get("/items")
def listar_items():
    items = item_service.listar_items()
    return jsonify(items_schema.dump(items))


@api_v1_bp.get("/items/<int:item_id>")
def obter_item(item_id):
    item = item_service.obter_item(item_id)
    if item is None:
        return jsonify({"erro": "Item não encontrado"}), 404
    return jsonify(item_schema.dump(item))


@api_v1_bp.post("/items")
def criar_item():
    novo_item = item_schema.load(request.get_json() or {})
    item = item_service.criar_item(novo_item)
    return jsonify(item_schema.dump(item)), 201


@api_v1_bp.put("/items/<int:item_id>")
def atualizar_item(item_id):
    item = item_service.obter_item(item_id)
    if item is None:
        return jsonify({"erro": "Item não encontrado"}), 404
    dados = request.get_json() or {}
    item = item_service.atualizar_item(item, dados)
    return jsonify(item_schema.dump(item))


@api_v1_bp.delete("/items/<int:item_id>")
def remover_item(item_id):
    item = item_service.obter_item(item_id)
    if item is None:
        return jsonify({"erro": "Item não encontrado"}), 404
    item_service.remover_item(item)
    return "", 204
