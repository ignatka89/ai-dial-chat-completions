import os

DEFAULT_SYSTEM_PROMPT = "You are an assistant who answers concisely and informatively."
DIAL_ENDPOINT = "https://ai-proxy.lab.epam.com"
API_KEY = os.getenv('DIAL_API_KEY', '')
# Debug mode: set DIAL_DEBUG=true to see request/response details
DEBUG_MODE = os.getenv('DIAL_DEBUG', 'false').lower() == 'true'