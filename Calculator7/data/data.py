import threading
import time

class DataStore:
    def __init__(self):
        self.operations = {}
        self.lock = threading.Lock()

    def register_operation(self, operation: str, a: int, b: int, result: int, client_address: tuple, timestamp: float = None):
        if timestamp is None:
            timestamp = time.time()

        record = [a, b, result, client_address, timestamp]

        with self.lock:
            if operation not in self.operations:
                self.operations[operation] = []

            self.operations[operation].append(record)

    def get_operations(self, operation=None):
        """
        Returns a copy of the operations dictionary safely.
        :param operation:
        :return:
        """
        with self.lock:
            if operation:
                return self.operations.get(operation, [])[:]  # Copy of list
            return {k: v[:] for k, v in self.operations.items()}  # Copy all lists