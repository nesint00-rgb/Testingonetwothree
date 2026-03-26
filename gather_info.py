#!/usr/bin/env python3
"""Gather available device info from Termux and save to a report file."""

import subprocess
import os
import shutil

report = []

def run(cmd, label):
    """Run a command and capture output."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=15)
        output = result.stdout.strip()
        if output:
            report.append(f"\n{'='*60}")
            report.append(f"## {label}")
            report.append(f"{'='*60}")
            report.append(output)
    except Exception as e:
        report.append(f"\n## {label}\n[Error: {e}]")

# --- Basic System Info ---
run("uname -a", "Kernel / OS Info")
run("cat /proc/version", "Kernel Version")
run("getprop ro.build.display.id 2>/dev/null || echo 'N/A'", "Android Build ID")
run("getprop ro.build.version.release 2>/dev/null || echo 'N/A'", "Android Version")
run("getprop ro.product.model 2>/dev/null || echo 'N/A'", "Phone Model")
run("getprop ro.product.manufacturer 2>/dev/null || echo 'N/A'", "Manufacturer")

# --- CPU & Memory ---
run("cat /proc/cpuinfo | head -30", "CPU Info (first 30 lines)")
run("cat /proc/meminfo | head -10", "Memory Info")
run("df -h 2>/dev/null | head -20", "Disk Usage")

# --- Network ---
run("ifconfig 2>/dev/null || ip addr 2>/dev/null", "Network Interfaces")
run("cat /etc/resolv.conf 2>/dev/null", "DNS Config")

# --- Termux Environment ---
run("echo $HOME", "Home Directory")
run("echo $PREFIX", "Termux Prefix")
run("echo $PATH", "PATH")
run("pkg list-installed 2>/dev/null", "Installed Termux Packages")
run("ls ~/storage/ 2>/dev/null || echo 'Storage not set up. Run: termux-setup-storage'", "Accessible Storage Folders")

# --- Files & Directories ---
run("ls -la ~/ 2>/dev/null", "Home Directory Contents")
run("ls -la ~/storage/shared/ 2>/dev/null || echo 'Not available'", "Shared Storage (if accessible)")
run("ls -la ~/storage/downloads/ 2>/dev/null || echo 'Not available'", "Downloads Folder")
run("ls -la ~/storage/dcim/ 2>/dev/null || echo 'Not available'", "Camera/DCIM Folder")

# --- Termux:API (if installed) ---
run("which termux-battery-status && termux-battery-status 2>/dev/null || echo 'Termux:API not installed'", "Battery Status (Termux:API)")
run("which termux-wifi-connectioninfo && termux-wifi-connectioninfo 2>/dev/null || echo 'Termux:API not installed'", "WiFi Info (Termux:API)")
run("which termux-telephony-deviceinfo && termux-telephony-deviceinfo 2>/dev/null || echo 'N/A'", "Telephony Info (Termux:API)")
run("which termux-contact-list && echo 'Contacts API available' || echo 'Not available'", "Contacts API")
run("which termux-sms-list && echo 'SMS API available' || echo 'Not available'", "SMS API")
run("which termux-location && echo 'Location API available' || echo 'Not available'", "Location API")
run("which termux-camera-photo && echo 'Camera API available' || echo 'Not available'", "Camera API")
run("which termux-sensor && echo 'Sensor API available' || echo 'Not available'", "Sensor API")

# --- Installed Android Apps (best effort) ---
run("pm list packages 2>/dev/null | head -100 || echo 'Cannot list packages (needs ADB or root)'", "Installed Apps (first 100)")

# --- Save Report ---
report_text = "\n".join(report)
report_path = os.path.expanduser("~/Testingonetwothree/device_report.txt")
with open(report_path, "w") as f:
    f.write(report_text)

print(f"Report saved to: {report_path}")
print(f"Report size: {len(report_text)} chars, {len(report)} lines")
print("\nTo send this to Claude, run:")
print("  cd ~/Testingonetwothree && git add device_report.txt && git commit -m 'device report' && git push")
