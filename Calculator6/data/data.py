import threading
import time

class DataStore:
    def __init__(self):
        self.operations = {}
        self.lock = threading.Lock()

    def register_operation(self, operation: str, a: int, b: int, result: int,
                           client_address: tuple, timestamp: float = None):
        if timestamp is None:
            timestamp = time.time()

        record = [a, b, result, client_address, timestamp]

        with self.lock:
            if operation not in self.operations:
                self.operations[operation] = []

            self.operations[operation].append(record)