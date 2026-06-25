"""
retry_handler.py

Professional Retry Handler
"""

import time
import requests


class RetryHandler:

    def __init__(self, logger, max_retries=3, delay=2):

        self.logger = logger
        self.max_retries = max_retries
        self.delay = delay

    def get(self, session, url):

        for attempt in range(1, self.max_retries + 1):

            try:

                response = session.get(
                    url,
                    timeout=15
                )

                response.raise_for_status()

                return response

            except requests.exceptions.RequestException as error:

                self.logger.warning(
                    f"Attempt {attempt}/{self.max_retries} failed : {error}"
                )

                if attempt < self.max_retries:

                    time.sleep(self.delay)

        self.logger.error(
            f"Failed to retrieve {url}"
        )

        return None