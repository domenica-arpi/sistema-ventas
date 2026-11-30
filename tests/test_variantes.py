from app import create_app


def test_basic_no_tiene_modulos_premium():
    c = create_app("basic").test_client()
    assert c.get("/reportes").status_code == 404
    assert c.get("/exportar").status_code == 404


def test_premium_tiene_modulos_premium():
    c = create_app("premium").test_client()
    assert c.get("/reportes").status_code == 200
    assert c.get("/exportar").status_code == 200


def test_descuento_solo_en_premium():
    datos = {"monto": 100, "porcentaje": 10}
    assert create_app("basic").test_client().post("/descuentos", json=datos).status_code == 404
    r = create_app("premium").test_client().post("/descuentos", json=datos)
    assert r.get_json()["monto_final"] == 90.0
