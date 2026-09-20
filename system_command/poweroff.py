import os
import sys
import time
import random

# Codes de couleurs ANSI
C_RESET  = "\033[0m"
C_BOLD   = "\033[1m"
C_RED    = "\033[1;31m"
C_GREEN  = "\033[1;32m"
C_YELLOW = "\033[1;33m"
C_CYAN   = "\033[1;36m"
C_GRAY   = "\033[0;90m"


def description():
    return "Shut down the fake OS session."


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


class ShutdownLogger:
    def __init__(self, start_ts=184.210000):
        self.timestamp = start_ts

    def log(self, text, delay=0.03):
        self.timestamp += random.uniform(0.002, 0.025)
        print(f"{C_GRAY}[{self.timestamp:10.6f}]{C_RESET} {text}")
        sys.stdout.flush()
        time.sleep(delay)


def print_status(status_type, message, delay=0.05):
    """Génère les messages de fermeture au format systemd."""
    if status_type == "OK":
        tag = f"[{C_GREEN}  OK  {C_RESET}]"
    elif status_type == "INFO":
        tag = f"[{C_CYAN} INFO {C_RESET}]"
    elif status_type == "WARN":
        tag = f"[{C_YELLOW} WARN {C_RESET}]"

    print(f" {tag} {message}")
    sys.stdout.flush()
    time.sleep(delay)


def run(args):
    # 1. Message global d'arrêt envoyé aux terminaux (Wall broadcast)
    now = time.strftime("%a %Y-%m-%d %H:%M:%S")
    print(f"\n{C_RED}{C_BOLD}Broadcast message from root@redos-node-01 (tty1) ({now}):{C_RESET}\n")
    print("The system is going down for power-off NOW!\n")
    time.sleep(0.8)

    # 2. Fermeture séquentielle des démons et services (Systemd teardown)
    print_status("INFO", "Stopping system services...")

    services = [
        "Graphical Interface / Terminal Shell",
        "RedOs Core Service Manager",
        "OpenSSH Server Daemon",
        "Periodic Command Scheduler (cron)",
        "NetworkManager",
        "User Manager for UID 1000",
        "Network Time Synchronization",
        "Rule-based Manager for Device Events (udev)",
    ]

    for service in services:
        print_status("OK", f"Stopped {C_BOLD}{service}{C_RESET}")

    time.sleep(0.3)

    # 3. Démontage des systèmes de fichiers (Unmounting)
    print_status("INFO", "Unmounting file systems...")
    print_status("OK", "Unmounted /boot/efi")
    print_status("OK", "Deactivated swap /dev/nvme0n1p3")
    print_status("OK", "Unmounted / (Root File System)")
    print_status("OK", "Reached target Unmount All Filesystems")
    print_status("OK", "Reached target Power-Off")

    time.sleep(0.4)

    # 4. Message de fermeture du gestionnaire d'extinction
    print("\n[systemd-shutdown] Syncing filesystems and block devices.")
    print("[systemd-shutdown] Sending SIGTERM to remaining processes...")
    print("[systemd-shutdown] Sending SIGKILL to remaining processes...")
    print("[systemd-shutdown] Powering off.")
    time.sleep(0.5)

    # 5. Derniers messages du noyau & ACPI Poweroff
    klog = ShutdownLogger()
    klog.log("kvm: exiting hardware virtualization")
    klog.log("sd 0:0:0:0: [sda] Synchronizing SCSI cache")
    klog.log("sd 0:0:0:0: [sda] Stopping disk")
    klog.log("ACPI: Preparing to enter system sleep state S5")
    klog.log("reboot: Power down")

    time.sleep(0.8)
    clear_screen()
    sys.exit()