import os
from dotenv import load_dotenv

load_dotenv()

# MAILY
MAILY_API_KEY = os.getenv("MAILY_API_KEY", "")
MAILY_API_URL = os.getenv("MAILY_API_URL", "https://api.maily.com")
MAILY_ENDPOINT_TICKETS = os.getenv("MAILY_ENDPOINT_TICKETS", "/api/v1/tickets")

# STRAVON
STRAVON_API_KEY = os.getenv("STRAVON_API_KEY", "")
STRAVON_API_URL = os.getenv("STRAVON_API_URL", "https://api.stravon.com")
STRAVON_ENDPOINT_ALTERACOES = os.getenv("STRAVON_ENDPOINT_ALTERACOES", "/api/v1/alteracoes")

# SCHEDULER
SCHEDULE_HOUR = int(os.getenv("SCHEDULE_HOUR", "8"))
SCHEDULE_MINUTE = int(os.getenv("SCHEDULE_MINUTE", "0"))
TIMEZONE = os.getenv("TIMEZONE", "America/Sao_Paulo")

# LOG
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_FILE = os.getenv("LOG_FILE", "logs/app.log")

# TIMEOUTS
REQUEST_TIMEOUT = 30
RETRY_ATTEMPTS = 3
RETRY_DELAY = 5

# PARSER
KEYWORDS_ALTERACAO = ["alteração", "alteracao", "alteracoes", "change", "modification"]
