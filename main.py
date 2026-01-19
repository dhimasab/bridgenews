import asyncio
import os
import base64
import json
import gspread
from dotenv import load_dotenv
from google.oauth2.service_account import Credentials
from telethon import TelegramClient, events
from telethon.sessions import StringSession

# 1. Memuat file .env
load_dotenv()

# 2. Konfigurasi Environment Variables
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SESSION_STR = os.getenv("TELEGRAM_SESSION_BASE64") 
GOOGLE_CREDS_BASE64 = os.getenv("GOOGLE_CREDENTIALS_BASE64")
SHEET_ID = os.getenv("GOOGLE_SHEET_ID")
SHEET_TAB_NAME = os.getenv("SHEET_TAB_NAME", "Bridge News")
TARGET_CHANNEL_ID = int(os.getenv("TARGET_CHANNEL_ID")) 

source_list = []

def get_sources_from_sheet():
    """Mengambil daftar ID dan Nama channel sumber dari Google Sheets"""
    try:
        creds_info = json.loads(base64.b64decode(GOOGLE_CREDS_BASE64).decode("utf-8"))
        scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        creds = Credentials.from_service_account_info(creds_info, scopes=scope)
        client_gs = gspread.authorize(creds)
        
        sheet = client_gs.open_by_key(SHEET_ID).worksheet(SHEET_TAB_NAME)
        records = sheet.get_all_records()
        
        new_sources = []
        active_names = [] # Untuk keperluan log
        
        for row in records:
            s_name = str(row.get("Source Channel", "Unknown")).strip()
            s_id = str(row.get("Source Channel ID", "")).strip()
            status = str(row.get("Status", "")).strip().lower()
            
            if status == "aktif" and s_id:
                if s_id.replace('-', '').isdigit():
                    new_sources.append(int(s_id))
                    active_names.append(s_name)
                    
        return new_sources, active_names
    except Exception as e:
        print(f"✖ [ERROR] Gagal sinkronisasi Sheets: {e}", flush=True)
        return [], []

async def main():
    global source_list
    
    client = TelegramClient(StringSession(SESSION_STR), API_ID, API_HASH)
    
    await client.start()
    me = await client.get_me()
    print(f"✅ Terhubung sebagai: {me.first_name}")
    print(f"🟢 Project 2 (Bridge News) Aktif. Target: {TARGET_CHANNEL_ID}")

    # Fungsi background untuk refresh daftar source
    async def update_timer():
        global source_list
        while True:
            source_list, names = get_sources_from_sheet()
            if names:
                print(f"📊 [LOG] Memantau {len(source_list)} channel: {', '.join(names)}", flush=True)
            else:
                print(f"⚠️ [LOG] Tidak ada channel aktif di tab '{SHEET_TAB_NAME}'.", flush=True)
            await asyncio.sleep(600)

    asyncio.create_task(update_timer())

    # Handler Pesan Baru (Copy Mode)
    @client.on(events.NewMessage(incoming=True))
    async def handler(event):
        # Keamanan agar tidak overlap: abaikan pesan dari diri sendiri
        if event.sender_id == me.id:
            return

        if event.chat_id in source_list:
            try:
                # Mengirim ulang tanpa label forward
                await client.send_message(TARGET_CHANNEL_ID, event.message)
                print(f"✅ [COPY] Berhasil menyalin pesan dari ID {event.chat_id}", flush=True)
            except Exception as e:
                print(f"✖ [ERROR] Gagal menyalin: {e}", flush=True)

    print("🟢 Menunggu pesan masuk...", flush=True)
    await client.run_until_disconnected()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Bot dihentikan.")