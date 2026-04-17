import socket

from client import COMMAND_SIZE, FLOAT_SIZE, SERVER_ADDRESS, PORT, BROADCAST_PORT
from client.broadcast_receiver import BroadcastReceiver


def receive_exact(connection, n_bytes):
    data = b""
    while len(data) < n_bytes:
        chunk = connection.recv(n_bytes - len(data))
        if not chunk:
            raise ConnectionError("Connection closed while receiving data.")
        data += chunk
    return data


def send_str(connection, value):
    connection.sendall(value.ljust(COMMAND_SIZE).encode())


def receive_str(connection, n_bytes):
    data = receive_exact(connection, n_bytes)
    return data.decode().strip()


def send_float(connection, value):
    connection.sendall(f"{value}".ljust(FLOAT_SIZE).encode())


def receive_float(connection):
    data = receive_exact(connection, FLOAT_SIZE)
    return float(data.decode().strip())


class Interaction:

    def execute(self):
        connection = socket.socket()
        connection.connect((SERVER_ADDRESS, PORT))

        # Separate connection exclusively for receiving broadcasts
        broadcast_conn = socket.socket()
        broadcast_conn.connect((SERVER_ADDRESS, BROADCAST_PORT))
        receiver = BroadcastReceiver(broadcast_conn)
        receiver.start()

        try:
            while True:
                op = input("Operation (sum, sub, mul, div, sqrt, stop): ").strip().lower()

                if op == "stop":
                    send_str(connection, "stop")
                    break

                if op not in ("sum", "sub", "mul", "div", "sqrt"):
                    print("Invalid operation.")
                    continue

                send_str(connection, op)

                if op == "sqrt":
                    x = float(input("Value: "))
                    send_float(connection, x)
                else:
                    x = float(input("First value: "))
                    y = float(input("Second value: "))
                    send_float(connection, x)
                    send_float(connection, y)

                result = receive_float(connection)
                print("Result:", result)

        finally:
            connection.close()
            broadcast_conn.close()
