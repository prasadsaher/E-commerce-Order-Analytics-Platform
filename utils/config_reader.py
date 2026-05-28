import json
from utils.exceptions import ConfigFileError

def load_config(config_path="config/config.json"):
    """
        Load configuration JSON file
    """
    try:
        with open(config_path,"r") as file:
            config = json.load(file)
        return config
    except Exception as e:
        raise ConfigFileError(
            f"Failed to load config : {e}"
        )