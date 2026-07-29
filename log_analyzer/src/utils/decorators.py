import time
import logging


def time_it(func):
    """Decorator to measure execution time."""
    def wrapper(*args, **kwargs):
        start = time.time()
        logging.info(f"Running {func.__name__}...")
        result = func(*args, **kwargs)
        end = time.time()
        logging.info(f"{func.__name__} completed in {end - start:.2f}s")
        return result
    return wrapper
