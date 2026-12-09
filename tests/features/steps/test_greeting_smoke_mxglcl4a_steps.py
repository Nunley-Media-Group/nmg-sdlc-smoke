from pytest_bdd import given, parsers, scenarios, then, when

import nmg_sdlc_smoke
from nmg_sdlc_smoke import greet

scenarios("../add_the_smoke_mxglcl4a_greeting_helper.feature")


@given(parsers.parse('the name "{name}"'), target_fixture="name")
def given_name(name: str) -> str:
    return name


@when("greeting_smoke_mxglcl4a is called with that name", target_fixture="result")
def call_helper(name: str) -> str:
    return nmg_sdlc_smoke.greeting_smoke_mxglcl4a(name)


@then(
    parsers.parse(
        'it returns the same text as greet for that name followed by "{suffix}"'
    )
)
def returns_suffixed_greeting(name: str, result: str, suffix: str) -> None:
    assert suffix == " [mxglcl4a]"
    assert result == greet(name) + suffix
    assert result == "Hello, Ada [mxglcl4a]"
