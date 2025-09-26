import time
import random

def backoff(retry: int, base: float = 0.5, cap: float = 8.0):
    sleep = min(cap, base * (2 ** retry)) * (1 + random.random())
    time.sleep(sleep)