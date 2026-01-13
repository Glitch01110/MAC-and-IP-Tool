# 🔧 Professional Network Configuration Tool

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Linux-lightgrey)
![License](https://img.shields.io/badge/License-Educational-green)

A professional Python script that allows you to **change MAC addresses, IPv4, and IPv6 addresses** of any network interface on **Windows and Linux systems** using the command line.

This tool is designed for **educational, security, and penetration testing purposes**.

---

## 🚀 Features

- ✅ Change **MAC address** of any network interface
- ✅ Change **IPv4 address** with optional subnet mask
- ✅ Change **IPv6 address**
- ✅ Display current network configuration (MAC, IPv4, IPv6)
- ✅ Verify changes after modification
- ✅ Cross-platform support (Windows & Linux)
- ✅ Input validation for all addresses
- ✅ Colored terminal output for better readability
- ✅ Professional error handling
- ✅ Simple and user-friendly CLI
- ✅ Clean, readable, and well-structured code

**Useful for:**
- Penetration Testing
- Privacy protection
- Network security labs
- Ethical hacking practice
- Network configuration management

---

## 🛠️ Requirements

### Windows
- Windows Operating System
- Python 3.x
- Administrator privileges
- Built-in `netsh` command

### Linux
- Linux Operating System
- Python 3.x
- Root privileges (sudo)
- `ifconfig` command

**Install required tools on Linux if missing:**
```bash
sudo apt update
sudo apt install net-tools
```

---

## 📌 Usage

### Basic Syntax
```bash
python MAC_Addres_Tool.py -i <interface> [options]
```

### Options
- `-i, --interface` : Network interface name (required)
  - Linux: `eth0`, `wlan0`, etc.
  - Windows: `"Ethernet"`, `"Wi-Fi"`, etc.
- `-m, --mac` : New MAC address (format: `XX:XX:XX:XX:XX:XX`)
- `-4, --ipv4` : New IPv4 address (format: `X.X.X.X`)
- `-n, --netmask` : Subnet mask for IPv4 (format: `X.X.X.X`)
- `-6, --ipv6` : New IPv6 address
- `-s, --show` : Show current configuration only (no modifications)
- `-h, --help` : Show help message

---

## 🔎 Examples

### Show current configuration
```bash
# Linux
sudo python3 MAC_Addres_Tool.py -i eth0 -s

# Windows (Run as Administrator)
python MAC_Addres_Tool.py -i "Ethernet" -s
```

### Change MAC address only
```bash
# Linux
sudo python3 MAC_Addres_Tool.py -i eth0 -m 00:11:22:33:44:55

# Windows
python MAC_Addres_Tool.py -i "Ethernet" -m 00:11:22:33:44:55
```

### Change IPv4 address with subnet mask
```bash
# Linux
sudo python3 MAC_Addres_Tool.py -i eth0 -4 192.168.1.100 -n 255.255.255.0

# Windows
python MAC_Addres_Tool.py -i "Ethernet" -4 192.168.1.100 -n 255.255.255.0
```

### Change IPv6 address
```bash
# Linux
sudo python3 MAC_Addres_Tool.py -i eth0 -6 2001:0db8::1

# Windows
python MAC_Addres_Tool.py -i "Ethernet" -6 2001:0db8::1
```

### Change multiple addresses at once
```bash
# Linux
sudo python3 MAC_Addres_Tool.py -i eth0 -m 00:11:22:33:44:55 -4 192.168.1.100 -6 2001:0db8::1

# Windows
python MAC_Addres_Tool.py -i "Ethernet" -m 00:11:22:33:44:55 -4 192.168.1.100 -n 255.255.255.0
```

---

## 🧠 How It Works

1. Parses command-line arguments using `argparse`
2. Validates all input addresses (MAC, IPv4, IPv6)
3. Detects the operating system (Windows/Linux)
4. Reads the current network configuration
5. Displays current settings (MAC, IPv4, IPv6)
6. Modifies the requested addresses:
   - **MAC**: Disables interface → Changes MAC → Re-enables interface
   - **IPv4**: Sets IPv4 address with optional subnet mask
   - **IPv6**: Sets IPv6 address
7. Verifies the changes by reading the configuration again
8. Displays the updated configuration

---

## 📂 Project Structure

```text
.
├── MAC_Addres_Tool.py
└── README.md
```

---

## ⚠️ Important Notes

### Privileges
- **Windows**: Must run as Administrator
- **Linux**: Must run with `sudo` or as root user

### Interface Names
- **Linux**: Use interface names like `eth0`, `wlan0`, `ens33`
- **Windows**: Use interface names like `"Ethernet"`, `"Wi-Fi"` (with quotes if they contain spaces)

To find interface names:
- **Linux**: `ip link show` or `ifconfig -a`
- **Windows**: `netsh interface show interface` or `ipconfig`

### MAC Address Format
- Accepts both formats: `XX:XX:XX:XX:XX:XX` (colons) or `XX-XX-XX-XX-XX-XX` (hyphens)
- Output format uses colons

---

## ⚠️ Disclaimer

This project is intended **for educational and legal purposes only**.

- ⚠️ Do NOT use this tool on networks you do not own
- ⚠️ Do NOT use without proper authorization
- ⚠️ The author is NOT responsible for any misuse or illegal activity
- ⚠️ Always test on your own network or with explicit permission

---

## 📚 Python Libraries Used

- `subprocess` - Execute system commands
- `argparse` - Command-line argument parsing
- `re` - Regular expressions for pattern matching
- `sys` - System-specific parameters and functions
- `platform` - Platform identification
- `ipaddress` - IPv4/IPv6 address manipulation and validation
- `os` - Operating system interface

---

## 🔄 Changelog

### Version 2.0
- ✨ Added IPv4 address modification support
- ✨ Added IPv6 address modification support
- ✨ Added cross-platform support (Windows & Linux)
- ✨ Replaced `optparse` with `argparse`
- ✨ Added input validation for all addresses
- ✨ Added colored terminal output
- ✨ Added current configuration display
- ✨ Improved error handling and user feedback
- ✨ Added subnet mask support for IPv4
- ✨ Added show-only mode (`-s` flag)

---

## 👨‍💻 Author

Developed for learning and cybersecurity practice.  
The script is fully customizable and can be extended with additional features.

---

## ⭐ Future Improvements

- Random MAC address generator
- Random IP address generator
- NetworkManager support (Linux)
- GUI version
- Automatic interface detection
- DHCP support for IP addresses
- Configuration backup/restore
- Batch operations for multiple interfaces

---

## 🌟 Support

If you find this project helpful:

- ⭐ Star the repository
- 🍴 Fork it
- 🐛 Report bugs
- 💡 Suggest improvements
- 🧠 Learn and improve it

Happy hacking 🚀
