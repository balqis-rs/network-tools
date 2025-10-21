import subprocess

# Interface utama VirtualBox DevASC biasanya enp0s3
allowed_interfaces = ['enp0s3']

def get_all_interfaces():
    result = subprocess.run(['ifconfig', '-a'], capture_output=True, text=True)
    interfaces = []
    for line in result.stdout.splitlines():
        if line and not line.startswith(' '):
            iface = line.split(':')[0]
            interfaces.append(iface)
    return interfaces

def disable_unwanted_interfaces():
    interfaces = get_all_interfaces()
    for iface in interfaces:
        if iface not in allowed_interfaces:
            print(f"Menonaktifkan interface: {iface}")
            subprocess.run(['sudo', 'ifconfig', iface, 'down'])

if __name__ == "__main__":
    disable_unwanted_interfaces()
