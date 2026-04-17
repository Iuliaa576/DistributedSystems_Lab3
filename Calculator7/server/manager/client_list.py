import threading


class ClientList:
    def __init__(self):
        self.clients = {}
        self.lock = threading.Lock()

    def add_client(self, address, connection):
        with self.lock:
            self.clients[address] = connection

    def remove_client(self, address):
        with self.lock:
            if address in self.clients:
                del self.clients[address]