import threading

from server import COMMAND_SIZE, FLOAT_SIZE
from server.operations.division import Division
from server.operations.multiplication import Multiplication
from server.operations.squareRoot import SquareRoot
from server.operations.subtraction import Subtraction
from server.operations.sum import Sum


class ProcessClient(threading.Thread):
    def __init__(self, connection, address, data_store, client_list=None):
        super().__init__()
        self.connection = connection
        self.address = address
        self._sum = Sum()
        self._sub = Subtraction()
        self._sqrt = SquareRoot()
        self._mul = Multiplication()
        self._div = Division()
        self.data_store = data_store
        self.client_list = client_list

    # interaction with sockets
    def receive_exact(self, connection, n_bytes):
        data = b""
        while len(data) < n_bytes:
            chunk = connection.recv(n_bytes - len(data))
            if not chunk:
                raise ConnectionError("Connection closed while receiving data.")
            data += chunk
        return data

    def receive_str(self, connection, n_bytes):
        data = self.receive_exact(connection, n_bytes)
        return data.decode().strip()

    def send_str(self, connection, value):
        connection.sendall(value.ljust(COMMAND_SIZE).encode())

    def send_float(self, connection, value):
        connection.sendall(f"{value}".ljust(FLOAT_SIZE).encode())

    def receive_float(self,connection):
        data = self.receive_exact(connection, FLOAT_SIZE)
        return float(data.decode().strip())


    def run(self):
        print(self.address, "Thread started")
        last_request = False
        while not last_request:
            op = self.receive_str(self.connection, COMMAND_SIZE)

            if op == "sum":
                a = self.receive_float(self.connection)
                b = self.receive_float(self.connection)
                print("Processing sum:", a, "+", b)
                result = self._sum.execute(a, b)
                self.send_float(self.connection, result)
                # Register operation
                self.data_store.register_operation(
                    'addition', a, b, result, self.address
                )
                print(self.address, ": addition stored")

            elif op == "sub":
                a = self.receive_float(self.connection)
                b = self.receive_float(self.connection)
                print("Processing subtraction:", a, "-", b)
                result = self._sub.execute(a, b)
                self.send_float(self.connection, result)
                # Register operation
                self.data_store.register_operation(
                    'subtraction', a, b, result, self.address
                )
                print(self.address, ": subtraction stored")

            elif op == "mul":
                a = self.receive_float(self.connection)
                b = self.receive_float(self.connection)
                print("Processing multiplication:", a, "*", b)
                result = self._mul.execute(a, b)
                self.send_float(self.connection, result)
                # Register operation
                self.data_store.register_operation(
                    'multiplication', a, b, result, self.address
                )
                print(self.address, ": multiplication stored")

            elif op == "div":
                a = self.receive_float(self.connection)
                b = self.receive_float(self.connection)
                print("Processing division:", a, "/", b)
                result = self._div.execute(a, b)
                self.send_float(self.connection, result)
                # Register operation
                self.data_store.register_operation(
                    'division', a, b, result, self.address
                )
                print(self.address, ": division stored")

            elif op == "sqrt":
                a = self.receive_float(self.connection)
                print("Processing square root:", a)
                result = self._sqrt.execute(a)
                self.send_float(self.connection, result)
                # Register operation
                self.data_store.register_operation(
                    'square root', a, result, self.address
                )
                print(self.address, ": square root stored")

            elif op == "stop":
                last_request = True
        print(self.address, "Thread terminated")
        self.connection.close()
        if self.client_list:
            self.client_list.remove_client(self.address)
