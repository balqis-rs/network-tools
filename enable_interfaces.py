import subprocess

# Interface yang ingin diaktifkan kembali
interfaces_to_enable = ['dummy0', 'lo']

def enable_interfaces():
    for iface in interfaces_to_enable:
        print(f"Mengaktifkan kembali interface: {iface}")
        subprocess.run(['sudo', 'ifconfig', iface, 'up'])

if __name__ == "__main__":
    enable_interfaces()
