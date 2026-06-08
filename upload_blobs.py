import os
import datetime
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient, ContentSettings
from config import (
 CONTAINER_NAME,
 PREFIX_FOLDER,
 FILENAME_PREFIXES,
 FILE_EXTENSIONS,
 LOCAL_TARGET_DIR,
 TEST_LIMIT,
 DRY_RUN,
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
 log_filename = os.path.join(LOG_DIR, f"upload_blobs_{timestamp}.log")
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
# MAP EXTENSIONS TO CONTENT TYPES
# ──────────────────────────────────────────────
CONTENT_TYPE_MAP = {
 ".html": "text/html",
 ".htm": "text/html",
 ".css": "text/css",
 ".js": "application/javascript",
 ".json": "application/json",
 ".xml": "application/xml",
 ".svg": "image/svg+xml",
 ".png": "image/png",
 ".jpg": "image/jpeg",
 ".gif": "image/gif",
}
# ──────────────────────────────────────────────
# CONNECT & UPLOAD
# ──────────────────────────────────────────────
try:
 blob_service_client = BlobServiceClient.from_connection_string(CONNECTION_STRING)
 container_client = blob_service_client.get_container_client(CONTAINER_NAME)
 container_client.get_container_properties()
 log(f"✅ Connected to container '{CONTAINER_NAME}'\n")
 log(f"📂 Folder:      {PREFIX_FOLDER}")
 log(f"📄 Extensions:  {FILE_EXTENSIONS}")
 log(f"🔤 Prefixes:    {FILENAME_PREFIXES if FILENAME_PREFIXES else 'Any'}")
 log(f"📁 Upload from: {LOCAL_TARGET_DIR}")
 if DRY_RUN:
  log(f"\n👀 DRY RUN MODE — no files will actually be uploaded\n")
 elif TEST_LIMIT:
  log(f"\n⚠️  TEST MODE — uploading {TEST_LIMIT} files only\n")
 else:
  log("")
 if ENABLE_LOGGING:
  log(f"📝 Log file:    {log_filename}\n")
 upload_count = 0
 for root, dirs, files in os.walk(os.path.join(LOCAL_TARGET_DIR, PREFIX_FOLDER)):
  for file in files:
   # Filter by extension
   if not file.lower().endswith(FILE_EXTENSIONS):
    continue
   # Filter by prefix (skip check if no prefixes set)
   if FILENAME_PREFIXES and not file.upper().startswith(FILENAME_PREFIXES):
    continue
   local_file_path = os.path.join(root, file)
   blob_path = os.path.relpath(local_file_path, LOCAL_TARGET_DIR).replace("\\", "/")
   # Determine content type
   ext = os.path.splitext(file)[1].lower()
   content_type = CONTENT_TYPE_MAP.get(ext, "application/octet-stream")
   if DRY_RUN:
    log(f"  👀  {blob_path}  (dry run — not uploaded)")
   else:
    log(f"  ↑  {blob_path}")
    blob_client = container_client.get_blob_client(blob_path)
    with open(local_file_path, "rb") as f:
     blob_client.upload_blob(
      f,
      overwrite=True,
      content_settings=ContentSettings(content_type=content_type)
     )
   upload_count += 1
   if TEST_LIMIT and upload_count >= TEST_LIMIT:
    log(f"\n✅ Test upload successful! Uploaded {upload_count} files.")
    log("📄 Verify these files on the media server.")
    exit(0)
 log(f"\n{'─' * 50}")
 if DRY_RUN:
  log(f"👀 Dry run complete — {upload_count} files would be uploaded")
 else:
  log(f"✅ Uploaded : {upload_count} files")
except Exception as e:
 log(f"\n❌ Error: {e}")
finally:
 if log_file:
  log_file.close()