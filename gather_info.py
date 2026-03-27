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

# --- Termux:API (run commands directly) ---
run("termux-battery-status 2>&1", "Battery Status (Termux:API)")
run("termux-wifi-connectioninfo 2>&1", "WiFi Info (Termux:API)")
run("termux-telephony-deviceinfo 2>&1", "Telephony Info (Termux:API)")
run("termux-sensor -l 2>&1", "Available Sensors (Termux:API)")
run("termux-audio-info 2>&1", "Audio Info (Termux:API)")
run("termux-brightness 2>&1", "Brightness (Termux:API)")
run("termux-volume 2>&1", "Volume Info (Termux:API)")
run("termux-infrared-frequencies 2>&1", "IR Blaster (Termux:API)")
run("termux-media-scan -r ~/storage 2>&1 || echo 'Storage not set up'", "Media Scan (Termux:API)")

# --- Installed Android Apps (multiple methods) ---
run("pm list packages -3 2>/dev/null | sort || echo 'pm list failed'", "User-Installed Apps (pm)")
run("pm list packages 2>/dev/null | sort || echo 'pm list all failed'", "All Apps (pm)")
run("ls /data/app/ 2>/dev/null | head -200 || echo 'Cannot access /data/app'", "Apps in /data/app")
run("cmd package list packages -3 2>/dev/null | sort || echo 'cmd package failed'", "User Apps (cmd)")
run("dumpsys package 2>/dev/null | grep 'Package \\[' | head -200 || echo 'dumpsys failed'", "Apps via dumpsys")

# --- Save Report ---
report_text = "\n".join(report)
report_path = os.path.expanduser("~/Testingonetwothree/device_report.txt")
with open(report_path, "w") as f:
    f.write(report_text)

print(f"Report saved to: {report_path}")
print(f"Report size: {len(report_text)} chars, {len(report)} lines")
print("\nTo send this to Claude, run:")
print("  cd ~/Testingonetwothree && git add device_report.txt && git commit -m 'device report' && git push")
