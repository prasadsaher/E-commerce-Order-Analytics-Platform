import pyodbc 

from utils.config_reader import load_config
from utils.logger import setup_logger

import pyodbc
# print(pyodbc.drivers())


logger = setup_logger()
config = load_config()

sql_config = config["sqlserver"]

conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={sql_config['server']};"
    f"DATABASE={sql_config['database']};"
    "Trusted_Connection=yes;"
)
logger.info(conn_str)


try:
    conn = pyodbc.connect(conn_str)
    logger.info("SQL connection is successful")
    conn.close()
except Exception as e:
    logger.error(e)