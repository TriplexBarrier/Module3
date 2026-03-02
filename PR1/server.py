import socket 
import threading

HOST = '127.0.0.1'  # Локальний хост
PORT = 12345        # Порт сервера
clients = []        # Список підключених клієнтів

def handle_client(client_socket, addr):
    print(f"[+] Підключено: {addr}")
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(f"[{addr}] {message}")
            broadcast(message, client_socket)
        except:
            break
    clients.remove(client_socket)
    client_socket.close()
    print(f"[-] Відключено: {addr}")

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                clients.remove(client)

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"Сервер запущено на {HOST}:{PORT}")

    while True:
        client_socket, addr = server_socket.accept()
        clients.append(client_socket)
        threading.Thread(target=handle_client, args=(client_socket, addr), daemon=True).start()

if __name__ == "__main__":
    start_server()
