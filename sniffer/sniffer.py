import socket
import struct
from datetime import datetime

def mac(addr):
    return ':'.join('%02x' % b for b in addr)

def ipv4(addr):
    return '.'.join(map(str, addr))

sock = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(3))

print("Network Sniffer Started (CTRL+C to stop)\n")

while True:
    raw_data, _ = sock.recvfrom(65536)
    dest, src, proto = struct.unpack('!6s6sH', raw_data[:14])
    proto = socket.htons(proto)

    if proto == 8:
        ip_header = raw_data[14:34]
        ttl, protocol, src_ip, dst_ip = struct.unpack('!8xBB2x4s4s', ip_header)

        print(f"Time: {datetime.now()}")
        print(f"Source MAC: {mac(src)}")
        print(f"Destination MAC: {mac(dest)}")
        print(f"Source IP: {ipv4(src_ip)}")
        print(f"Destination IP: {ipv4(dst_ip)}")
        print(f"Protocol: {protocol}, TTL: {ttl}")
        print("-" * 40)
