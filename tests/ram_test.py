import psutil

def run():
    ram = psutil.virtual_memory()
    if ram.percent < 90:
        return f"RAM OK ({ram.percent}%)", True
    return f"RAM HIGH ({ram.percent}%)", False
