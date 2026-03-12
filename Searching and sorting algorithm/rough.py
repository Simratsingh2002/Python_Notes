import socket
import os

def handle_request(client_socket):
    request = client_socket.recv(1024).decode()
    filename1 = request.split(' ')[1]
    filename=filename1[1:]

    if filename == '/':
        filename = '/index.html'

    filename = '.' + filename

    if os.path.isfile(filename):
        with open(filename, 'rb') as file:
            response = file.read()
            client_socket.send("HTTP/1.1 200 OK\n\n".encode())
            client_socket.send(response)
    else:
        error_response = "HTTP/1.1 404 Not Found\n\nFile Not Found"
        client_socket.send(error_response.encode())

    client_socket.close()

def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('localhost', 8000))
    server_socket.listen(5)

    print("HTTP server is listening on port 8000")

    while True:
        client_socket, addr = server_socket.accept()
        handle_request(client_socket)

if __name__ == "__main__":
    main()
