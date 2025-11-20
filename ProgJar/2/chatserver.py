import socket
import threading

HOST = "0.0.0.0"
PORT = 5050

clients = {}
client_counter = 1

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            try:
                client.send(message.encode())
            except:
                client.close()
                clients.pop(client, None)

def handle_client(client_socket, addr):
    global client_counter

    client_id = f"Client{client_counter}"
    clients[client_socket] = client_id
    client_counter += 1

    print(f"[TERHUBUNG] {client_id} dari {addr}")
    broadcast(f"[SERVER] {client_id} masuk ke chat.", client_socket)

    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break

            msg = data.decode()

            if msg.lower() == "exit":
                print(f"[PUTUS] {client_id} (keluar sendiri)")
                broadcast(f"[SERVER] {client_id} keluar.", client_socket)
                break

            print(f"[{client_id}] {msg}")
            broadcast(f"[{client_id}] {msg}", client_socket)

        except ConnectionResetError:
            print(f"[PUTUS] {client_id} (putus mendadak)")
            break

        except:
            break

    clients.pop(client_socket, None)
    client_socket.close()
    print(f"[SELESAI] Koneksi {client_id} ditutup.")

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER] berjalan di port {PORT}")

    while True:
        client_socket, addr = server.accept()
        threading.Thread(target=handle_client, args=(client_socket, addr), daemon=True).start()

# WAJIB DIPANGGIL
start_server()
