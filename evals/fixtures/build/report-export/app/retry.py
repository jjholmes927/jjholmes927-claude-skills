import time


def with_retries(operation, attempts=3, delay_seconds=0.0, retry_on=(ConnectionError,)):
    for attempt in range(1, attempts + 1):
        try:
            return operation()
        except retry_on:
            if attempt == attempts:
                raise
            time.sleep(delay_seconds)
