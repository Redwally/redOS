import os
import sys
import time
import random
from driver import info

# Codes de couleurs ANSI pour reproduire fidèlement un vrai terminal Linux
C_RESET  = "\033[0m"
C_BOLD   = "\033[1m"
C_RED    = "\033[1;31m"
C_GREEN  = "\033[1;32m"
C_YELLOW = "\033[1;33m"
C_BLUE   = "\033[1;34m"
C_CYAN   = "\033[1;36m"
C_GRAY   = "\033[0;90m"

logo = r"""
 _______                 __  ______            
/       \               /  |/      \           
$$$$$$$  |  ______  ____$$ |/$$$$$$  |  _______ 
$$ |__$$ | /      \/    $$ |$$ |  $$ | /       |
$$    $$< /$$$$$$  |/$$$$$$$ |$$ |  $$ |/$$$$$$$/ 
$$$$$$$  |$$    $$ |$$ |  $$ |$$ |  $$ |$$      \ 
$$ |  $$ |$$$$$$$$/ $$ \__$$ |$$ \__$$ | $$$$$$  |
$$ |  $$ |$$       |$$    $$ |$$    $$/ /     $$/ 
$$/   $$/  $$$$$$$/  $$$$$$$/  $$$$$$/  $$$$$$$/  
"""

def get_terminal_size_safe():
    try:
        return os.get_terminal_size()
    except OSError:
        return os.terminal_size((80, 24))

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_centered(text_plain, text_colored=""):
    cols, _ = get_terminal_size_safe()
    if not text_colored:
        text_colored = text_plain
    padding = max(0, (cols - len(text_plain)) // 2)
    print(" " * padding + text_colored)

# Accumulateur de timestamp noyau dynamique [  X.XXXXXX]
class KernelLogger:
    def __init__(self):
        self.timestamp = 0.000000

    def log(self, text, delay=0.03):
        self.timestamp += random.uniform(0.001, 0.045)
        print(f"{C_GRAY}[{self.timestamp:10.6f}]{C_RESET} {text}")
        sys.stdout.flush()
        time.sleep(delay)

def print_status(status_type, message, delay=0.06):
    """Génère les messages au format systemd"""
    if status_type == "OK":
        tag = f"[{C_GREEN}  OK  {C_RESET}]"
    elif status_type == "INFO":
        tag = f"[{C_CYAN} INFO {C_RESET}]"
    elif status_type == "WARN":
        tag = f"[{C_YELLOW} WARN {C_RESET}]"
    
    print(f" {tag} {message}")
    sys.stdout.flush()
    time.sleep(delay)

def bios_post():
    """Phase 1 : BIOS / GRUB initialisation"""
    clear_screen()
    print("RedBIOS (C) 2026 RedOs Foundation, Inc.")
    print("BIOS Date 09/20/26 14:22:01 Ver: 08.00.16\n")
    print("CPU : RedCore(TM) i7-12700K @ 3.60GHz")
    print("Speed : 3600 MHz  Count : 12 Cores")
    print("Memory Test : 16384MB OK\n")
    print("Detecting Primary Master ... RedOs NVMe SSD 512GB")
    print("Detecting Primary Slave  ... None\n")
    print("Loading GRUB Bootloader...")
    time.sleep(1.2)
    clear_screen()

def boot():
    # 1. BIOS / POST
    bios_post()

    # 2. Kernel dmesg (Initialisation Matérielle)
    klog = KernelLogger()
    klog.log(f"Linux version {info.kernelversion} (build@redos-dev) (gcc 13.2.0) #1 SMP PREEMPT")
    klog.log("Command line: BOOT_IMAGE=/boot/vmlinuz root=UUID=7a3b-9c21 quiet rw")
    klog.log("x86/fpu: Supporting XSAVE feature 0x001: 'x87 floating point registers'")
    klog.log("e820: BIOS-provided physical RAM map initialized (16384 MB)")
    klog.log("ACPI: Core revision 20230628")
    klog.log("CPU0: Thermal monitoring enabled (TM1)")
    klog.log("pci 0000:00:00.0: [1022:1480] type 00 class 0x060000")
    klog.log("scsi host0: virtio-scsi")
    klog.log("nvme nvme0: pcie 0000:01:00.0 subsystem 144d:a801, serial S43BNX0R123456")
    klog.log(" nvme0n1: p1 p2 p3")
    klog.log("EXT4-fs (nvme0n1p2): mounted filesystem with ordered data mode. Quota mode: none.")
    klog.log("net eth0: Realtek RTL8111/8168/8411 PCI Express Gigabit Ethernet")
    klog.log("systemd[1]: Inserted module 'autofs4'")
    time.sleep(0.4)

    print()

    # 3. Systemd Services & Target Initialization
    print_status("INFO", "Initializing systemd 254.2-1-red...")
    print_status("OK", "Set hostname to <redos-node-01>")
    print_status("OK", "Started File System Check on /dev/nvme0n1p2")
    
    # Simulation contrôle disque
    print(f"       /dev/nvme0n1p2: clean, 241058/3932160 files, 2104821/15728640 blocks")
    time.sleep(0.3)

    print_status("OK", "Mounted /boot/efi (EFI System Partition)")
    print_status("OK", "Reached target Local File Systems")
    print_status("OK", "Starting Create Volatile Files and Directories...")
    print_status("OK", "Started Network Time Synchronization")
    print_status("OK", "Started Rule-based Manager for Device Events (udev)")
    print_status("OK", "Reached target Network (Pre)")
    print_status("OK", "Starting Network Configuration...")
    print_status("OK", "Started NetworkManager")
    print_status("OK", f"Link eth0: Interface UP - 1000Mbps/Full - IP: 192.168.1.42")
    print_status("OK", "Reached target Network")
    print_status("OK", "Started OpenSSH Server Daemon")
    print_status("OK", "Started Periodic Command Scheduler (cron)")
    print_status("OK", f"Started RedOs Core Service Manager v{info.RedOsversion}")
    print_status("OK", "Reached target System Initialization")
    print_status("OK", "Reached target Multi-User System")
    print_status("OK", "Reached target Graphical Interface / Shell")

    time.sleep(0.8)

    # 4. Écran de bienvenue et Terminal Login
    clear_screen()
    print("\n")
    show_center_logo()
    print("\n")

    welcome_p = "Welcome to RedOs Linux"
    welcome_c = f"Welcome to {C_RED}{C_BOLD}RedOs Linux{C_RESET}"
    
    sys_info_p = f"RedOs v{info.RedOsversion} (x86_64) -- Kernel {info.kernelversion}"
    sys_info_c = f"{C_GRAY}RedOs v{info.RedOsversion} (x86_64) -- Kernel {info.kernelversion}{C_RESET}"

    print_centered(welcome_p, welcome_c)
    print_centered(sys_info_p, sys_info_c)
    print("\n")
    
    # # Invite de connexion type TTY Linux
    # print(f"redos-node-01 tty1")
    # print(f"redos-node-01 login: ", end="")
    sys.stdout.flush()


def show_center_logo():
    for line in logo.strip("\n").split("\n"):
        print_centered(line, f"{C_RED}{line}{C_RESET}")