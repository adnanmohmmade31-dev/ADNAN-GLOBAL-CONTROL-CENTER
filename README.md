## التشغيل في Termux

```bash
pkg install python -y
read -p "BOT TOKEN: " BOT_TOKEN
read -p "CHAT ID: " CHAT_ID
export BOT_TOKEN CHAT_ID
python main.py