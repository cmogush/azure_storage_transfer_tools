import os

from dotenv import load_dotenv

from azure.storage.blob import BlobServiceClient

# ──────────────────────────────────────────────

# LOAD CREDENTIALS FROM .env FILE

# ──────────────────────────────────────────────

load_dotenv("credentials.env")

CONNECTION_STRING = os.getenv("AZURE_CONNECTION_STRING")

if not CONNECTION_STRING:

    print("❌ Missing AZURE_CONNECTION_STRING in .env file")

    exit(1)

# ──────────────────────────────────────────────

# CONFIG

# ──────────────────────────────────────────────

CONTAINER_NAME    = "ecourses"

PREFIX_FOLDER     = "HS/"

LOCAL_TARGET_DIR  = (

    r"C:\Users\Chris\Desktop\Python Scripts\Python\_Harris"

    r"\azure_storage_transfer_tools\downloads"

)

FILENAME_PREFIXES = ("TB.", "TBAK.")

# ──────────────────────────────────────────────

# CONNECT & DOWNLOAD

# ──────────────────────────────────────────────

try:

    blob_service_client = BlobServiceClient.from_connection_string(CONNECTION_STRING)

    container_client = blob_service_client.get_container_client(CONTAINER_NAME)

    container_client.get_container_properties()

    print(f"✅ Connected to container '{CONTAINER_NAME}'\n")

    print(f"Searching for *.html files starting with {FILENAME_PREFIXES}...\n")

    blob_list = container_client.list_blobs(name_starts_with=PREFIX_FOLDER)

    download_count = 0

    skipped_count  = 0

    for blob in blob_list:

        filename = os.path.basename(blob.name)

        if not filename.lower().endswith(".html"):

            continue

        if not filename.upper().startswith(FILENAME_PREFIXES):

            continue

        local_file_path = os.path.join(LOCAL_TARGET_DIR, blob.name)

        if os.path.exists(local_file_path):

            skipped_count += 1

            continue

        os.makedirs(os.path.dirname(local_file_path), exist_ok=True)

        print(f"  ↓  {blob.name}  ({blob.size / 1024:.1f} KB)")

        blob_client = container_client.get_blob_client(blob.name)

        with open(local_file_path, "wb") as f:

            f.write(blob_client.download_blob().readall())

        download_count += 1

    print(f"\n{'─' * 50}")

    print(f"✅ Downloaded : {download_count} files")

    print(f"⏭  Skipped    : {skipped_count} files (already existed)")

    print(f"📁 Location   : {LOCAL_TARGET_DIR}")

except Exception as e:

    print(f"\n❌ Error: {e}")