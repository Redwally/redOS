from ping3 import ping, verbose_ping, socket

def run(args):
    if not args or args[0] == "":
        print("Usage: ping <host>")
        return
    
    host = args[0]
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        print(f"Impossible de trouver l'hôte {host}. Vérifiez le nom et réessayez.")
        return

    print(f"Envoi d’une requête 'ping' sur {host} [{ip}] avec 32 octets de données :\n")

    count = 4
    delays = []
    lost = 0

    for i in range(count):
        try:
            delay = ping(ip, size=32, timeout=1)
            if delay is None:
                print("Délai d’attente de la demande dépassé.")
                lost += 1
            else:
                delay_ms = round(delay * 1000)
                print(f"Réponse de {ip} : octets=32 temps={delay_ms} ms TTL=57")
                delays.append(delay_ms)
        except Exception:
            print("Erreur de ping.")
            lost += 1

    print("\nStatistiques Ping pour {}:".format(ip))
    print(f"    Paquets : envoyés = {count}, reçus = {count - lost}, perdus = {lost} (perte {(lost / count) * 100:.0f}%)")

    if delays:
        print("Durée approximative des boucles en millisecondes :")
        print(f"    Minimum = {min(delays)}ms, Maximum = {max(delays)}ms, Moyenne = {sum(delays)//len(delays)}ms")

def help():
    print("Send ICMP packets to a host and measure response time.")
    print("Usage: ping <host>")
    print("Example: ping google.com")
