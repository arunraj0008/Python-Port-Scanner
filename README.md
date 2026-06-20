# Python Port Scanner

A simple command-line port scanner built in Python that scans a target IP/hostname across a specified port range, displays live results, and saves a full report to a text file.

## Features

- Scan any target IP address or hostname
- Custom port range input (e.g., 1–1000)
- Input validation (rejects invalid port numbers/ranges)
- Real-time scan progress printed to terminal
- Automatically saves results to `scan_results.txt`
- Graceful error handling for invalid input

## How It Works

The scanner uses Python's built-in `socket` module to attempt a TCP connection to each port in the given range:

- If the connection succeeds → the port is marked **OPEN**
- If the connection fails/times out → the port is marked **CLOSED**

This is the same core technique used by industry-standard tools like Nmap.

## Usage

```bash
python3 scanner.py
```

You'll be prompted to enter:
1. **Target IP or hostname** (e.g., `127.0.0.1`)
2. **Start port** (e.g., `1`)
3. **End port** (e.g., `1000`)

### Example

```
Enter target IP or hostname: 127.0.0.1
Enter start port: 1
Enter end port: 100

Scanning 127.0.0.1 from port 1 to 100...

Port 22: OPEN
Port 80: CLOSED
Port 443: CLOSED
...

Scan completed.
Results saved to scan_results.txt
```

## Output

Results are saved to `scan_results.txt` in the same directory, including the target, port range, and the status of every scanned port.

## ⚠️ Disclaimer

This tool is intended for **educational purposes and authorized security testing only**. Only scan systems you own or have explicit permission to test (e.g., `localhost`, your own home network, or designated lab environments like TryHackMe). Unauthorized port scanning of systems you don't own may be illegal.

## Planned Improvements

- Multi-threading for faster scans
- Banner grabbing to identify running services
- Command-line arguments (argparse) instead of interactive input
- Export results in JSON/CSV format

## Author

**Arun Raj** — Aspiring SOC Analyst | B.E. CSE (Cyber Security)
Built as part of a hands-on cybersecurity learning journey.

[TryHackMe Profile](https://tryhackme.com/p/arunneelakandan) · [LinkedIn](https://www.linkedin.com/in/arunraj-n-/)
