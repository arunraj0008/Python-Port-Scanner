import socket

target = input("Enter target IP or hostname: ")

try:
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))

    if start_port < 1 or end_port > 65535:
        print("Port numbers must be between 1 and 65535.")

    elif start_port > end_port:
        print("Start port cannot be greater than end port.")

    else:
        print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

        with open("scan_results.txt", "w") as file:
            file.write(f"Port Scan Results for {target}\n")
            file.write(f"Port range: {start_port}-{end_port}\n")
            file.write("-" * 30 + "\n")

            for port in range(start_port, end_port + 1):
                scanner = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                scanner.settimeout(1)

                result = scanner.connect_ex((target, port))

                if result == 0:
                    status = "OPEN"
                else:
                    status = "CLOSED"

                print(f"Port {port}: {status}")
                file.write(f"Port {port}: {status}\n")

                scanner.close()

        print("\nScan completed.")
        print("Results saved to scan_results.txt")

except ValueError:
    print("Invalid input. Please enter port numbers only.")
