from core.exceptions import (
    ArthurError,
    AIEngineError,
    ConfigurationError,
    ArthurMemoryError,
)


def test_arthur_error_inherits_from_exception():
    assert issubclass(ArthurError, Exception)


def test_ai_engine_error_inherits_from_arthur_error():
    assert issubclass(AIEngineError, ArthurError)


def test_configuration_error_inherits_from_arthur_error():
    assert issubclass(ConfigurationError, ArthurError)


def test_arthur_memory_error_inherits_from_arthur_error():
    assert issubclass(ArthurMemoryError, ArthurError)