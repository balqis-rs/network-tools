# Network Tools for VirtualBox DevASC

This repository contains Python scripts designed to manage network interfaces in a VirtualBox DevASC lab environment. These tools help automate interface control for troubleshooting, testing, and connectivity management.

## 🔧 Scripts Included

### 1. `disable_unused_interfaces.py`
Disables all network interfaces except the main one (`enp0s3`). Useful for isolating traffic or simplifying connectivity during NAT or routing tests.
### 2. `enable_interfaces.py`
Re-enables specific interfaces such as `dummy0` and `lo` that may have been disabled during testing.
### 3. `disable_down_only.py`
Disables only those interfaces that are already in a DOWN state. Prevents unnecessary changes to active connections.
## 🚀 How to Use
Run each script with root privileges:
```bash
sudo python3 disable_unused_interfaces.py
sudo python3 enable_interfaces.py
sudo python3 disable_down_only.py
