from scapy.all import *

pkt = IP(src="1.2.3.4", dst="127.0.0.1") / ICMP()
send(pkt, verbose=True)
print("已发送")