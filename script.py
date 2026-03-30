#!/usr/bin/env python3
"""
Dummy background service.
Logs to /var/log/dummy-service/service.log with log rotation.
Handles SIGTERM cleanly so systemd can stop it gracefully.
"""

import logging
import logging.handlers
import os
import signal
import sys
import time

LOG_DIR = "/var/log/dummy-service"
LOG_FILE = os.path.join(LOG_DIR, "service.log")

os.makedirs(LOG_DIR, exist_ok=True)

handler = logging.handlers.RotatingFileHandler(
    LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=3
)
handler.setFormatter(
    logging.Formatter(
        fmt="%(asctime)s [%(levelname)-8s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
)

logger = logging.getLogger("dummy-service")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

running = True


def handle_signal(signum, frame):
    global running
    logger.info("Received signal %d — initiating shutdown", signum)
    running = False


signal.signal(signal.SIGTERM, handle_signal)
signal.signal(signal.SIGINT, handle_signal)

logger.info("Service started (PID %d)", os.getpid())

counter = 0
while running:
    counter += 1
    logger.info("Heartbeat #%d — service is running", counter)
    time.sleep(5)

logger.info("Service stopped cleanly")
sys.exit(0)