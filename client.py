import socket
import sys

#if we want to access the server started on another computer, we need to specify the private IP of that computer
#give it after the name of the program, otherwise the same computer is used
HOST = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
PORT = 9948

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#we are not hosting here but we are connecting
#we do not use bind here
client.connect((HOST, PORT))
#Here, we have only one socket, we connect and send with the same socket

client.send("Hello World!".encode('Utf-8'))

#print the received data consisting of 1024 bytes
print(client.recv(1024).decode('utf-8'))
client.close()
