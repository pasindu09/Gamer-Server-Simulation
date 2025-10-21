import socket
import time


client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client_socket.settimeout(0.5)

server_addr = ("127.0.0.1", 9000)

seq = 0 

while True:
    seq += 1
    msg = f"Auto Packet #{seq}"
    send_time = time.time()  # Track when packet was sent

    #Sending packet to the server
    client_socket.sendto(msg.encode(), server_addr)

    try:
        response, _ = client_socket.recvfrom(1024)
        latency = (time.time() - send_time) * 1000  
        print(f" {response.decode()} | Measured Latency: {latency:.1f} ms")
    except socket.timeout:
        #If no response → packet was lost
        print(f"❌ Packet #{seq} lost (timeout)")

    # Send ~20 packets per second (like a game tick rate)
    time.sleep(0.05)
