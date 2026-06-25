"""
session_manager.py

Professional HTTP Session Manager
for Market Intelligence Data Pipeline
"""

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class SessionManager:

    def __init__(self):

        self.session = requests.Session()

        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"]
        )

        adapter = HTTPAdapter(max_retries=retry_strategy)

        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

        self.session.headers.update({
            "User-Agent":
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/137.0 Safari/537.36"
        })

    def get(self, url, timeout=10):
        return self.session.get(url, timeout=timeout)

    def close(self):
        self.session.close()