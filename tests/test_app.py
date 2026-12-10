from app import app


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_data(as_text=True) == "ok"


def test_parcel_count_increments():
    client = app.test_client()
    first_resp = client.get("/")
    second_resp = client.get("/")

    assert first_resp.status_code == 200
    assert second_resp.status_code == 200

    first_num = int(first_resp.get_data(as_text=True).split(": ")[1])
    second_num = int(second_resp.get_data(as_text=True).split(": ")[1])

    assert second_num == first_num + 1
