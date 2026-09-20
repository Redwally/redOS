import socket
import time
import math
from ping3 import ping


def description():
    return "Send ICMP echo requests to a host to check connectivity."


def run(args):
    if not args or not args[0]:
        print("ping: usage error: Destination address required")
        return

    host = args[0]
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print(f"ping: {host}: Name or service not known")
        return

    # En-tête standard Linux (56 octets utiles + 8 octets d'en-tête ICMP)
    print(f"PING {host} ({ip}) 56(84) bytes of data.")

    count = 4
    delays = []
    lost = 0
    start_total_time = time.time()

    for i in range(count):
        if i > 0:
            time.sleep(1) # Intervalle de 1 seconde comme sur Linux

        try:
            # ping3 renvoie le délai en secondes ou None/False en cas de délai dépassé
            delay = ping(ip, unit='s', timeout=2)

            if delay is None or delay is False:
                print(f"Request timeout for icmp_seq {i + 1}")
                lost += 1
            else:
                delay_ms = delay * 1000
                delays.append(delay_ms)
                print(f"64 bytes from {ip}: icmp_seq={i + 1} ttl=117 time={delay_ms:.2f} ms")
        except Exception:
            print(f"Request timeout for icmp_seq {i + 1}")
            lost += 1

    total_time_ms = round((time.time() - start_total_time) * 1000)
    loss_percentage = int((lost / count) * 100)

    
    print(f"\n--- {host} ping statistics ---")
    print(f"{count} packets transmitted, {count - lost} received, {loss_percentage}% packet loss, time {total_time_ms}ms")

    if delays:
        min_d = min(delays)
        avg_d = sum(delays) / len(delays)
        max_d = max(delays)
        
        
        variance = sum((x - avg_d) ** 2 for x in delays) / len(delays)
        mdev = math.sqrt(variance)

        print(f"rtt min/avg/max/mdev = {min_d:.3f}/{avg_d:.3f}/{max_d:.3f}/{mdev:.3f} ms")

def help():
    print("Send ICMP ECHO_REQUEST to network hosts.")
    print("Usage: ping <host>")
    print("Example: ping google.com")