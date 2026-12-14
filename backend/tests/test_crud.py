from fastapi.testclient import TestClient

DEPARTMENTS = "/api/v1/departments"
WARDS = "/api/v1/wards"
HOSPITALIZATIONS = "/api/v1/hospitalizations"


def create_department(client: TestClient, name: str = "Test department") -> dict:
    response = client.post(DEPARTMENTS, json={"name": name, "floor": 2})
    assert response.status_code == 201, response.text
    return response.json()


def test_health(client: TestClient) -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_site_is_served(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


def test_department_lifecycle(client: TestClient) -> None:
    created = create_department(client)
    url = f"{DEPARTMENTS}/{created['id']}"

    assert client.get(url).json() == created

    updated = client.patch(url, json={"floor": 5})
    assert updated.status_code == 200
    assert updated.json() == {**created, "floor": 5}

    assert client.delete(url).status_code == 204
    assert client.get(url).status_code == 404


def test_list_is_paginated(client: TestClient) -> None:
    create_department(client, "Pagination A")
    create_department(client, "Pagination B")

    page = client.get(DEPARTMENTS, params={"limit": 1, "offset": 1}).json()

    assert len(page["items"]) == 1
    assert page["total"] >= 2
    assert (page["limit"], page["offset"]) == (1, 1)


def test_database_defaults_are_applied(client: TestClient) -> None:
    department = create_department(client)

    ward = client.post(WARDS, json={"number": "T-1", "department_id": department["id"], "capacity": 2})

    assert ward.status_code == 201
    assert ward.json()["type"] == "загальна"


def test_unknown_field_is_rejected(client: TestClient) -> None:
    response = client.post(DEPARTMENTS, json={"name": "X", "unexpected": 1})

    assert response.status_code == 422


def test_invalid_enum_value_is_rejected(client: TestClient) -> None:
    department = create_department(client)

    response = client.post(
        WARDS,
        json={"number": "T-2", "department_id": department["id"], "capacity": 1, "type": "vip"},
    )

    assert response.status_code == 422


def test_duplicate_unique_value_is_conflict(client: TestClient) -> None:
    create_department(client, "Duplicate")

    response = client.post(DEPARTMENTS, json={"name": "Duplicate"})

    assert response.status_code == 409
    assert response.json()["constraint"] == "departments_name_key"


def test_missing_reference_is_conflict(client: TestClient) -> None:
    response = client.post(WARDS, json={"number": "T-3", "department_id": 999_999, "capacity": 1})

    assert response.status_code == 409
    assert response.json()["constraint"] == "wards_department_id_fkey"


def test_deleting_referenced_record_is_conflict(client: TestClient) -> None:
    department = create_department(client)
    client.post(WARDS, json={"number": "T-4", "department_id": department["id"], "capacity": 1})

    response = client.delete(f"{DEPARTMENTS}/{department['id']}")

    assert response.status_code == 409
    assert response.json()["detail"] == "The record is still referenced by other records."


def test_database_check_violation_is_unprocessable(client: TestClient) -> None:
    department = create_department(client)
    ward = client.post(WARDS, json={"number": "T-5", "department_id": department["id"], "capacity": 1})
    patient = client.post(
        "/api/v1/patients",
        json={"last_name": "Test", "first_name": "Patient", "birth_date": "1990-01-01"},
    )
    doctor = client.post(
        "/api/v1/doctors",
        json={"last_name": "Test", "first_name": "Doctor", "specialty": "Therapist"},
    )

    response = client.post(
        HOSPITALIZATIONS,
        json={
            "patient_id": patient.json()["id"],
            "ward_id": ward.json()["id"],
            "attending_doctor_id": doctor.json()["id"],
            "admission_date": "2030-01-10",
            "discharge_date": "2030-01-01",
        },
    )

    assert response.status_code == 422
    assert response.json()["constraint"] == "hospitalizations_check"
