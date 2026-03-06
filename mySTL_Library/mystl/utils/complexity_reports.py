import time
import tracemalloc


class ComplexityReport:

    def start(self):
        self.start_time = time.time()
        tracemalloc.start()
        self.start_mem = tracemalloc.get_traced_memory()[0]

    def stop(self):
        end_time = time.time()
        end_mem = tracemalloc.get_traced_memory()[0]
        tracemalloc.stop()

        time_used = end_time - self.start_time
        mem_used = end_mem - self.start_mem

        return time_used, mem_used


# ===== Example Usage =====
if __name__ == "__main__":

    cr = ComplexityReport()

    cr.start()

    # Example operation
    numbers = []
    for i in range(100000):
        numbers.append(i)

    time_used, mem_used = cr.stop()

    print("Time Used:", round(time_used, 6), "seconds")
    print("Memory Used:", mem_used, "bytes")