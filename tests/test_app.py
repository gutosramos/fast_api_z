from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app


def test_root_deve_retornar_ok_e_ola_mundo():
    """
    Teste tem 3 etapas (AAA)
    -A:Arrage   - Arranjo
    -A:Act      - Executa a coisa (o SUT)
    -A:Assert   - Garanta que A é A
    """
    # Arrage
    client = TestClient(app)
    # Act
    response = client.get('/')

    # Assert
    assert response.status_code == HTTPStatus.OK

    assert response.json() == {'message': 'Olá Mundo!'}
