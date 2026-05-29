# 网络协议攻防实验
广州大学 | 信息安全技术实验 | 网络协议攻防

## 实验信息
- 学院：数学与信息科学学院
- 专业：信安231
- 实验环境：Windows 11 + Scapy + Wireshark + HK Telnet Server
- 实验日期：2026-05-21

## 实验目的
1. 理解基于网络协议的攻击原理
2. 掌握常见网络协议攻击方法（IP伪造、SYN Flood、TCP RST攻击）
3. 掌握TCP攻击包的构造、发送与验证方法

## 实验内容
1. 伪造 IP 数据包（Scapy 构造）
2. SYN Flood 拒绝服务攻击
3. TCP RST 会话重置攻击（验证滑动窗口规则）
4. Telnet 明文协议安全分析

## 实验结论
- IP层无源地址校验，可任意伪造源IP地址
- SYN Flood攻击可耗尽服务器半连接队列，导致拒绝服务
- TCP RST攻击成功条件：伪造的序列号必须落在接收方的滑动窗口内
- Telnet协议明文传输，无会话加密与身份绑定，极易被劫持与断开

## 使用方法
```bash
# 安装依赖
pip install scapy

# 运行实验
python code/test1.py
python code/test2.py
python code/test3-1.py
python code/test3-2.py
python code/test3-3.py

## 实验代码示例
### 1. 伪造IP数据包（`code/test1.py`）
```python
from scapy.all import *

def main():
    # 构造伪造IP + ICMP包
    pkt = IP(src="1.2.3.4", dst="127.0.0.1") / ICMP()
    send(pkt, verbose=True)
    print("[+] 伪造IP数据包发送完成")

if __name__ == "__main__":
    main()