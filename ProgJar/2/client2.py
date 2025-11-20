import socket
import threading

HOST = "127.0.0.1"
PORT = 5050

def listen(sock):
    while True:
        try:
            print(sock.recv(1024).decode())
        except:
            break

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

threading.Thread(target=listen, args=(client,), daemon=True).start()

print("Ketik pesan. Ketik: exit  untuk keluar")

while True:
    msg = input()
    client.send(msg.encode())

    if msg.lower() == "exit":
        client.close()
        break
