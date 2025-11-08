from scapy.all import rdpcap
import pandas as pd

def convert_pcap_to_csv():
    packets = rdpcap("packets.pcap")
    data = []
    for pkt in packets:
        if pkt.haslayer("IP"):
            print(f"Found IP packet: {pkt['IP'].src} → {pkt['IP'].dst}")
            data.append({
                "frame.len": len(pkt),
                "ip.src": pkt["IP"].src,
                "ip.dst": pkt["IP"].dst
            })
    if data:
        pd.DataFrame(data).to_csv("results.csv", index=False)
        print("✅ Converted to results.csv")
    else:
        print("⚠️ No IP packets found in packets.pcap")

if __name__ == "__main__":
    convert_pcap_to_csv()