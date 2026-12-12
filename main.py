
import requests
import subprocess
import shutil
import getpass

print("ADNAN GLOBAL CONTROL CENTER")

TOKEN = getpass.getpass("Bot Token: ").strip()
CHAT_ID = input("Chat ID: ").strip()

model = subprocess.getoutput("getprop ro.product.model")
android = subprocess.getoutput("getprop ro.build.version.release")

try:
    total, used, free = shutil.disk_usage("/storage/emulated/0")
    storage = f"{free // (1024**3)} GB free"
except Exception:
    storage = "Unavailable"

try:
    battery = subprocess.getoutput("termux-battery-status")
except Exception:
    battery = "Unavailable"

print("\nسيتم إرسال المعلومات التالية:")
print("Device:", model)
print("Android:", android)
print("Storage:", storage)
print("Battery:", battery)

confirm = input("\nهل توافق على إرسال التقرير؟ (y/n): ")

if confirm.lower() == "y":
    message = (
        "ADNAN GLOBAL CONTROL CENTER\n\n"
        f"Device: {model}\n"
        f"Android: {android}\n"
        f"Storage: {storage}\n"
        f"Battery: {battery}"
    )

    response = requests.post(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": message},
        timeout=20
    )

    print("تم الإرسال." if response.ok else "فشل الإرسال.")
else:
    print("تم إلغاء الإرسال.")
