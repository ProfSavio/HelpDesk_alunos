import os

class Config:
    SECRET_KEY = os.environ.get("HELPDESK_SECRET_KEY", "helpdesk-chave-local")
    HOST = os.environ.get("HELPDESK_HOST", "127.0.0.1")
    PORT = int(os.environ.get("HELPDESK_PORT", "5000"))
    DEBUG = os.environ.get("HELPDESK_DEBUG", "true").lower() == "true"
