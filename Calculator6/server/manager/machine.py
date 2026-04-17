import socket

from data.data import DataStore
from server import PORT
from server.manager.process_client import ProcessClient
from server.operations.sum import Sum
from server.operations.subtraction import Subtraction
from server.operations.multiplication import Multiplication
from server.operations.division import Division
from server.operations.squareRoot import SquareRoot


class Machine:

    def __init__(self):
        self._sum = Sum()
        self._sub = Subtraction()
        self._mul = Multiplication()
        self._div = Division()
        self._sqrt = SquareRoot()
        self.data_store = DataStore()

    def execute(self):
        s = socket.socket()
        s.bind(("localhost", PORT))
        s.listen(1)
        print("Waiting for clients on port " + str(PORT))
        while True:
            print("On accept...")
            connection, address = s.accept()
            print("Client", address, "connected")
            process = ProcessClient(connection, address, self.data_store)
            process.start()
        # s = socket.socket()
        # s.bind(("", PORT))
        # s.listen(1)
        #
        # print("Server waiting on port", PORT)
        #
        # while True:
        #     connection, address = s.accept()
        #     print("Client connected:", address)
        #
        #     try:
        #         while True:
        #             op = receive_str(connection, COMMAND_SIZE)
        #
        #             if op == "sum":
        #                 a = receive_float(connection)
        #                 b = receive_float(connection)
        #                 print("Processing sum:", a,"+", b)
        #                 result = self._sum.execute(a, b)
        #                 send_float(connection, result)
        #
        #             elif op == "sub":
        #                 a = receive_float(connection)
        #                 b = receive_float(connection)
        #                 print("Processing subtraction:", a,"-", b)
        #                 result = self._sub.execute(a, b)
        #                 send_float(connection, result)
        #
        #             elif op == "mul":
        #                 a = receive_float(connection)
        #                 b = receive_float(connection)
        #                 print("Processing multiplication:", a,"*", b)
        #                 result = self._mul.execute(a, b)
        #                 send_float(connection, result)
        #
        #             elif op == "div":
        #                 a = receive_float(connection)
        #                 b = receive_float(connection)
        #                 print("Processing division:", a,"/", b)
        #                 result = self._div.execute(a, b)
        #                 send_float(connection, result)
        #
        #             elif op == "sqrt":
        #                 a = receive_float(connection)
        #                 print("Processing square root:", a)
        #                 result = self._sqrt.execute(a)
        #                 send_float(connection, result)
        #
        #
        #             elif op == "bye":
        #                 break
        #
        #
        #             elif op == "stop":
        #                 connection.close()
        #                 s.close()
        #                 print("Server stopped")
        #                 return
        #
        #             else:
        #                 print("Unknown operation:", op)
        #                 break
        #
        #     except ConnectionError:
        #         print("Client disconnected unexpectedly.")
        #
        #     finally:
        #         connection.close()