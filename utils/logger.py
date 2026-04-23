import logging
import os

def setup_logger(name: str) -> logging.Logger:
    """
    Sets up a logger that logs to a file in the project's root directory,
    keeping the user's terminal output clean for the Rich-based UI.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    if not logger.handlers:
        # Create a file handler to log to agent.log
        fh = logging.FileHandler("agent.log")
        
        # Decide logging level based on environment variable
        debug_mode = os.environ.get("DEBUG_LOG", "false").lower() == "true"
        fh.setLevel(logging.DEBUG if debug_mode else logging.INFO)

        # Create a formatter and set it on the handler
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)

        # Add the handler to the logger
        logger.addHandler(fh)

    return logger
