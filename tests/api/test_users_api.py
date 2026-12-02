"""User API tests."""
import pytest

from conftest import new_email, register_user, strong_password

pytestmark = [pytest.mark.api, pytest.mark.regression]


# ---------------------------------------------------------------- B2.4b
def test_user_register_empty_body_returns_422_with_field_errors(api):
    """Goal: server-side validation for empty registration body.
    Precondition: none.
    Expected: 422 status and error lists for 'email' and 'password'."""
    response = api.post("/users/register", data={})
    assert response.status == 422, response.text()
    errors = response.json()
    assert "email" in errors and "password" in errors, errors


# ---------------------------------------------------------------- B2.5b
def test_register_response_does_not_expose_password(api):
    """Goal: no secrets are exposed in registration responses.
    Precondition: none.
    Expected: 201 status and no 'password' key in the JSON body."""
    response = register_user(api, new_email(), strong_password())
    assert response.status == 201, response.text()
    body = response.json()
    assert "password" not in body, f"the response returns the password field: {body.get('password')!r}"


# ---------------------------------------------------------------- Login POST
def test_login_with_own_account_returns_bearer_token(api, test_user):
    """Goal: POST /users/login issues a bearer token for a registered user.
    Precondition: the group's own account (fixture test_user).
    Expected: 200 status, token_type 'bearer' and a non-empty access_token."""
    response = api.post("/users/login", data={"email": test_user["email"], "password": test_user["password"]})
    assert response.status == 200, response.text()
    body = response.json()
    assert body["token_type"] == "bearer"
    assert isinstance(body["access_token"], str) and body["access_token"]


# ---------------------------------------------------------------- B2.5a
def test_user_profile_with_token_returns_own_email(api, auth_headers, test_user):
    """Goal: bearer token grants access to user profile.
    Precondition: user registered by fixture.
    Expected: 200 status and matching user email."""
    response = api.get("/users/me", headers=auth_headers)
    assert response.status == 200, response.text()
    assert response.json()["email"] == test_user["email"]
