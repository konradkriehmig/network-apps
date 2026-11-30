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

        # find the requested path
        a = req.split("\r\n")[0]
        method = a.split(" ")[0]
        path = a.split(" ")[1]
        print("### client requested the path:", path)

        status = "200 OK"
        if path == "/ily-konrad-nothing-is-wrong-with-you":
        	body = "hi"
        elif path == "/sup":
        	if method == "GET":
        		body = "not much"
        	if method == "POST":
        		body = data_sent = req.split("\r\n\r\n", 1)[1]
        else:
        	status = "404 Not Found"
        	body = "404 this page was not found hihi"

        # send http response
        response = "HTTP/1.1 " + status + "\r\nContent-Type: text/plain\r\n\r\n" + body
        client.sendall(response.encode())

        # close connection
        client.close()
        print("---CONNECTION CLOSED---\n\n")
