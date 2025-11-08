from scapy.all import sniff
import pandas as pd

PACKET_LIMIT = 100
CSV_FILE = "live_feed.csv"
packet_data = []

def process_packet(packet):
    if packet.haslayer("IP"):
        ip_layer = packet["IP"]
        packet_data.append({
            "frame.len": len(packet),
            "ip.src": ip_layer.src,
            "ip.dst": ip_layer.dst
        })
        if len(packet_data) >= PACKET_LIMIT:
            pd.DataFrame(packet_data).to_csv(CSV_FILE, index=False)
            print(f"Saved {PACKET_LIMIT} packets to {CSV_FILE}")
            packet_data.clear()

if __name__ == "__main__":
    sniff(prn=process_packet, store=False)