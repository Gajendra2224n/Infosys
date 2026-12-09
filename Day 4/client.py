import socket

def start_client():
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Get the server's host and port
    host = '127.0.0.1'
    port = 12345

    # Connect to the server
    client_socket.connect((host, port))

    #send message to the server
    message = "Hello_server!"
    client_socket.send(message.encode('utf-8'))

    #reveive a responce from the server
    responce = client_socket.recv(1024).decode('utf-8')
    print(f"Received response from server: {responce}")

    #close the connection
    client_socket.close()

start_client()

"""server socket methods
bind():- Binds the socket to a specific address and port
listen():- Listens for incoming connections
accept():- Accepts an incoming connection
"""