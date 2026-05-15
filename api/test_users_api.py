import requests


def test_get_users():

    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    response_json = response.json()

    assert response_json[0]["name"] == "Leanne Graham"