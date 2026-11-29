import socket

listening_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listening_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

listening_socket.bind(("0.0.0.0", 8080))
listening_socket.listen()

print("listeng on p 8080..", "\n")


while 1:
        # receive http get
        client, client_ip_port = listening_socket.accept()
        print("---CONNECTION OPENED---")
        print("some more client info: ", client)
        print(f"client ip: {client_ip_port[0]}, client port: {client_ip_port[1]}")
        data = client.recv(4096)
        print("client sent the following message: {\n", data.decode(), "}")

        # send http response
        response = "WHAZZZZZZZUPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP"
        client.sendall(response.encode())

        # close connection
        client.close()
        print("---CONNECTION CLOSED---\n\n")
