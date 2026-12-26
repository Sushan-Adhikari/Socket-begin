# First steps with sockets

My first server and client in Python, from November 2023. The client sends one message, the server prints it and answers.

```sh
git clone https://github.com/Sushan-Adhikari/Socket-begin
cd Socket-begin
python3 server.py               # prints its address
python3 client.py 192.168.1.20  # in a second terminal or on another computer, with that address
```

Without an address the client connects to the same computer. The messages are not encrypted.

The next step was a chat: [simple_chat_app](https://github.com/Sushan-Adhikari/simple_chat_app).
