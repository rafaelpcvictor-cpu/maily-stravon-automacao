import logging
import os
import sys
from datetime import datetime
from config.settings import LOG_LEVEL, LOG_FILE

os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

logger = logging.getLogger("maily-stravon")
logger.setLevel(getattr(logging, LOG_LEVEL))

# File handler (sem emojis para compatibilidade)
fh = logging.FileHandler(LOG_FILE, encoding='utf-8')
fh.setLevel(getattr(logging, LOG_LEVEL))

# Console handler (com emojis se suportar UTF-8)
ch = logging.StreamHandler(sys.stdout)
ch.setLevel(getattr(logging, LOG_LEVEL))

# Formatter
formatter = logging.Formatter(
    "[%(asctime)s] %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
fh.setFormatter(formatter)
ch.setFormatter(formatter)

# Add handlers
logger.addHandler(fh)
logger.addHandler(ch)

def log_success(message, **kwargs):
    logger.info(f"[OK] {message}" + (f" | {kwargs}" if kwargs else ""))

def log_error(message, **kwargs):
    logger.error(f"[ERRO] {message}" + (f" | {kwargs}" if kwargs else ""))

def log_info(message):
    logger.info(f"[INFO] {message}")

def log_warning(message):
    logger.warning(f"[AVISO] {message}")
