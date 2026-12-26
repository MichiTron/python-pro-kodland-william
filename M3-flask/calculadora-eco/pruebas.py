"""Comprueba que todas las combinaciones muestran un resultado."""
from main import app

cliente = app.test_client()

for casa in (1, 2, 3):
    for lamparas in (1, 3, 7, 10):
        for aparatos in (1, 3, 5, 10):
            ruta = f"/{casa}/{lamparas}/{aparatos}"
            assert "kWh" in cliente.get(ruta).get_data(as_text=True), ruta

assert cliente.get(f"/1/{'9' * 400}/1").status_code == 404

print("Todas las pruebas pasaron.")
