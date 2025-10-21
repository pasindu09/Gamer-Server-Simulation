import socket
import time
import random
from datetime import datetime

#UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_socket.bind(("127.0.0.1", 9000))

print("UDP server with simulated latency & packet loss is running...\n")

packet_count = 0  

while True:
    data, addr = server_socket.recvfrom(1024)
    packet_count += 1

    #Simulate packet loss (20% chance)
    if random.random() < 0.2:
        print(f"❌ DROPPED packet #{packet_count} from {addr}")
        continue  # Do NOT respond, pretend packet never arrived

    #Simulate latency (20ms to 100ms delay)
    artificial_delay = random.uniform(0.02, 0.1)
    time.sleep(artificial_delay)

    #loggin
    recv_time = time.time()
    readable_time = datetime.fromtimestamp(recv_time).strftime("%Y-%m-%d %H:%M:%S.%f")

    message = data.decode()

 
    print(
        f"#{packet_count} | {readable_time} | From {addr} "
        f"| Data: {message} | Delay simulated: {artificial_delay*1000:.1f} ms"
    )

    server_socket.sendto(f"ACK #{packet_count}".encode(), addr)
