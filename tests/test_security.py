
import ast
from pathlib import Path


def test_recherche_injection_sql(client):
    """Une injection SQL ne doit pas retourner toutes les tâches."""
    client.post("/tasks", json={"title": "Tache confidentielle"})

    response = client.get(
        "/tasks/search",
        query_string={"q": "' OR '1'='1"},
    )

    assert response.status_code == 200
    assert response.get_json() == []


def test_import_yaml_dangereux(client):
    """Un document YAML malveillant doit être refusé."""
    payload = (
        "!!python/object/apply:os.system\n"
        "- 'echo test'\n"
    )

    response = client.post(
        "/tasks/import",
        data=payload,
        content_type="application/x-yaml",
    )

    assert response.status_code == 400


def test_serveur_developpement_securise():
    """Le serveur ne doit pas activer debug ni écouter partout."""
    source = Path("wsgi.py").read_text(encoding="utf-8")
    tree = ast.parse(source)

    calls = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "run"
    ]

    assert calls, "Aucun appel app.run trouvé dans wsgi.py"

    for call in calls:
        kwargs = {
            keyword.arg: keyword.value
            for keyword in call.keywords
            if keyword.arg is not None
        }

        assert "debug" not in kwargs or (
            isinstance(kwargs["debug"], ast.Constant)
            and kwargs["debug"].value is False
        ), "Le mode debug doit être désactivé"

        assert "host" not in kwargs or (
            isinstance(kwargs["host"], ast.Constant)
            and kwargs["host"].value in ("127.0.0.1", "localhost")
        ), "Le serveur de développement ne doit pas écouter sur toutes les interfaces"
