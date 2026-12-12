def test_index_is_served_by_web_blueprint(client):
    r = client.get("/")
    assert r.status_code == 200 and b"Bug Predictor" in r.data


def test_static_assets_are_served(client):
    assert client.get("/static/app.js").status_code == 200
    assert client.get("/static/style.css").status_code == 200

