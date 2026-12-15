import ipaddress
print("===== IPv4 Subnet Calculator =====")
ip_input = input("Enter IP address with CIDR (e.g. 192.168.1.10/24): ")
try:
	network = ipaddress.ip_interface(ip_input).network
	print("\n===== Subnet Information =====")
	print("Network Address: ", network.network_address)
	print("Subnet Mask: ", network.netmask)
	print("Broadcast Address: " , network.broadcast_address)
	print("Total IP Addresses: " , network.num_addresses)

	if network.version == 4 and network.prefixlen <=30:
		print("Usable Hosts: " , network.num_addresses -2) 
		print("First Usable IP: ", network.network_address +1)
		print("Last Usable IP: ", network.broadcast_address -1)
	elif network.prefixlen == 31:
		print("Usable Hosts: 2 (point to point network)")
	else:
		print("Usable Hosts: 1 (single address network)")

except ValueError:
	print("Invalid IP address or CIDR notation.")
