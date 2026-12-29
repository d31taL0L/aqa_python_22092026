import logging

logging.basicConfig(filename="hb_test.log", filemode="w", format="%(levelname)s - %(message)s")

logger = logging.getLogger("heartbeat")