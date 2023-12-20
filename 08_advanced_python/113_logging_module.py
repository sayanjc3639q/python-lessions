# Topic: Logging Module

import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")
logging.info("Application started")
logging.warning("Low disk warning")

# Logic:
# logging provides configurable severity levels and formatting instead of ad-hoc print debugging.
