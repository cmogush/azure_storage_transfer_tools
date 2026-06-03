import os
from dotenv import load_dotenv
from azure.storage.blob import BlobServiceClient, ContentSettings

# ──────────────────────────────────────────────
# LOAD CREDENTIALS FROM credentials.env FILE
# ──────────────────────────────────────────────
load_dotenv("credentials.env")
CONNECTION_STRING = os.getenv("AZURE_CONNECTION_STRING")

if not CONNECTION_STRING:
 print("❌ Missing AZURE_CONNECTION_STRING in credentials.env file")
 exit(1)

# ──────────────────────────────────────────────
# CONFIG
# ──────────────────────────────────────────────
CONTAINER_NAME   = "ecourses"
PREFIX_FOLDER    = "HS/"
LOCAL_TARGET_DIR = (
 r"C:\Users\Chris\Desktop\Python Scripts\Python\_Harris"
 r"\azure_storage_transfer_tools\downloads"
)
FILENAME_PREFIXES = ("TB.", "TBAK.")

# ──────────────────────────────────────────────
# CONNECT & UPLOAD
# ──────────────────────────────────────────────
try:
 blob_service_client = BlobServiceClient.from_connection_string(CONNECTION_STRING)
 container_client = blob_service_client.get_container_client(CONTAINER_NAME)
 container_client.get_container_properties()
 print(f"✅ Connected to container '{CONTAINER_NAME}'\n")

 upload_count = 0

 for root, dirs, files in os.walk(os.path.join(LOCAL_TARGET_DIR, PREFIX_FOLDER)):
  for file in files:
   if not file.lower().endswith(".html"):
    continue

   if not file.upper().startswith(FILENAME_PREFIXES):
    continue

   local_file_path = os.path.join(root, file)

   # Convert local path back to blob path (use forward slashes)
   blob_path = os.path.relpath(local_file_path, LOCAL_TARGET_DIR).replace("\\", "/")

   print(f"  ↑  {blob_path}")

   blob_client = container_client.get_blob_client(blob_path)

   with open(local_file_path, "rb") as f:
    blob_client.upload_blob(
     f,
     overwrite=True,
     content_settings=ContentSettings(content_type="text/html")
    )

   upload_count += 1

 print(f"\n{'─' * 50}")
 print(f"✅ Uploaded : {upload_count} files")

except Exception as e:
 print(f"\n❌ Error: {e}")