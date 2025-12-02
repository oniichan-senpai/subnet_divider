#!/usr/bin/env python3
"""
Subnet Calculator - Divides networks based on CIDR input
"""

import ipaddress
import math

def main():
    print("===> Subnet Divider <===\n===> Author: oniichan_senpai <===")
    
    # Get IP/CIDR input
    while True:
        try:
            entrada = input("Enter IP with CIDR notation (ex: 192.168.0.1/24): ").strip()
            network = ipaddress.IPv4Network(entrada, strict=False)
            break
        except ValueError:
            print("Invalid format. Use format like: 192.168.0.1/24")
    
    # Get number of subnets
    max_subnets = 2**(32 - network.prefixlen)
    while True:
        try:
            num_subnets = int(input(f"Number of subnets desired (max {max_subnets}): "))
            if num_subnets <= 0:
                print("Number must be positive.")
                continue
            
            # Calculate required bits
            required_bits = math.ceil(math.log2(num_subnets))
            new_prefix = network.prefixlen + required_bits
            
            if new_prefix > 32:
                print(f"Cannot create {num_subnets} subnets from /{network.prefixlen} prefix")
                continue
                
            break
        except ValueError:
            print("Please enter a valid number.")
    
    # Calculate subnets
    subnets = list(network.subnets(new_prefix=new_prefix))
    actual_subnets = min(num_subnets, len(subnets))
    
    # Display results
    print(f"\n{'='*60}")
    print(f"Original Network: {network}")
    print(f"Original Mask: {network.netmask}")
    print(f"Original CIDR: /{network.prefixlen}")
    print(f"Total Addresses: {network.num_addresses}")
    print(f"Usable Hosts: {network.num_addresses - 2}")
    print(f"Dividing into {actual_subnets} subnets with /{new_prefix} prefix")
    print(f"{'='*60}\n")
    
    total_hosts = 0
    usable_hosts_total = 0
    
    for i, subnet in enumerate(subnets[:num_subnets], 1):
        usable_hosts = subnet.num_addresses - 2
        total_hosts += subnet.num_addresses
        usable_hosts_total += usable_hosts
        
        print(f"Subnet #{i}:")
        print(f"  Network: {subnet}")
        print(f"  CIDR: /{subnet.prefixlen}")
        print(f"  Subnet Mask: {subnet.netmask}")
        print(f"  First IP: {subnet.network_address}")
        print(f"  First Usable IP: {subnet.network_address + 1}")
        print(f"  Last Usable IP: {subnet.broadcast_address - 1}")
        print(f"  Broadcast: {subnet.broadcast_address}")
        print(f"  Total Addresses: {subnet.num_addresses}")
        print(f"  Usable Hosts: {usable_hosts}")
        print(f"  Host Range: {subnet.network_address + 1} - {subnet.broadcast_address - 1}")
        print()
    
    # Summary
    print(f"{'='*60}")
    print("SUMMARY:")
    print(f"Total subnets created: {actual_subnets}")
    print(f"Total addresses allocated: {total_hosts}")
    print(f"Total usable hosts: {usable_hosts_total}")
    
    if actual_subnets < num_subnets:
        print(f"Note: Only {actual_subnets} subnets shown (network space limitation)")
    
    # Calculate wasted addresses if not all subnets used
    total_possible = len(subnets) * subnets[0].num_addresses if subnets else 0
    if total_possible > 0:
        utilization = (total_hosts / total_possible) * 100
        print(f"Address space utilization: {utilization:.1f}%")

if __name__ == "__main__":
    main()