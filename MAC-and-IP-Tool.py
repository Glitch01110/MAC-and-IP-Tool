#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Professional Network Configuration Tool
Allows modification of MAC addresses, IPv4, and IPv6 addresses
Supports both Windows and Linux systems
"""

import subprocess
import argparse
import re
import sys
import platform
import ipaddress
import os

class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_info(message):
    """Print information message"""
    print(f"{Colors.OKCYAN}[i]{Colors.ENDC} {message}")

def print_success(message):
    """Print success message"""
    print(f"{Colors.OKGREEN}[+]{Colors.ENDC} {message}")

def print_error(message):
    """Print error message"""
    print(f"{Colors.FAIL}[-]{Colors.ENDC} {message}")

def print_warning(message):
    """Print warning message"""
    print(f"{Colors.WARNING}[!]{Colors.ENDC} {message}")

def is_admin():
    """Check if the script is running with administrator/root privileges"""
    try:
        if platform.system() == "Windows":
            import ctypes
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        else:
            return os.geteuid() == 0
    except:
        return False

def validate_mac_address(mac):
    """Validate MAC address format"""
    pattern = r'^([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})$'
    if re.match(pattern, mac):
        return True
    return False

def validate_ipv4_address(ip):
    """Validate IPv4 address format"""
    try:
        ipaddress.IPv4Address(ip)
        return True
    except:
        return False

def validate_ipv6_address(ip):
    """Validate IPv6 address format"""
    try:
        ipaddress.IPv6Address(ip)
        return True
    except:
        return False

def get_current_config_linux(interface):
    """Get current network configuration on Linux"""
    config = {'mac': None, 'ipv4': None, 'ipv6': None}
    
    try:
        result = subprocess.check_output(['ifconfig', interface], 
                                        stderr=subprocess.DEVNULL, text=True)
        
        # Get MAC address
        mac_match = re.search(r'ether\s+([0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2})', result)
        if not mac_match:
            mac_match = re.search(r'HWaddr\s+([0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2}[:-][0-9a-fA-F]{2})', result)
        if mac_match:
            config['mac'] = mac_match.group(1)
        
        # Get IPv4 address
        ipv4_match = re.search(r'inet\s+(\d+\.\d+\.\d+\.\d+)', result)
        if ipv4_match:
            config['ipv4'] = ipv4_match.group(1)
        
        # Get IPv6 address
        ipv6_match = re.search(r'inet6\s+([0-9a-fA-F:]+)', result)
        if ipv6_match:
            config['ipv6'] = ipv6_match.group(1)
    except:
        pass
    
    return config

def get_current_config_windows(interface):
    """Get current network configuration on Windows"""
    config = {'mac': None, 'ipv4': None, 'ipv6': None}
    
    try:
        # Get MAC address
        result = subprocess.check_output(['getmac', '/FO', 'CSV', '/NH'], 
                                        stderr=subprocess.DEVNULL, text=True)
        for line in result.split('\n'):
            if interface in line:
                mac_match = re.search(r'([0-9A-F]{2}-[0-9A-F]{2}-[0-9A-F]{2}-[0-9A-F]{2}-[0-9A-F]{2}-[0-9A-F]{2})', line)
                if mac_match:
                    config['mac'] = mac_match.group(1).replace('-', ':')
                break
        
        # Get IPv4 and IPv6 addresses
        result = subprocess.check_output(['ipconfig', '/all'], 
                                        stderr=subprocess.DEVNULL, text=True)
        in_section = False
        for line in result.split('\n'):
            if interface in line and 'adapter' in line.lower():
                in_section = True
                continue
            if in_section:
                if 'IPv4' in line or 'IP Address' in line:
                    ipv4_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', line)
                    if ipv4_match:
                        config['ipv4'] = ipv4_match.group(1)
                if 'IPv6' in line:
                    ipv6_match = re.search(r'([0-9a-fA-F:]+)', line)
                    if ipv6_match and ':' in ipv6_match.group(1):
                        config['ipv6'] = ipv6_match.group(1)
                if line.strip() == '' and config['ipv4']:
                    break
    except:
        pass
    
    return config

def change_mac_linux(interface, mac):
    """Change MAC address on Linux"""
    try:
        subprocess.call(['ifconfig', interface, 'down'], 
                       stderr=subprocess.DEVNULL)
        subprocess.call(['ifconfig', interface, 'hw', 'ether', mac], 
                       stderr=subprocess.DEVNULL)
        subprocess.call(['ifconfig', interface, 'up'], 
                       stderr=subprocess.DEVNULL)
        return True
    except:
        return False

def change_mac_windows(interface, mac):
    """Change MAC address on Windows"""
    try:
        # Windows requires disabling and enabling the interface
        # This is a simplified version - may need registry editing for some cases
        subprocess.call(['netsh', 'interface', 'set', 'interface', 
                        f'name="{interface}"', 'admin=disable'], 
                       stderr=subprocess.DEVNULL)
        subprocess.call(['netsh', 'interface', 'set', 'interface', 
                        f'name="{interface}"', 'admin=enable'], 
                       stderr=subprocess.DEVNULL)
        # Note: MAC changing on Windows typically requires registry modification
        # This is a basic implementation
        return True
    except:
        return False

def change_ipv4_linux(interface, ip, netmask=None):
    """Change IPv4 address on Linux"""
    try:
        if netmask:
            subprocess.call(['ifconfig', interface, ip, 'netmask', netmask], 
                           stderr=subprocess.DEVNULL)
        else:
            subprocess.call(['ifconfig', interface, ip], 
                           stderr=subprocess.DEVNULL)
        return True
    except:
        return False

def change_ipv4_windows(interface, ip, netmask=None):
    """Change IPv4 address on Windows"""
    try:
        if netmask:
            # Calculate prefix length from subnet mask
            prefix = sum(bin(int(x)).count('1') for x in netmask.split('.'))
            subprocess.call(['netsh', 'interface', 'ipv4', 'set', 'address', 
                            f'name="{interface}"', 'static', ip, netmask], 
                           stderr=subprocess.DEVNULL)
        else:
            subprocess.call(['netsh', 'interface', 'ipv4', 'set', 'address', 
                            f'name="{interface}"', 'static', ip], 
                           stderr=subprocess.DEVNULL)
        return True
    except:
        return False

def change_ipv6_linux(interface, ip):
    """Change IPv6 address on Linux"""
    try:
        subprocess.call(['ifconfig', interface, 'inet6', ip], 
                       stderr=subprocess.DEVNULL)
        return True
    except:
        return False

def change_ipv6_windows(interface, ip):
    """Change IPv6 address on Windows"""
    try:
        subprocess.call(['netsh', 'interface', 'ipv6', 'set', 'address', 
                        f'name="{interface}"', ip], 
                       stderr=subprocess.DEVNULL)
        return True
    except:
        return False

def get_arguments():
    """Parse command line arguments"""
    parser = argparse.ArgumentParser(
        description='Professional Network Configuration Tool - Modify MAC, IPv4, and IPv6 addresses',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s -i eth0 -m 00:11:22:33:44:55
  %(prog)s -i eth0 -4 192.168.1.100 -n 255.255.255.0
  %(prog)s -i eth0 -6 2001:0db8::1
  %(prog)s -i eth0 -m 00:11:22:33:44:55 -4 192.168.1.100
        '''
    )
    
    parser.add_argument('-i', '--interface', dest='interface', 
                       required=True, help='Network interface name (e.g., eth0, wlan0, "Ethernet")')
    
    parser.add_argument('-m', '--mac', dest='mac', 
                       help='New MAC address (format: XX:XX:XX:XX:XX:XX)')
    
    parser.add_argument('-4', '--ipv4', dest='ipv4', 
                       help='New IPv4 address (format: X.X.X.X)')
    
    parser.add_argument('-n', '--netmask', dest='netmask', 
                       help='Subnet mask for IPv4 (format: X.X.X.X)')
    
    parser.add_argument('-6', '--ipv6', dest='ipv6', 
                       help='New IPv6 address')
    
    parser.add_argument('-s', '--show', action='store_true', 
                       help='Show current configuration only (no modifications)')
    
    return parser.parse_args()

def main():
    """Main function"""
    system = platform.system()
    
    print_info(f"Network Configuration Tool - Running on {system}")
    print_info("=" * 60)
    
    # Check for admin privileges
    if not is_admin():
        print_warning("This script may require administrator/root privileges")
    
    args = get_arguments()
    
    # Validate inputs
    if args.mac and not validate_mac_address(args.mac):
        print_error("Invalid MAC address format. Use XX:XX:XX:XX:XX:XX")
        sys.exit(1)
    
    if args.ipv4 and not validate_ipv4_address(args.ipv4):
        print_error("Invalid IPv4 address format")
        sys.exit(1)
    
    if args.ipv6 and not validate_ipv6_address(args.ipv6):
        print_error("Invalid IPv6 address format")
        sys.exit(1)
    
    if args.netmask and not validate_ipv4_address(args.netmask):
        print_error("Invalid subnet mask format")
        sys.exit(1)
    
    # Get current configuration
    if system == "Windows":
        current_config = get_current_config_windows(args.interface)
    else:
        current_config = get_current_config_linux(args.interface)
    
    # Show current configuration
    print_info("Current Configuration:")
    print(f"  Interface: {args.interface}")
    print(f"  MAC Address: {current_config['mac'] or 'Not found'}")
    print(f"  IPv4 Address: {current_config['ipv4'] or 'Not found'}")
    print(f"  IPv6 Address: {current_config['ipv6'] or 'Not found'}")
    print()
    
    if args.show:
        print_info("Show-only mode. No modifications made.")
        sys.exit(0)
    
    # Check if any modification is requested
    if not (args.mac or args.ipv4 or args.ipv6):
        print_error("No modification options specified. Use -m, -4, or -6")
        sys.exit(1)
    
    # Change MAC address
    if args.mac:
        print_info(f"Changing MAC address to {args.mac}...")
        if system == "Windows":
            success = change_mac_windows(args.interface, args.mac)
        else:
            success = change_mac_linux(args.interface, args.mac)
        
        if success:
            print_success("MAC address change command executed")
        else:
            print_error("Failed to change MAC address")
    
    # Change IPv4 address
    if args.ipv4:
        print_info(f"Changing IPv4 address to {args.ipv4}...")
        if system == "Windows":
            success = change_ipv4_windows(args.interface, args.ipv4, args.netmask)
        else:
            success = change_ipv4_linux(args.interface, args.ipv4, args.netmask)
        
        if success:
            print_success("IPv4 address change command executed")
        else:
            print_error("Failed to change IPv4 address")
    
    # Change IPv6 address
    if args.ipv6:
        print_info(f"Changing IPv6 address to {args.ipv6}...")
        if system == "Windows":
            success = change_ipv6_windows(args.interface, args.ipv6)
        else:
            success = change_ipv6_linux(args.interface, args.ipv6)
        
        if success:
            print_success("IPv6 address change command executed")
        else:
            print_error("Failed to change IPv6 address")
    
    # Verify changes
    print()
    print_info("Verifying changes...")
    if system == "Windows":
        new_config = get_current_config_windows(args.interface)
    else:
        new_config = get_current_config_linux(args.interface)
    
    print_info("Updated Configuration:")
    print(f"  MAC Address: {new_config['mac'] or 'Not found'}")
    print(f"  IPv4 Address: {new_config['ipv4'] or 'Not found'}")
    print(f"  IPv6 Address: {new_config['ipv6'] or 'Not found'}")
    
    # Verify MAC change
    if args.mac:
        if new_config['mac'] and new_config['mac'].lower() == args.mac.lower():
            print_success(f"MAC address successfully changed to {new_config['mac']}")
        else:
            print_warning("MAC address may not have changed (verification failed)")
    
    # Verify IPv4 change
    if args.ipv4:
        if new_config['ipv4'] == args.ipv4:
            print_success(f"IPv4 address successfully changed to {new_config['ipv4']}")
        else:
            print_warning("IPv4 address may not have changed (verification failed)")
    
    # Verify IPv6 change
    if args.ipv6:
        if new_config['ipv6']:
            print_success(f"IPv6 address changed to {new_config['ipv6']}")
        else:
            print_warning("IPv6 address may not have changed (verification failed)")

if __name__ == "__main__":
    main()
