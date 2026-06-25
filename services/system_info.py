import platform
import psutil
import socket
import uuid
import datetime
import wmi
import subprocess
import re


# ================= SIZE FORMAT =================
def get_size(bytes, suffix="B"):
    factor = 1024
    for unit in ["", "K", "M", "G", "T"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor


# ================= GET CPU MODEL (EXACT) =================
def get_cpu_model():
    try:
        c = wmi.WMI()
        for cpu in c.Win32_Processor():
            name = cpu.Name.strip()
            if name:
                # Remove extra marketing text
                name = name.replace("(R)", "").replace("(TM)", "").replace("(tm)", "")
                name = name.replace("CPU", "").strip()
                name = re.sub(r'\s+', ' ', name)
                return name
    except:
        pass
    
    try:
        name = platform.processor()
        if name and name != "":
            return name
    except:
        pass
    
    return "Unknown"


# ================= CHECK IF SYSTEM HAS WIFI =================
def has_wifi_adapter():
    """Check if system has a WiFi adapter"""
    try:
        # Method 1: Using psutil
        for interface, addrs in psutil.net_if_addrs().items():
            if "wi" in interface.lower() or "wlan" in interface.lower():
                return True
        
        # Method 2: Using wmi
        c = wmi.WMI()
        for adapter in c.Win32_NetworkAdapter():
            if adapter.Name and ("Wi-Fi" in adapter.Name or "Wireless" in adapter.Name or "WLAN" in adapter.Name):
                if adapter.NetEnabled:  # Only check enabled adapters
                    return True
        
        return False
    except:
        return False


# ================= CHECK IF SYSTEM HAS SSD =================
def has_ssd():
    """Check if system has an SSD drive"""
    try:
        c = wmi.WMI()
        for disk in c.Win32_DiskDrive():
            model = disk.Model.lower() if disk.Model else ""
            
            # Check for SSD keywords in model name
            ssd_keywords = ['ssd', 'nvme', 'pcie', 'm.2', 'solid state']
            for keyword in ssd_keywords:
                if keyword in model:
                    return True
            
            # Check MediaType if available
            try:
                if hasattr(disk, 'MediaType') and disk.MediaType:
                    if 'solid state' in disk.MediaType.lower():
                        return True
            except:
                pass
        
        return False
    except:
        return False


# ================= SYSTEM INFO =================
def get_system_info():
    try:
        c = wmi.WMI()
    except:
        c = None

    # ===== LAPTOP MODEL =====
    laptop_model = "Unknown"
    if c:
        try:
            for system in c.Win32_ComputerSystem():
                manufacturer = system.Manufacturer.strip() if system.Manufacturer else ""
                model = system.Model.strip() if system.Model else ""
                
                if manufacturer and model:
                    laptop_model = f"{manufacturer} {model}"
                elif model:
                    laptop_model = model
                elif manufacturer:
                    laptop_model = manufacturer
                else:
                    laptop_model = "Unknown"
                break
        except:
            laptop_model = "Unknown"

    # ===== CPU =====
    cpu_name = get_cpu_model()
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_cores = psutil.cpu_count(logical=True)
    cpu_physical = psutil.cpu_count(logical=False)

    # ===== GPU =====
    gpu_list = []
    if c:
        try:
            for gpu in c.Win32_VideoController():
                gpu_list.append(gpu.Name)
        except:
            gpu_list = ["Unknown"]
    else:
        gpu_list = ["Unknown"]

    # ===== RAM =====
    ram = psutil.virtual_memory()

    # ===== WIFI AVAILABILITY =====
    wifi_available = has_wifi_adapter()
    
    # ===== SSD AVAILABILITY =====
    ssd_available = has_ssd()

    # ===== RESULT =====
    info = {
        "model": laptop_model,
        "cpu": {
            "name": cpu_name,
            "usage": cpu_usage,
            "cores": cpu_cores,
            "physical_cores": cpu_physical
        },
        "gpu": gpu_list,
        "ram": {
            "total": get_size(ram.total),
            "used": get_size(ram.used),
            "percent": ram.percent
        },
        "wifi": wifi_available,
        "ssd": ssd_available
    }

    return info


# ================= HUMAN READABLE OUTPUT =================
def format_system_info(info):
    wifi_status = "✅ Available" if info['wifi'] else "❌ Not available"
    ssd_status = "✅ Yes" if info['ssd'] else "❌ No"

    return f"""
🏷️  LAPTOP MODEL
{info['model']}

🖥  CPU
{info['cpu']['name']}
Usage: {info['cpu']['usage']}%
Cores: {info['cpu']['cores']} Logical, {info['cpu']['physical_cores']} Physical

🎮  GPU
{", ".join(info["gpu"])}

🧠  RAM
{info['ram']['used']} / {info['ram']['total']}
Usage: {info['ram']['percent']}%

📶  WIFI ADAPTER
{wifi_status}

💾  SSD DETECTED
{ssd_status}
"""


# ================= RUN =================
if __name__ == "__main__":
    info = get_system_info()
    print(format_system_info(info))