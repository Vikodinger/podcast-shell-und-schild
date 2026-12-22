"""Erzeugt eine harmlose, künstliche Übungs-Capture für Folge 07.

Die Datei zeigt normales ARP in einem Host-only-Labor (192.168.56.0/24)
und anschließend eine gefälschte ARP-Antwort eines Angreifers. Es werden
keine echten Pakete gesendet; alles landet nur in der PCAP-Datei.
"""

from pathlib import Path
from scapy.all import ARP, Ether, ICMP, IP, Raw, wrpcap

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "material" / "folge-07-arp-spoofing.pcap"

VICTIM_IP = "192.168.56.101"
VICTIM_MAC = "02:00:00:00:00:01"
GATEWAY_IP = "192.168.56.1"
GATEWAY_MAC = "02:00:00:00:00:fe"
ATTACKER_MAC = "02:00:00:00:00:66"

packets = []


def add(pkt, t):
    pkt.time = t
    packets.append(pkt)


# 1) Opfer fragt per ARP nach dem Gateway.
add(
    Ether(src=VICTIM_MAC, dst="ff:ff:ff:ff:ff:ff")
    / ARP(
        op=1,
        hwsrc=VICTIM_MAC,
        psrc=VICTIM_IP,
        hwdst="00:00:00:00:00:00",
        pdst=GATEWAY_IP,
    ),
    1.000,
)

# 2) Das echte Gateway antwortet.
add(
    Ether(src=GATEWAY_MAC, dst=VICTIM_MAC)
    / ARP(
        op=2,
        hwsrc=GATEWAY_MAC,
        psrc=GATEWAY_IP,
        hwdst=VICTIM_MAC,
        pdst=VICTIM_IP,
    ),
    1.002,
)

# 3) Wenig später fragt das Opfer erneut.
add(
    Ether(src=VICTIM_MAC, dst="ff:ff:ff:ff:ff:ff")
    / ARP(
        op=1,
        hwsrc=VICTIM_MAC,
        psrc=VICTIM_IP,
        hwdst="00:00:00:00:00:00",
        pdst=GATEWAY_IP,
    ),
    6.000,
)

# 4) Das echte Gateway antwortet erneut.
add(
    Ether(src=GATEWAY_MAC, dst=VICTIM_MAC)
    / ARP(
        op=2,
        hwsrc=GATEWAY_MAC,
        psrc=GATEWAY_IP,
        hwdst=VICTIM_MAC,
        pdst=VICTIM_IP,
    ),
    6.002,
)

# 5) Der Angreifer behauptet, das Gateway zu sein (gefälschte ARP-Antwort).
add(
    Ether(src=ATTACKER_MAC, dst=VICTIM_MAC)
    / ARP(
        op=2,
        hwsrc=ATTACKER_MAC,
        psrc=GATEWAY_IP,
        hwdst=VICTIM_MAC,
        pdst=VICTIM_IP,
    ),
    9.000,
)

# 6) Das Opfer schickt ein ICMP-Paket an das Gateway – Ethernet-Ziel ist
#    aber bereits die MAC des Angreifers (vergifteter ARP-Cache).
icmp_request = IP(src=VICTIM_IP, dst=GATEWAY_IP) / ICMP(id=4242, seq=1) / Raw(b"Hallo Gateway")
add(Ether(src=VICTIM_MAC, dst=ATTACKER_MAC) / icmp_request, 10.000)

# 7) Der Angreifer leitet die Anfrage an das echte Gateway weiter.
add(Ether(src=ATTACKER_MAC, dst=GATEWAY_MAC) / icmp_request, 10.001)

# 8) Das Gateway antwortet an den Angreifer.
icmp_reply = IP(src=GATEWAY_IP, dst=VICTIM_IP) / ICMP(type=0, id=4242, seq=1) / Raw(b"Hallo Gateway")
add(Ether(src=GATEWAY_MAC, dst=ATTACKER_MAC) / icmp_reply, 10.003)

# 9) Der Angreifer leitet die Antwort an das Opfer weiter.
add(Ether(src=ATTACKER_MAC, dst=VICTIM_MAC) / icmp_reply, 10.004)

OUT.parent.mkdir(parents=True, exist_ok=True)
wrpcap(str(OUT), packets)
print(f"{OUT} geschrieben ({len(packets)} Pakete)")
