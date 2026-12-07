# PROBLEM: Implement a retry decorator that re-attempts a function call
# up to N times on failure (e.g., a flaky API pull).

import time
# time.sleep(seconds) pauses the program. Used to wait between attempts.

from functools import wraps
# wraps keeps the original function's name (flaky_pull) instead of "wrapper".


def retry(max_attempts=3, delay=1):
    # Layer 1: stores the settings. Defaults: 3 attempts, 1 second wait.

    def decorator(func):
        # Layer 2: receives the function being decorated (e.g. flaky_pull).

        @wraps(func)
        def wrapper(*args, **kwargs):
            # Layer 3: runs every time the decorated function is called.
            # *args, **kwargs pass along whatever arguments the caller gave.

            for attempt in range(1, max_attempts + 1):
                # attempt = 1, 2, ... max_attempts

                try:
                    return func(*args, **kwargs)
                    # Success: return the result immediately. The loop ends.

                except Exception as error:
                    # The call failed. "error" holds the error object.
                    print(f"Attempt {attempt} of {max_attempts} failed: {error}")

                    if attempt == max_attempts:
                        raise
                        # Last attempt also failed: re-raise the original error
                        # so the failure is not hidden.

                    time.sleep(delay)
                    # Wait before the next attempt.

        return wrapper
        # Layer 2 hands back the wrapped version of the function.

    return decorator
    # Layer 1 hands back the decorator.


# ---------- Test 1: fails twice, succeeds on the 3rd call ----------

calls = {"count": 0}
# Tracks how many times flaky_pull has been called.


@retry(max_attempts=3, delay=0)
# delay=0 so the test runs instantly.
def flaky_pull():
    calls["count"] += 1
    if calls["count"] < 3:
        raise ConnectionError("Server not responding")
    return "data received"


print(flaky_pull())
# Output:
# Attempt 1 of 3 failed: Server not responding
# Attempt 2 of 3 failed: Server not responding
# data received


# ---------- Test 2: always fails ----------

@retry(max_attempts=2, delay=0)
def always_fails():
    raise ConnectionError("Server down")


try:
    always_fails()
except ConnectionError as error:
    print("Gave up:", error)
# Output:
# Attempt 1 of 2 failed: Server down
# Attempt 2 of 2 failed: Server down
# Gave up: Server down
