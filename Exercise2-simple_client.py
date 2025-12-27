import zmq
import time


if __name__ == '__main__':
    client = zmq.Context()
    socket = client.socket(zmq.REQ)

    socket.connect('tcp://localhost:9000')

    messages = ['World', 'Steve', 'Alice', 'Bob', 'quit']
    for m in messages:
        print(f'Sending {m}')
        socket.send_string(m)
        result = socket.recv_string()
        print(result)
        time.sleep(1)

