## Use this file to complete the Socket Communication task ##
import zmq

if __name__ == '__main__':
    server = zmq.Context()
    socket = server.socket(zmq.REP)
    socket.bind('tcp://*:9000')

    print('Server started.')
    while True:
        message = socket.recv_string()
        if message == "quit":
            socket.send_string('Goodbye!')
            break
        else:
            socket.send_string(f'Hello, {message}!')

    print('Server closed')
