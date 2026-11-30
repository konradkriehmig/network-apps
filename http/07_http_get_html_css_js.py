import socket

listening_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listening_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

listening_socket.bind(("0.0.0.0", 8080))
listening_socket.listen()

print("listeng on p 8080..", "\n")


while True:
        # receive http get from client
        client, client_ip_port = listening_socket.accept()
        print("---CONNECTION OPENED---")
        print("### some info abt the client:\n", client)
        print(f"### client ip: {client_ip_port[0]}, client port: {client_ip_port[1]}")
        data = client.recv(4096)
        req = data.decode()
        print("### client sent the following request:\n\n", req, "\n\nthats the whole request")

	# define body
        body = "<html><head><style>body {background-color: #8A0303;}</style></head><body onclick=\"document.body.style.backgroundColor = document.body.style.backgroundColor === 'black' ? '#8A0303' : 'black'\"><h1>welcome to my program</h1>hello client</body></html>"

        # send http response
        response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + body
        client.sendall(response.encode())

        # close connection
        client.close()
        print("---CONNECTION CLOSED---\n\n")
