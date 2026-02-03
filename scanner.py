import socket
import threading
from queue import Queue
from datetime import datetime
import sys
import argparse

# Common port services dictionary
COMMON_PORTS = {
    20: "FTP-DATA", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 67: "DHCP", 68: "DHCP", 69: "TFTP", 80: "HTTP",
    110: "POP3", 119: "NNTP", 123: "NTP", 135: "MSRPC", 137: "NetBIOS",
    138: "NetBIOS", 139: "NetBIOS", 143: "IMAP", 161: "SNMP", 162: "SNMP-TRAP",
    389: "LDAP", 443: "HTTPS", 445: "SMB", 465: "SMTPS", 514: "Syslog",
    587: "SMTP", 636: "LDAPS", 993: "IMAPS", 995: "POP3S", 1080: "SOCKS",
    1433: "MSSQL", 1521: "Oracle", 1723: "PPTP", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 5900: "VNC", 6379: "Redis", 8080: "HTTP-Proxy",
    8443: "HTTPS-Alt", 27017: "MongoDB"
}

class PortScanner:
    """A multi-threaded port scanner with advanced features."""
    
    def __init__(self, target, start_port, end_port, timeout=1, threads=100, verbose=False):
        self.target = target
        self.start_port = start_port
        self.end_port = end_port
        self.timeout = timeout
        self.num_threads = threads
        self.verbose = verbose
        self.open_ports = []
        self.closed_count = 0
        self.scanned_count = 0
        self.lock = threading.Lock()
        
    def scan_port(self, port):
        """Scan a single port on the target."""
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(self.timeout)
        
        try:
            result = sock.connect_ex((self.target, port))
            if result == 0:
                service = self.get_service(port)
                banner = self.grab_banner(sock, port)
                
                with self.lock:
                    self.open_ports.append({
                        'port': port,
                        'service': service,
                        'banner': banner
                    })
                    
                if self.verbose:
                    print(f"✅ Port {port} ({service}) - OPEN{' - ' + banner if banner else ''}")
            else:
                with self.lock:
                    self.closed_count += 1
        except socket.gaierror:
            with self.lock:
                print(f"❌ Hostname could not be resolved.")
                sys.exit()
        except socket.error:
            with self.lock:
                self.closed_count += 1
        finally:
            sock.close()
            with self.lock:
                self.scanned_count += 1
    
    def grab_banner(self, sock, port):
        """Try to grab service banner."""
        try:
            sock.settimeout(0.5)
            # Try HTTP request for web servers
            if port in [80, 443, 8080, 8443]:
                sock.send(b"GET / HTTP/1.1\r\nHost: target\r\n\r\n")
            else:
                sock.send(b"\r\n")
            
            banner = sock.recv(1024).decode('utf-8', errors='ignore').strip()
            return banner[:100] if banner else None  # Limit banner length
        except:
            return None
    
    def get_service(self, port):
        """Get service name for port."""
        if port in COMMON_PORTS:
            return COMMON_PORTS[port]
        
        try:
            return socket.getservbyport(port)
        except:
            return "Unknown"
    
    def worker(self, queue):
        """Worker thread to process ports from queue."""
        while not queue.empty():
            port = queue.get()
            self.scan_port(port)
            queue.task_done()
    
    def scan(self):
        """Start the port scanning process."""
        # Resolve hostname
        try:
            target_ip = socket.gethostbyname(self.target)
        except socket.gaierror:
            print(f"❌ Error: Could not resolve hostname '{self.target}'")
            return None
        
        # Print header
        print("\n" + "="*70)
        print("🔍 PORT SCANNER".center(70))
        print("="*70)
        print(f"Target: {self.target} ({target_ip})")
        print(f"Port Range: {self.start_port}-{self.end_port}")
        print(f"Threads: {self.num_threads}")
        print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\n")
        
        # Create queue and add ports
        port_queue = Queue()
        for port in range(self.start_port, self.end_port + 1):
            port_queue.put(port)
        
        # Create and start threads
        threads = []
        for _ in range(min(self.num_threads, port_queue.qsize())):
            thread = threading.Thread(target=self.worker, args=(port_queue,))
            thread.daemon = True
            thread.start()
            threads.append(thread)
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        return self.display_results(target_ip)
    
    def display_results(self, target_ip):
        """Display scan results."""
        print("\n" + "="*70)
        print("📊 SCAN RESULTS".center(70))
        print("="*70)
        
        if self.open_ports:
            self.open_ports.sort(key=lambda x: x['port'])
            
            print(f"\n✅ Found {len(self.open_ports)} open port(s):\n")
            print(f"{'Port':<8} {'Service':<20} {'Banner/Info':<40}")
            print("-"*70)
            
            for port_info in self.open_ports:
                port = port_info['port']
                service = port_info['service']
                banner = port_info['banner'] or "No banner"
                print(f"{port:<8} {service:<20} {banner:<40}")
        else:
            print("\n❌ No open ports found.")
        
        print("\n" + "="*70)
        print(f"Total ports scanned: {self.scanned_count}")
        print(f"Open ports: {len(self.open_ports)}")
        print(f"Closed/Filtered: {self.closed_count}")
        print(f"Completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\n")
        
        return self.open_ports

def scan_common_ports(target, timeout=1, threads=100, verbose=False):
    """Quick scan of most common ports."""
    common = [20, 21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080]
    
    print(f"🔍 Quick scan of {len(common)} most common ports...")
    
    scanner = PortScanner(target, min(common), max(common), timeout, threads, verbose)
    # Override port range to scan only common ports
    scanner.start_port = min(common)
    scanner.end_port = max(common)
    
    # Custom scan for specific ports
    port_queue = Queue()
    for port in common:
        port_queue.put(port)
    
    threads_list = []
    for _ in range(min(threads, len(common))):
        thread = threading.Thread(target=scanner.worker, args=(port_queue,))
        thread.daemon = True
        thread.start()
        threads_list.append(thread)
    
    for thread in threads_list:
        thread.join()
    
    return scanner.display_results(socket.gethostbyname(target))

def validate_ip(ip):
    """Validate IP address format."""
    try:
        socket.inet_aton(ip)
        return True
    except socket.error:
        return False

def validate_port_range(start, end):
    """Validate port range."""
    if not (1 <= start <= 65535 and 1 <= end <= 65535):
        return False, "Ports must be between 1 and 65535"
    if start > end:
        return False, "Start port must be less than or equal to end port"
    return True, ""

def interactive_mode():
    """Run scanner in interactive mode."""
    print("\n" + "="*70)
    print("🔍 PORT SCANNER - INTERACTIVE MODE".center(70))
    print("="*70 + "\n")
    
    while True:
        print("Options:")
        print("1. Full Port Scan (1-65535)")
        print("2. Common Ports Scan (Quick)")
        print("3. Custom Port Range Scan")
        print("4. Single Port Scan")
        print("5. Exit")
        
        choice = input("\nChoose an option (1-5): ").strip()
        
        if choice == "5":
            print("\n👋 Goodbye!")
            break
        
        # Get target
        target = input("Enter target IP or hostname: ").strip()
        if not target:
            print("❌ Target cannot be empty.\n")
            continue
        
        # Get options
        verbose = input("Verbose output? (y/n, default=n): ").strip().lower() == 'y'
        
        try:
            if choice == "1":
                threads = int(input("Number of threads (default=200): ").strip() or "200")
                timeout = float(input("Timeout in seconds (default=1): ").strip() or "1")
                scanner = PortScanner(target, 1, 65535, timeout, threads, verbose)
                scanner.scan()
            
            elif choice == "2":
                threads = int(input("Number of threads (default=50): ").strip() or "50")
                timeout = float(input("Timeout in seconds (default=1): ").strip() or "1")
                scan_common_ports(target, timeout, threads, verbose)
            
            elif choice == "3":
                start = int(input("Start port: ").strip())
                end = int(input("End port: ").strip())
                
                valid, msg = validate_port_range(start, end)
                if not valid:
                    print(f"❌ {msg}\n")
                    continue
                
                threads = int(input("Number of threads (default=100): ").strip() or "100")
                timeout = float(input("Timeout in seconds (default=1): ").strip() or "1")
                scanner = PortScanner(target, start, end, timeout, threads, verbose)
                scanner.scan()
            
            elif choice == "4":
                port = int(input("Port number: ").strip())
                if not (1 <= port <= 65535):
                    print("❌ Port must be between 1 and 65535.\n")
                    continue
                
                timeout = float(input("Timeout in seconds (default=2): ").strip() or "2")
                scanner = PortScanner(target, port, port, timeout, 1, True)
                scanner.scan()
            
            else:
                print("❌ Invalid option.\n")
                continue
                
        except ValueError as e:
            print(f"❌ Invalid input: {e}\n")
        except KeyboardInterrupt:
            print("\n\n⚠️  Scan interrupted by user.\n")
        except Exception as e:
            print(f"❌ Error: {e}\n")

def main():
    """Main function with argument parsing."""
    parser = argparse.ArgumentParser(
        description="Multi-threaded port scanner with banner grabbing",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scanner.py -t 192.168.1.1                    # Quick scan common ports
  python scanner.py -t example.com -p 1-1000          # Scan ports 1-1000
  python scanner.py -t 192.168.1.1 -p 80              # Scan single port
  python scanner.py -t 10.0.0.1 -p 1-65535 -T 500    # Full scan with 500 threads
  python scanner.py -i                                # Interactive mode
        """
    )
    
    parser.add_argument('-t', '--target', help='Target IP address or hostname')
    parser.add_argument('-p', '--ports', help='Port range (e.g., 1-1000, 80, or "common")', default='common')
    parser.add_argument('-T', '--threads', type=int, help='Number of threads (default: 100)', default=100)
    parser.add_argument('--timeout', type=float, help='Timeout in seconds (default: 1)', default=1)
    parser.add_argument('-v', '--verbose', action='store_true', help='Verbose output')
    parser.add_argument('-i', '--interactive', action='store_true', help='Interactive mode')
    
    args = parser.parse_args()
    
    # Interactive mode
    if args.interactive:
        interactive_mode()
        return
    
    # Command-line mode requires target
    if not args.target:
        parser.print_help()
        return
    
    try:
        # Parse port range
        if args.ports.lower() == 'common':
            scan_common_ports(args.target, args.timeout, args.threads, args.verbose)
        elif '-' in args.ports:
            start, end = map(int, args.ports.split('-'))
            valid, msg = validate_port_range(start, end)
            if not valid:
                print(f"❌ {msg}")
                return
            scanner = PortScanner(args.target, start, end, args.timeout, args.threads, args.verbose)
            scanner.scan()
        else:
            port = int(args.ports)
            if not (1 <= port <= 65535):
                print("❌ Port must be between 1 and 65535")
                return
            scanner = PortScanner(args.target, port, port, args.timeout, 1, True)
            scanner.scan()
    
    except ValueError:
        print("❌ Invalid port format. Use: 80, 1-1000, or 'common'")
    except KeyboardInterrupt:
        print("\n\n⚠️  Scan interrupted by user.")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
