import socket
import hashlib
import base64

listening_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listening_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
listening_socket.bind(("0.0.0.0", 8080))
listening_socket.listen()

while True:
	client, client_ip_port = listening_socket.accept()
	data = client.recv(4096)
	print(data.decode())
	data = str(data.decode()).split("\r\n")
	for line in data:
		if line.split(" ")[0] == "Sec-WebSocket-Key:":
			idk = line.split(" ")[1]
			break
	key = idk + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
	idk = base64.b64encode(hashlib.sha1(key.encode()).digest()).decode()
	client.sendall(("HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: " + idk + "\r\n\r\n").encode())

	a = 0
	while True:
		client.sendall(bytes([0x81, len(str(a).encode())]) + str(a).encode())
		a += 1
