def test_crear_cliente(client):
    datos = {"nombre": "Ana", "telefono": "099123456", "direccion": "Av. Italia 1234"}
    r = client.post("/clientes", json=datos)

    assert r.status_code == 201
    assert r.json()["nombre"] == "Ana"



def test_listar_clientes(client):
    # preparar: guardar a Ana en la base de pruebas
    datos = {"nombre": "Ana", "telefono": "099123456", "direccion": "Av. Italia 1234"}
    client.post("/clientes", json=datos)

    # probar: pedir la lista
    r = client.get("/clientes")
    assert r.status_code == 200

    
    nombres = [c["nombre"] for c in r.json()]
    assert "Ana" in nombres

def test_ver_cliente_que_no_existe(client):
    r = client.get("/clientes/32")        # un id que nunca creaste
    assert r.status_code == 404


def test_crear_cliente_sin_nombre(client):
    datos = {"telefono": "099123456", "direccion": "Av. Italia 1234"}   # sin "nombre"
    r = client.post("/clientes", json=datos)
    assert r.status_code == 422


def test_ver_cliente(client):
    # preparar: crear un cliente y guardar su id
    datos = {"nombre": "Ana", "telefono": "099123456", "direccion": "Av. Italia 1234"}
    r = client.post("/clientes", json=datos)
    id = r.json()["id"]

    # probar: pedir ese cliente
    r = client.get(f"/clientes/{id}")
    assert r.status_code == 200
    assert r.json()["nombre"] == "Ana"