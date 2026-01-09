
import socket
import time

try:
    print("Connecting to 44818...")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(('127.0.0.1', 44818))
    print("Connected! Sending dummy byte...")
    s.send(b'\x00')
    time.sleep(1)
    s.close()
    print("Closed.")
except Exception as e:
    print(f"Error: {e}")
