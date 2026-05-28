import psycopg2

from utils.config_reader import load_config
from utils.logger import setup_logger

logger = setup_logger()
config = load_config()

pg_cfg = config["postgres"]
try:
    conn = psycopg2.connect(
        host=pg_cfg["host"],
        database=pg_cfg["database"],
        user=pg_cfg["user"],
        password=pg_cfg["password"],
        port=pg_cfg["port"]
    )
    logger.info(
        "PostgreSQL connection successful"
    )
    conn.close()
except Exception as e:
    logger.error(e)