import json
import requests
import pytest
from pytest_bdd import scenarios, given, when, then, parsers

scenarios("../features/positive.feature")
scenarios("../features/negative.feature")
scenarios("../features/edge.feature")


@pytest.fixture
def ctx():
    return {"base": "", "headers": {}, "resp": None, "responses": [], "gen_json": None}


@given(parsers.parse('base url is "{base}"'))
def base_url(ctx, base):
    ctx["base"] = base.rstrip("/")


@given(parsers.parse('I set header "{name}" to "{value}"'))
def set_header(ctx, name, value):
    ctx["headers"][name] = value


@given(parsers.parse("I generate large json payload of size {n:d}"))
def gen_large_json(ctx, n):
    ctx["gen_json"] = {"data": "A" * n}


@when(parsers.parse('I send GET request to "{path}"'))
def send_get(ctx, path):
    ctx["resp"] = requests.get(ctx["base"] + path, headers=ctx["headers"], timeout=15)


@when(parsers.parse('I send GET request to "{path}" {times:d} times quickly'))
def send_get_many(ctx, path, times):
    ctx["responses"] = [
        requests.get(ctx["base"] + path, headers=ctx["headers"], timeout=15)
        for _ in range(times)
    ]


@when(parsers.parse('I send POST request to "{path}" with json:'))
def send_post_json(ctx, path, docstring=None):
    if docstring is None:
        raise AssertionError("Missing docstring JSON block in feature file")
    payload = json.loads(docstring.strip())
    ctx["resp"] = requests.post(ctx["base"] + path, headers=ctx["headers"], json=payload, timeout=15)


@when(parsers.parse('I send PUT request to "{path}" with json:'))
def send_put_json(ctx, path, docstring=None):
    if docstring is None:
        raise AssertionError("Missing docstring JSON block in feature file")
    payload = json.loads(docstring.strip())
    ctx["resp"] = requests.put(ctx["base"] + path, headers=ctx["headers"], json=payload, timeout=15)


@when(parsers.parse('I send POST request to "{path}" with raw body "{raw}"'))
def send_post_raw(ctx, path, raw):
    ctx["resp"] = requests.post(ctx["base"] + path, headers=ctx["headers"], data=raw, timeout=15)


@when(parsers.parse('I send POST request to "{path}" with generated json'))
def send_post_generated(ctx, path):
    assert ctx["gen_json"] is not None, "Generated JSON payload missing (check Given step)"
    ctx["resp"] = requests.post(ctx["base"] + path, headers=ctx["headers"], json=ctx["gen_json"], timeout=15)


@then(parsers.parse("response status should be {code:d}"))
def status_is(ctx, code):
    assert ctx["resp"] is not None, "No response found (check When step)"
    assert ctx["resp"].status_code == code


@then(parsers.parse('json field "{key}" should exist'))
def json_field_exists(ctx, key):
    data = ctx["resp"].json()
    assert key in data


@then(parsers.parse('json field "{key}" should be null'))
def json_field_null(ctx, key):
    data = ctx["resp"].json()
    assert data.get(key) is None


@then(parsers.parse('json path "{path}" should be "{value}"'))
def json_path_equals_str(ctx, path, value):
    data = ctx["resp"].json()
    cur = data
    for part in path.split("."):
        cur = cur[part]
    assert cur == value


@then(parsers.parse('json path "{path}" should be true'))
def json_path_true(ctx, path):
    data = ctx["resp"].json()
    cur = data
    for part in path.split("."):
        cur = cur[part]
    assert cur is True


@then(parsers.parse('json path "{path}" should be {{}}'))
def json_path_empty_object(ctx, path):
    data = ctx["resp"].json()
    cur = data
    for part in path.split("."):
        cur = cur[part]
    assert cur == {}


@then("all responses should have status 200")
def all_200(ctx):
    assert ctx["responses"], "No responses collected"
    assert all(r.status_code == 200 for r in ctx["responses"])
