import socket

HOST = '0.0.0.0'   # listen di semua interface
PORT = 5050        # port server

# Buat socket TCP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Server berjalan di port {PORT} ...")

while True:
    conn, addr = server_socket.accept()
    print(f"Terhubung dengan {addr}")

    data = conn.recv(1024).decode()
    print("Dari client:", data)

    conn.sendall(data.encode())  # kirim balik (echo)
    conn.close()
