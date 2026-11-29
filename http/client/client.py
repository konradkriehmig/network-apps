import socket

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(("192.168.0.168", 8080))

client_socket.sendall("GET /sup HTTP/1.1\r\nHost: 192.168.0.168:8080\r\n\r\n".encode())

response = client_socket.recv(4096)
print(response.decode())
client_socket.close()
