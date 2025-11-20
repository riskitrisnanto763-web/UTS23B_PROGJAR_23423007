import socket

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# -------------------------------
# Timeout 3 detik saat connect
# -------------------------------
client.settimeout(3)

try:
    client.connect((HOST, PORT))
    print("Terhubung ke server!")
except socket.timeout:
    print("Koneksi timeout! (saat connect)")
    client.close()
    exit()
except Exception as e:
    print("Error connect:", e)
    client.close()
    exit()

# -------------------------------
# Timeout 2 detik saat membaca
# -------------------------------
client.settimeout(2)

while True:
    try:
        data = client.recv(1024).decode()
        if not data:
            print("Server menutup koneksi.")
            break

        print("Dari server :", data)

    except socket.timeout:
        print("Koneksi timeout! (saat membaca data)")
        break

    except Exception as e:
        print("Error:", e)
        break

client.close()
