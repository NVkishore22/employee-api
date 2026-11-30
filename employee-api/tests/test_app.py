from src.app import app
def test_employees():
    response = app.test_client().get('/employees')
    assert response.status_code == 200
    assert response.json[0]['id'] == 1
