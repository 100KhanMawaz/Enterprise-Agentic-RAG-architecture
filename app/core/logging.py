import logging # Python inbuild module for logging and tracing

#Without logging, understanding where your production RAG pipeline failed becomes difficult

def configure_logging() -> None:
    logging.basicConfig(
        level=logging.INFO, # Logging has levels like DEBUG,INFO,WARNING,error,critical
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s", # it tells the format of how the log message should look like, first date time, then level which is INFO then name of the user then actual message
    )

# logging.basicConfig(level=logging.INFO)

# logging.debug("Debug")       # Not displayed
# logging.info("Info")         # Displayed
# logging.warning("Warning")   # Displayed
# logging.error("Error")       # Displayed
# logging.critical("Critical") # Displayed