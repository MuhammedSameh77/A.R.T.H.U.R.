class ArthurError(Exception):
    pass


class AIEngineError(ArthurError):
    pass


class ConfigurationError(ArthurError):
    pass


class ArthurMemoryError(ArthurError):
    pass