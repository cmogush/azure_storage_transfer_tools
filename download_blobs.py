import os
import datetime
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient
from config import (
 CONTAINER_NAME,
 PREFIX_FOLDER,
 FILENAME_PREFIXES,
 FILE_EXTENSIONS,
 LOCAL_TARGET_DIR,
 SKIP_EXISTING,
 ENABLE_LOGGING,
 LOG_DIR,
)
# ──────────────────────────────────────────────
# LOGGING SETUP
# ──────────────────────────────────────────────
log_file = None
log_filename = None
if ENABLE_LOGGING:
 os.makedirs(LOG_DIR, exist_ok=True)
 timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
 log_filename = os.path.join(LOG_DIR, f"download_blobs_{timestamp}.log")
 log_file = open(log_filename, "w", encoding="utf-8")
def log(msg):
 print(msg)
 if log_file:
  log_file.write(msg + "\n")
  log_file.flush()
# ──────────────────────────────────────────────
# LOAD CREDENTIALS
# ──────────────────────────────────────────────
load_dotenv("credentials.env")
CONNECTION_STRING = os.getenv("AZURE_CONNECTION_STRING")
if not CONNECTION_STRING:
 log("❌ Missing AZURE_CONNECTION_STRING in credentials.env")
 exit(1)
# ──────────────────────────────────────────────
# CONNECT & DOWNLOAD
# ──────────────────────────────────────────────
try:
 blob_service_client = BlobServiceClient.from_connection_string(CONNECTION_STRING)
 container_client = blob_service_client.get_container_client(CONTAINER_NAME)
 container_client.get_container_properties()
 log(f"✅ Connected to container '{CONTAINER_NAME}'\n")
 log(f"📂 Folder:       {PREFIX_FOLDER}")
 log(f"📄 Extensions:   {FILE_EXTENSIONS}")
 log(f"🔤 Prefixes:     {FILENAME_PREFIXES if FILENAME_PREFIXES else 'Any'}")
 log(f"💾 Save to:      {LOCAL_TARGET_DIR}")
 log(f"⏭  Skip existing: {SKIP_EXISTING}")
 if ENABLE_LOGGING:
  log(f"📝 Log file:     {log_filename}")
 log("")
 blob_list = container_client.list_blobs(name_starts_with=PREFIX_FOLDER)
 download_count = 0
 skipped_count = 0
 for blob in blob_list:
  filename = os.path.basename(blob.name)
  # Filter by extension
  if not filename.lower().endswith(FILE_EXTENSIONS):
   continue
  # Filter by prefix (skip check if no prefixes set)
  if FILENAME_PREFIXES and not filename.upper().startswith(FILENAME_PREFIXES):
   continue
  local_file_path = os.path.join(LOCAL_TARGET_DIR, blob.name)
  if SKIP_EXISTING and os.path.exists(local_file_path):
   skipped_count += 1
   log(f"  ⏭  {blob.name}  (already exists)")
   continue
  os.makedirs(os.path.dirname(local_file_path), exist_ok=True)
  log(f"  ↓  {blob.name}  ({blob.size / 1024:.1f} KB)")
  blob_client = container_client.get_blob_client(blob.name)
  with open(local_file_path, "wb") as f:
   f.write(blob_client.download_blob().readall())
  download_count += 1
 log(f"\n{'─' * 50}")
 log(f"✅ Downloaded : {download_count} files")
 log(f"⏭  Skipped    : {skipped_count} files (already existed)")
 log(f"📁 Location   : {LOCAL_TARGET_DIR}")
except Exception as e:
 log(f"\n❌ Error: {e}")
finally:
 if log_file:
  log_file.close()