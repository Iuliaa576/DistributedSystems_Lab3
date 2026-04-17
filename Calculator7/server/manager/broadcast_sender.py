import json
import threading
import time


class BroadcastThread(threading.Thread):
    def __init__(self, clients, data, interval=2):
        super().__init__()
        self.clients = clients
        self.data = data
        self.interval = interval

    def run(self):
        while True:
            operations = self.data.get_operations()

            for addr, conn in self.clients.items():
                try:
                    self.send_data(conn, operations)
                except:
                    pass

            time.sleep(self.interval)

    def send_data(self, conn, operations):
        message = json.dumps(operations, default=str)
        encoded = message.encode()
        # Send 4-byte length prefix followed by data
        length = len(encoded)
        conn.sendall(length.to_bytes(4, byteorder='big') + encoded)
