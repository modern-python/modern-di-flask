import sys
import sysconfig
import typing

import pytest
from flask import Flask
from modern_di import Container

from tests.dependencies import Dependencies


@pytest.fixture
def app() -> Flask:
    app_ = Flask("test")
    app_.config["TESTING"] = True  # views' exceptions propagate to the test client
    return app_


@pytest.fixture
def container() -> typing.Iterator[Container]:
    # caller owns opening the root container under modern-di's mandatory-open lifecycle
    with Container(groups=[Dependencies]) as container_:
        yield container_


@pytest.fixture(scope="session", autouse=True)
def _check_gil_after_tests() -> typing.Iterator[None]:
    yield
    assert (
        sys.version_info < (3, 13) or not sysconfig.get_config_var("Py_GIL_DISABLED") or not sys._is_gil_enabled()  # noqa: SLF001
    ), "GIL was enabled during the test session"
