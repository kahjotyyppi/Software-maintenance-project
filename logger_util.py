import logging
import os

# Set up the path for the log file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE_DIR, "ims_system.txt")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | [%(module)s] : %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def get_logger(module_name):
    """Returns a configured logger instance for the specific module."""
    return logging.getLogger(module_name)