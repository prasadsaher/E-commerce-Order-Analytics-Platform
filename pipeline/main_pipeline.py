from utils.config_reader import load_config
from utils.logger import setup_logger
from utils.exceptions import ConfigFileError

def main():
    # bootstrap logger
    logger = setup_logger()
    try:

        logger.info("Starting pipeline bootstrap")

        config = load_config()

        # reconfigure using config
        logger = setup_logger(
            config["logging"]["log_file"]
        )
        logger.info("Configuration loaded Successfully")        
        logger.info("Pipeline Initialization complete")

        # future orchestration
        # api ingestion
        # sql ingestion
        # spark transformation
        # warehouse load

        logger.info("Pipeline execution complete")

    except ConfigFileError as e:
        logger.error(e)
    except Exception as e:
        logger.critical(f"Unexpected Error : {e}")


if __name__ == "__main__":
    main()