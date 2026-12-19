import logging
import pytest

from src.calculator import Calculator
from src.validator import InputValidator


logger = logging.getLogger(__name__)


@pytest.fixture
def calculator():
    return Calculator()


@pytest.fixture
def validator():
    return InputValidator()


@pytest.fixture(autouse=True)
def log_test_execution(request):
    logger.info("STARTED: %s", request.node.nodeid)

    yield

    logger.info("COMPLETED: %s", request.node.nodeid)