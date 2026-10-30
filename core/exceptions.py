class AlfredError(Exception):
    pass


class AIEngineError(AlfredError):
    pass


class ConfigurationError(AlfredError):
    pass


class AlfredMemoryError(AlfredError):
    pass