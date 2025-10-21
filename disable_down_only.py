import subprocess

def get_interface_status():
    result = subprocess.run(['ifconfig', '-a'], capture_output=True, text=True)
    interfaces = {}
    current_iface = None

    for line in result.stdout.splitlines():
        if line and not line.startswith(' '):
            current_iface = line.split(':')[0]
            flags = line.split('<')[1].split('>')[0] if '<' in line else ''
            interfaces[current_iface] = 'UP' if 'UP' in flags else 'DOWN'

    return interfaces

def disable_down_interfaces():
    interfaces = get_interface_status()
    for iface, status in interfaces.items():
        if status == 'DOWN':
            print(f"Menonaktifkan interface yang sudah DOWN: {iface}")
            subprocess.run(['sudo', 'ifconfig', iface, 'down'])

if __name__ == "__main__":
    disable_down_interfaces()
