async def test_register_user(ac):
    response = await ac.post("/auth/register", json={
        "email": "kotenko@gmail.com",
        "password": "kotenko",
    })

    assert response.status_code == 200