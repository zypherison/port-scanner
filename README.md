# Port Scanner

A powerful multi-threaded network port scanner with banner grabbing capabilities. Quickly identify open ports and running services on target systems.

## Features

- 🚀 **Multi-threaded Scanning**: Fast scanning using concurrent threads
- 🔍 **Banner Grabbing**: Attempts to identify service versions
- 🎯 **Flexible Scanning Modes**:
  - Quick scan (common ports)
  - Full scan (all 65535 ports)
  - Custom port range
  - Single port scan
- 🖥️ **Multiple Interfaces**:
  - Command-line arguments
  - Interactive menu mode
- 📊 **Service Detection**: Identifies common services on open ports
- ⚡ **Customizable Settings**: Adjustable timeout, thread count, verbosity
- 📋 **Detailed Results**: Shows port, service name, and banner information

## Requirements

- Python 3.6 or higher
- No external dependencies (uses Python standard library)

## Installation

1. **Clone or download this repository**

2. **Navigate to the project directory:**
```bash
cd "Port Scanner"
```

3. **No additional installation needed**

## Usage

### Command-Line Mode

```bash
# Quick scan (common ports)
python scanner.py -t 192.168.1.1

# Scan specific port range
python scanner.py -t example.com -p 1-1000

# Scan single port
python scanner.py -t 192.168.1.1 -p 80

# Full port scan with 500 threads
python scanner.py -t 10.0.0.1 -p 1-65535 -T 500

# Verbose output
python scanner.py -t 192.168.1.1 -v

# Custom timeout
python scanner.py -t example.com -p 1-1000 --timeout 2
```

### Interactive Mode

```bash
python scanner.py -i
```

Interactive menu:
```
============================================================
        🔍 PORT SCANNER - INTERACTIVE MODE
============================================================

Options:
1. Full Port Scan (1-65535)
2. Common Ports Scan (Quick)
3. Custom Port Range Scan
4. Single Port Scan
5. Exit

Choose an option (1-5):
```

## Command-Line Arguments

```
usage: scanner.py [-h] [-t TARGET] [-p PORTS] [-T THREADS] [--timeout TIMEOUT] [-v] [-i]

Arguments:
  -h, --help            Show help message
  -t, --target TARGET   Target IP address or hostname
  -p, --ports PORTS     Port range: "80", "1-1000", or "common" (default: common)
  -T, --threads THREADS Number of threads (default: 100)
  --timeout TIMEOUT     Timeout in seconds (default: 1)
  -v, --verbose         Verbose output (show each port as scanned)
  -i, --interactive     Interactive mode
```

## Scanning Modes

### 1. Common Ports Scan (Quick)

Scans the 15 most common ports:
- 20, 21 (FTP)
- 22 (SSH)
- 23 (Telnet)
- 25 (SMTP)
- 53 (DNS)
- 80 (HTTP)
- 110 (POP3)
- 143 (IMAP)
- 443 (HTTPS)
- 445 (SMB)
- 3306 (MySQL)
- 3389 (RDP)
- 5432 (PostgreSQL)
- 8080 (HTTP Alt)

**Example:**
```bash
python scanner.py -t 192.168.1.1
```

### 2. Custom Port Range

Scan any range of ports:

**Example:**
```bash
python scanner.py -t example.com -p 20-1000
```

### 3. Full Port Scan

Scan all 65535 ports (takes longer):

**Example:**
```bash
python scanner.py -t 192.168.1.1 -p 1-65535 -T 500
```

### 4. Single Port

Check if specific port is open:

**Example:**
```bash
python scanner.py -t example.com -p 443
```

## Sample Output

```
======================================================================
                          🔍 PORT SCANNER
======================================================================
Target: example.com (93.184.216.34)
Port Range: 1-1000
Threads: 100
Started: 2026-02-01 10:30:15
======================================================================

======================================================================
                         📊 SCAN RESULTS
======================================================================

✅ Found 3 open port(s):

Port     Service              Banner/Info
----------------------------------------------------------------------
22       SSH                  SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5
80       HTTP                 HTTP/1.1 200 OK Server: nginx/1.18.0
443      HTTPS                HTTP/1.1 200 OK Server: nginx/1.18.0

======================================================================
Total ports scanned: 1000
Open ports: 3
Closed/Filtered: 997
Completed: 2026-02-01 10:30:45
======================================================================
```

## Common Ports Reference

| Port | Service | Description |
|------|---------|-------------|
| 20-21 | FTP | File Transfer Protocol |
| 22 | SSH | Secure Shell |
| 23 | Telnet | Telnet Protocol |
| 25 | SMTP | Simple Mail Transfer |
| 53 | DNS | Domain Name System |
| 80 | HTTP | Web Server |
| 110 | POP3 | Post Office Protocol |
| 143 | IMAP | Internet Message Access |
| 443 | HTTPS | Secure Web Server |
| 445 | SMB | Windows File Sharing |
| 3306 | MySQL | MySQL Database |
| 3389 | RDP | Remote Desktop |
| 5432 | PostgreSQL | PostgreSQL Database |
| 8080 | HTTP-Proxy | HTTP Alternate |

## Performance Tips

### Thread Count
- **Fast networks**: 200-500 threads
- **Normal networks**: 100-200 threads
- **Slow/unreliable networks**: 50-100 threads

### Timeout Settings
- **Local network**: 0.5-1 second
- **Internet hosts**: 1-2 seconds
- **Slow connections**: 2-5 seconds

### Port Range
- **Quick check**: Use common ports scan
- **Service discovery**: Scan 1-1000
- **Complete audit**: Scan 1-65535 (takes time)

## Use Cases

### 1. Network Security Audit
```bash
# Scan server for open ports
python scanner.py -t production-server.com -p 1-1000 -v
```

### 2. Service Discovery
```bash
# Find what services are running
python scanner.py -t 192.168.1.100 -p common
```

### 3. Firewall Testing
```bash
# Verify firewall rules
python scanner.py -t external-ip -p 80,443,22,3389
```

### 4. Web Server Check
```bash
# Check if web server is accessible
python scanner.py -t example.com -p 80,443,8080,8443
```

## Security & Legal Considerations

### ⚠️ Important Legal Notice

Port scanning can be considered:
- **Legal**: On your own networks and systems
- **Legal**: With explicit written permission
- **Illegal**: On networks/systems without authorization

### Best Practices

✅ **DO:**
- Scan your own networks and devices
- Get written permission before scanning
- Use for security auditing authorized systems
- Respect rate limits and network policies
- Scan during maintenance windows

❌ **DON'T:**
- Scan networks without permission
- Use for malicious purposes
- Scan critical systems during business hours
- Ignore abuse complaints
- Use excessive threads that could cause DoS

### Ethical Use

This tool is for:
- ✅ Network administration
- ✅ Security assessments (authorized)
- ✅ Personal network management
- ✅ Educational purposes
- ✅ Bug bounty programs (within scope)

## Troubleshooting

### "Could not resolve hostname"
- Check spelling of hostname
- Verify DNS is working
- Try using IP address instead

### "Connection timed out"
- Increase timeout value (--timeout 2)
- Check network connectivity
- Verify target is reachable (ping first)
- Firewall may be blocking

### Slow scanning
- Increase thread count (-T 200)
- Decrease timeout (--timeout 0.5)
- Scan smaller port ranges
- Check your network speed

### No ports found
- Target may have firewall
- Wrong IP/hostname
- Network connectivity issues
- All services may actually be closed

### "Permission denied"
- Some systems require admin rights
- Run with elevated privileges if needed
- Check local firewall settings

## Technical Details

### Scanning Method
- **Type**: TCP Connect scan
- **Protocol**: TCP/IP socket connections
- **Threading**: Python threading module
- **Queue**: Thread-safe queue for port distribution

### Banner Grabbing
- Attempts to read service banners
- HTTP requests for web servers
- Generic probe for other services
- Limited to 100 characters for display

### Performance
- **Threads**: Up to 500 concurrent threads
- **Speed**: ~1000 ports per second (varies by network)
- **Timeout**: Configurable per connection

## Project Structure

```
Port Scanner/
├── scanner.py           # Main CLI application
└── README.md          # This file
```
| Banner grab | Yes | Limited |

## Advanced Examples

### Scan multiple targets (bash)
```bash
for ip in 192.168.1.{1..10}; do
    python scanner.py -t $ip -p common
done
```

### Save results to file
```bash
python scanner.py -t example.com -p 1-1000 > scan_results.txt
```

### Quick web server check
```bash
python scanner.py -t example.com -p 80,443,8080,8443 -v
```

### Thorough scan with details
```bash
python scanner.py -t 192.168.1.100 -p 1-65535 -T 500 --timeout 1 -v
```

## Future Enhancements

Possible improvements:
- UDP port scanning
- OS fingerprinting
- Service version detection (more advanced)
- Output formats (JSON, XML, CSV)
- Stealth scanning techniques
- IPv6 support
- Scan profiles (web, database, common)
- Resume interrupted scans
- Integration with vulnerability databases

## Related Tools

- **nmap**: Industry standard port scanner
- **masscan**: Fastest port scanner
- **zmap**: Internet-wide scanner
- **netcat**: Network utility

## Contributing

Contributions welcome! Areas for improvement:
- Additional scanning techniques
- Better service detection
- Performance optimization
- More output formats
- GUI version

## License

This project is open-source and available for educational and authorized security testing purposes only.

## Disclaimer

- This tool is provided for educational and authorized testing only
- Users are responsible for complying with applicable laws
- Unauthorized port scanning may be illegal
- The authors are not responsible for misuse

## Support

For questions, issues, or contributions, please open an issue on the project repository.

---

**Remember:** Always get explicit permission before scanning networks or systems you don't own!
