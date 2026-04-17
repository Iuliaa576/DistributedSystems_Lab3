import json
import threading


class BroadcastReceiver(threading.Thread):
    def __init__(self, connection):
        super().__init__()
        self.connection = connection

    def receive_exact(self, n_bytes):
        data = b""
        while len(data) < n_bytes:
            chunk = self.connection.recv(n_bytes - len(data))
            if not chunk:
                raise ConnectionError("Connection closed while receiving broadcast data.")
            data += chunk
        return data

    def receive_data(self):
        raw_length = self.receive_exact(4)
        length = int.from_bytes(raw_length, byteorder='big')
        raw_data = self.receive_exact(length)
        return json.loads(raw_data.decode())

    def run(self):
        while True:
            try:
                data = self.receive_data()
                print("Broadcast received:", data)
            except (ConnectionError, OSError):
                print("Broadcast connection closed.")
                break
