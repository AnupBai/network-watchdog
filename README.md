<div align="center">

# 🐕 Network Watchdog

**A small Python script that pings a host, resolves a domain and logs what it finds.**

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-555555)
![Dependencies](https://img.shields.io/badge/Dependencies-none-2ea44f)
![Wireshark](https://img.shields.io/badge/Analysis-Wireshark-1679A7?logo=wireshark&logoColor=white)

</div>

---

## ✨ Features

- 🖥️ Detects the operating system and picks the right `ping` flag (`-n` or `-c`)
- 📡 Sends 5 pings to `google.com`
- 🌐 Resolves `nitrkl.ac.in` to an IP address
- 📝 Saves the results to `watchdog_log.txt`
- 📦 Uses only the Python standard library

## ⚙️ How it works

```mermaid
flowchart LR
    A([Start]) --> B{Operating system?}
    B -->|Windows| C["ping -n 5"]
    B -->|Linux / macOS| D["ping -c 5"]
    C --> E[DNS lookup]
    D --> E
    E --> F[(watchdog_log.txt)]
```

## 🚀 Quick start

```bash
git clone https://github.com/AnupBai/network-watchdog.git
cd network-watchdog
python3 watchdog.py
```

> Each run overwrites `watchdog_log.txt`.

## 📋 Sample output

```text
--- google.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4004ms
rtt min/avg/max/mdev = 59.399/69.806/92.112/12.012 ms

====DNS RESOLUTION====
nitrkl.ac.in -->172.16.0.62
```

The full run is in [`watchdog_log.txt`](watchdog_log.txt).

## 🔬 Packet analysis

[`traffic.pcap`](traffic.pcap) is a capture of the network traffic, readable in Wireshark.

| Protocol | OSI layer | Role here | Wireshark filter |
|---|---|---|---|
| DNS | 7 (Application) | Turns domain names into IP addresses | `dns` |
| ICMP | 3 (Network) | Carries the ping requests and replies | `icmp` |
| ARP | Between 2 and 3 | Maps local IP addresses to MAC addresses | `arp` |

Short notes are in [`writeup.txt`](writeup.txt).

## 📁 Project structure

```text
network-watchdog/
├── watchdog.py        # the script
├── watchdog_log.txt   # sample log
├── traffic.pcap       # packet capture
├── writeup.txt        # observations
└── README.md
```
