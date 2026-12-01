def test_login_correcto(client):
    r = client.post("/login", json={"usuario": "admin", "clave": "admin123"})
    assert r.status_code == 200
    assert r.get_json()["usuario"] == "admin"


def test_login_clave_incorrecta(client):
    r = client.post("/login", json={"usuario": "admin", "clave": "mala"})
    assert r.status_code == 401


def test_login_sin_datos(client):
    r = client.post("/login", json={"usuario": "admin"})
    assert r.status_code == 400


def test_cliente_sin_correo(client):
    r = client.post("/clientes", json={"nombre": "Ana"})
    assert r.status_code == 400


def test_venta_con_producto_inexistente(client):
    r = client.post("/ventas", json={"producto_id": 99, "cliente_id": 99, "cantidad": 1})
    assert r.status_code == 404