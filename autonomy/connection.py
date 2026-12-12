import os
from .inbox.sync import sync_autonomy_inbox

AUTONOMY_INBOX_URL = "https://arachne.existencia.org"
AUTONOMY_SYNC_TOKEN = os.environ["AUTONOMY_SYNC_TOKEN"]
AUTONOMY_SYNC_CLIENT_ID = "james-local"
AUTONOMY_SYNC_PAGE_SIZE = 50
