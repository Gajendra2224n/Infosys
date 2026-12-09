#Network programming with sockets

import socket 
def start_server():
   # Create a socket object
   server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   #Get a local machine name
   host = '127.0.0.1' #host
   port = 12345

   server_socket.bind((host,port)) # Bind the socket tothe port
   server_socket.listen(5) #Listen for incoing connections
   print("Server is listening...")
   while True:
      #Etablish a connection
      client_socket, addr = server_socket.accept()
      print(f"Connection established with {addr}")
      #recive data from client
      data= client_socket.recv(1024)
      print(f"Received data from client: {data.decode()}")
      # Send a response to the client
      client_socket.send("Hello, client!".encode())
      # Close the connection with the client
      client_socket.close()

start_server()