# 🛡️ ArpSpoof - DarkT MitM Framework

![Platform](https://img.shields.io/badge/Platform-Kali%20Linux-red?style=for-the-badge&logo=kali-linux)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)

Scapy tabanlı, çift taraflı ARP zehirleme ve veri yakalama (sniffing) aracı.

---

## 🛠️ 1. Kurulum (Installation)

Depoyu yerel makinenize çekmek ve gerekli kütüphaneleri yüklemek için aşağıdaki komutları kullanın:

```bash
# Depoyu klonlayın
git clone [https://github.com/DarkTOffical/ArpSpoof.git](https://github.com/DarkTOffical/ArpSpoof.git)

# Proje dizinine girin
cd ArpSpoof

# Kütüphaneleri yükleyin
sudo pip3 install -r requirements.txt

#---ÖN AYARLAR---
# IP Forwarding aktif etme
sudo sysctl -w net.ipv4.ip_forward=1
# Aracı başlat
sudo python3 bot.py
#AĞO DİNLE
sudo tcpdump -i eth0 -A | grep -Ei "GET|POST|Host:|user|pass"

⚠️ Yasal Uyarı: Bu araç tamamen eğitim ve yetkili sızma testi (Pentest) senaryoları için geliştirilmiştir. Yetkisiz ağlarda kullanılması yasal sorumluluk doğurabilir. Kullanıcı, yaptığı eylemlerden bizzat sorumludur.