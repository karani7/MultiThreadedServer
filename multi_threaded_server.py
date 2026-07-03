import socket
import threading

# Shared global counter and a lock to protect it across threads
counter = 0
counter_lock = threading.Lock()


def handle_client(conn, addr):
    thread_id = threading.get_ident()
    thread_name = threading.current_thread().name
    print(f"[thread_id={thread_id} | {thread_name}] Connected by {addr}")

    global counter

    while True:
        data = conn.recv(1024)
        if not data:
            break

        print(f"[thread_id={thread_id}] Received from {addr}: {data.decode()}")

        # Protect shared state with a lock
        with counter_lock:
            counter += 1
            current = counter

        print(f"[thread_id={thread_id}] counter={current}")

        conn.sendall(data)  # echo back

    conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 9091))
    server.listen()
    print("Server listening on port 9091...")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


if __name__ == "__main__":
    main()

