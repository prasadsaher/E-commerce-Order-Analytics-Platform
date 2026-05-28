class ConfigFileError(Exception):
    """Raised when config file fails"""
    pass

class DatabaseConnectionError(Exception):
    """ Raised for DB connection failures """
    pass

class APIError(Exception):
    """Raised for API failures"""
    pass

