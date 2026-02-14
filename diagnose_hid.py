import hid
import sys

def diagnose():
    print("HID Diagnosis for macOS")
    print("-" * 30)
    
    try:
        devices = hid.enumerate(0x07c0)
    except Exception as e:
        print(f"Error during enumeration: {e}")
        return

    if not devices:
        print("No Code Mercenaries (0x07C0) devices found in HID enumeration.")
        print("Check connection and power.")
        return

    print(f"Found {len(devices)} HID interfaces:")
    for i, d in enumerate(devices):
        print(f"\n[{i}] Interface Details:")
        for key, value in d.items():
            print(f"    {key}: {value}")
        
        path = d['path']
        try:
            h = hid.device()
            print(f"    Attempting to open path: {path} ...", end=" ", flush=True)
            h.open_path(path)
            print("SUCCESS")
            h.close()
        except Exception as e:
            print(f"FAILED: {e}")
            print("    TIP: This often means another app is using the device or")
            print("         'Input Monitoring' permissions are missing for your terminal.")

    print("\n" + "-" * 30)
    print("Recommendation:")
    print("1. Go to System Settings > Privacy & Security > Input Monitoring.")
    print("2. Ensure your Terminal (or VS Code) is added and enabled.")
    print("3. Restart the Terminal after making changes.")

if __name__ == "__main__":
    diagnose()
