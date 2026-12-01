from fastapi.testclient import TestClient

from main import app


def run_tests():
    client = TestClient(app)

    # Тест 1: Успешное получение товара
    print("Running test_get_item_success...")
    response = client.get("/items/1")
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"
    assert response.json() == {"id": 1, "name": "Laptop", "price": 999.99}, "Unexpected JSON response"
    assert response.headers["content-type"] == "application/json", "Unexpected Content-Type"
    print("test_get_item_success: PASSED")

    # Тест 2: Несуществующий товар
    print("Running test_get_item_not_found...")
    response = client.get("/items/999")
    assert response.status_code == 404, f"Expected status 404, got {response.status_code}"
    assert response.json() == {"detail": "Item not found"}, "Unexpected JSON response"
    assert "application/json" in response.headers["content-type"], "Unexpected Content-Type"
    print("test_get_item_not_found: PASSED")

    print("All tests passed!")


if __name__ == "__main__":
    try:
        run_tests()
    except AssertionError as e:
        print(f"Test failed: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
