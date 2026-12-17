import socket

listening_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listening_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

listening_socket.bind(("0.0.0.0", 8080))
listening_socket.listen()

print("listeng on p 8080..", "\n")

try:
        while True:
                # receive http get from client
                client, client_ip_port = listening_socket.accept()
                print("---CONNECTION OPENED---")
                print("### some info abt the client:\n", client)
                print(f"### client ip: {client_ip_port[0]}, client port: {client_ip_port[1]}")

                # define body
                body = "<html><head><style>body {background-color: #8A0303;}</style></head><body onclick=\"document.body.style.backgroundColor = document.body.style.backgroundColor === 'black' ? '#8A0303' : 'black'\"><h1>welcome to my program\n</h1>hello client<img src=/spider.png style='width: 330px; image-rendering: pixelated;'></body></html>"

                # reference image
                with open("folder/spider.png", "rb") as f:
                                image = f.read()

                while True:
                        data = client.recv(4096)
                        if not data: break
                        req = data.decode()
                        print("### client sent the following request:\n\n", req, "\n\nthats the whole request")

                        path = req.split("\r\n")[0].split(" ")[1]
                        if path == "/spider.png":
                                # send image
                                client.sendall(f"HTTP/1.1 200 OK\r\nContent-Length: {len(image)}\r\nContent-Type: image/png\r\n\r\n".encode() + image)
                        else:
                                # send http response
                                client.sendall(f"HTTP/1.1 200 OK\r\nContent-Length: {len(body.encode())}\r\nContent-Type: text/html\r\n\r\n{body}".encode())
                client.close()

except Exception as e:
        print("some error, idk", e)
