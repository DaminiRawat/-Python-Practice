# PROBLEM: Write a context manager that times how long a block of code takes to run.

import time
# time.perf_counter() returns a high-precision clock reading in seconds.
# Subtracting two readings gives the elapsed time.


class Timer:
    # A context manager is an object with two special methods:
    #   __enter__ runs when the "with" block STARTS
    #   __exit__  runs when the "with" block ENDS (even if an error happened)

    def __enter__(self):
        self.start = time.perf_counter()
        # Record the clock reading at the start.
        return self
        # This goes into the variable after "as" (here: t).

    def __exit__(self, exc_type, exc_value, traceback):
        # The 3 extra parameters hold error info if the block crashed.
        # We don't use them, but Python requires them in the signature.

        self.elapsed = time.perf_counter() - self.start
        # End reading minus start reading = time taken, in seconds.

        print(f"Elapsed time: {self.elapsed:.4f} seconds")
        # :.4f means "show 4 digits after the decimal point".

        return False
        # False means: if the block raised an error, don't hide it.


# ---------- Test 1: time a loop ----------

with Timer() as t:
    # "with" calls __enter__ here, and __exit__ when the indented block ends.
    total = 0
    for i in range(1_000_000):
        total += i
    # This is the block being timed.

print("Total:", total)
print("Saved value:", t.elapsed)
# t is the Timer object, so we can read t.elapsed after the block finishes.


# ---------- Test 2: time a 1-second pause ----------

with Timer():
    time.sleep(1)
# Output: Elapsed time: 1.00xx seconds

# Example output (your times will differ):
# Elapsed time: 0.0450 seconds
# Total: 499999500000
# Saved value: 0.04503...
# Elapsed time: 1.0051 seconds
