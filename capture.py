from scapy.all import sniff, wrpcap

def capture_packets():
    packets = sniff(count=500)
    wrpcap("packets.pcap", packets)
    print("✅ Packets saved to packets.pcap")

if __name__ == "__main__":
    capture_packets()