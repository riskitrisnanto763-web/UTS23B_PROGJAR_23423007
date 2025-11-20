import socket
import threading
import time

HOST = "0.0.0.0"
PORT = 5000

clients = []

def handle_client(conn, addr):
    print(f"[TERHUBUNG] {addr}")
    clients.append(conn)

    try:
        while True:
            msg = conn.recv(1024)
            if not msg:
                break

            print(f"[PESAN dari {addr}] {msg.decode()}")

    except:
        pass

    print(f"[PUTUS] {addr}")
    clients.remove(conn)
    conn.close()


def server_broadcast():
    """Mengirim pesan otomatis setiap 5 detik"""
    while True:
        time.sleep(5)
        for c in clients:
            try:
                c.send(b"Ping dari server!")
            except:
                pass


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER JALAN] di port {PORT}")

    threading.Thread(target=server_broadcast, daemon=True).start()

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


if __name__ == "__main__":
    main()
