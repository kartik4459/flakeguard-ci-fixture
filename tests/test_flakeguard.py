import os
import pytest


def test_valid_login():
    assert 200 == 200


def test_invalid_password():
    actual_status = 200
    expected_status = 401
    assert actual_status == expected_status, (
        f"Expected {expected_status}, received {actual_status}"
    )


def test_payment_timeout():
    raise TimeoutError("Payment request timed out after 30 seconds")


@pytest.mark.skip(reason="Dashboard feature is under maintenance")
def test_dashboard_loading():
    assert True

def test_flaky_login():
    run_number = int(os.getenv("GITHUB_RUN_NUMBER", "0"))

    assert run_number % 2 == 0, (
        f"Simulated intermittent failure on workflow run {run_number}"
    )