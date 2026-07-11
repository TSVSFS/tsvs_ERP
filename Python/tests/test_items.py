def test_criar_e_listar_item(client):
    resp = client.post(
        "/api/v1/items",
        json={"nome": "Parafuso", "descricao": "Parafuso M6", "quantidade": 100, "preco": 0.5},
    )
    assert resp.status_code == 201
    item_id = resp.get_json()["id"]

    resp = client.get("/api/v1/items")
    assert resp.status_code == 200
    assert len(resp.get_json()) == 1

    resp = client.get(f"/api/v1/items/{item_id}")
    assert resp.status_code == 200
    assert resp.get_json()["nome"] == "Parafuso"


def test_item_nao_encontrado(client):
    resp = client.get("/api/v1/items/999")
    assert resp.status_code == 404
