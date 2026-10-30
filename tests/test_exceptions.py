from core.exceptions import (
    AlfredError,
    AIEngineError,
    ConfigurationError,
    AlfredMemoryError,
)


def test_alfred_error_inherits_from_exception():
    assert issubclass(AlfredError, Exception)


def test_ai_engine_error_inherits_from_alfred_error():
    assert issubclass(AIEngineError, AlfredError)


def test_configuration_error_inherits_from_alfred_error():
    assert issubclass(ConfigurationError, AlfredError)


def test_alfred_memory_error_inherits_from_alfred_error():
    assert issubclass(AlfredMemoryError, AlfredError)