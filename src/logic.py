import ipaddress

def get_subnet_details(ip_input):
    """Calculates network deatils from a CIDR string."""
    try:
        net = ipaddress.ip_network(ip_input, strict=False)

        return {
            "network": str(net.network_address),
            "netmask": str(net.netmask),
            "broadcast": str(net.broadcast_address),
            "total_hosts": net.num_addresses,
            "usable_range": f"{net[1]} - {net[2]}" if net.num_addresses > 2 else "N/A"
        }
    except ValueError:
        return None