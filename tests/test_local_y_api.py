from fastapi.testclient import TestClient

from indexer.local_indexer import leer_carpeta


def test_indexador_local_lee_texto_e_ignora_carpetas(tmp_path):
    (tmp_path / "app.py").write_text("def hola():\n    return 'hola'\n", encoding="utf-8")
    (tmp_path / "notas.md").write_text("# Notas", encoding="utf-8")
    (tmp_path / "foto.png").write_bytes(b"\x89PNG")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules" / "x.js").write_text("ignorar", encoding="utf-8")
    fuentes = sorted(d.metadata["source"] for d in leer_carpeta(tmp_path))
    assert fuentes == [f"{tmp_path.name}/app.py", f"{tmp_path.name}/notas.md"]


def test_api_salud_interfaz_y_cors():
    from api.main import app
    c = TestClient(app)
    assert c.get("/health").json()["status"] == "ok"
    assert "CodeMindRAG" in c.get("/ui/").text
    ajena = c.get("/health", headers={"Origin": "https://otra-pagina.example"})
    local = c.get("/health", headers={"Origin": "http://localhost:5500"})
    assert "access-control-allow-origin" not in ajena.headers
    assert local.headers.get("access-control-allow-origin") == "http://localhost:5500"
