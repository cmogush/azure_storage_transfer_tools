# ══════════════════════════════════════════════════════════
# CONFIGURATION FILE
# ══════════════════════════════════════════════════════════
# Edit the settings below to control what gets
# downloaded and uploaded. No need to touch the
# other scripts.
#
# ──────────────────────────────────────────────
# WORKFLOW
# ──────────────────────────────────────────────
# Step 1: Edit this config file with your settings
# Step 2: Run download_blobs.py to pull files locally
# Step 3: Make your changes (e.g. find/replace in Notepad++)
#         - Open Notepad++
#         - Press Ctrl + Shift + F (Find in Files)
#         - Set Directory to your LOCAL_TARGET_DIR
#         - Set Filters to *.html (or your extension)
#         - Do your find/replace
# Step 4: Set TEST_LIMIT to a small number (e.g. 2)
# Step 5: Run upload_blobs.py to test a few files
# Step 6: Verify those files on the media server
# Step 7: Set TEST_LIMIT to 0 and run upload_blobs.py again
#         to upload everything
#
# ══════════════════════════════════════════════════════════
# ──────────────────────────────────────────────
# AZURE STORAGE SETTINGS
# ──────────────────────────────────────────────
# The container on the media server to connect to
CONTAINER_NAME = "ecourses"
# The top-level folder to search within (include trailing slash)
# Example: "HS/" will search everything under the HS folder
PREFIX_FOLDER = "HS/"
# ──────────────────────────────────────────────
# FILE FILTERS (applies to both download and upload)
# ──────────────────────────────────────────────
# Only download/upload files whose NAMES start with these prefixes
# Example: ("TB.", "TBAK.") will match TB.anything.html and TBAK.anything.html
# Set to () to match ALL files (no prefix filter)
FILENAME_PREFIXES = ("TB.", "TBAK.")
# Only download/upload files with these extensions
# Example: (".html",) for HTML only, (".html", ".htm") for both
FILE_EXTENSIONS = (".html",)
# ──────────────────────────────────────────────
# LOCAL FOLDERS
# ──────────────────────────────────────────────
# Where files are saved (download) and read from (upload)
# Use raw strings (r"...") for Windows paths
LOCAL_TARGET_DIR = r"C:\Users\Chris\Desktop\Python Scripts\Python\_Harris\azure_storage_transfer_tools\downloads"
# ──────────────────────────────────────────────
# DOWNLOAD SETTINGS (download_blobs.py)
# ──────────────────────────────────────────────
# If True, files that already exist locally will be skipped
# If False, all files will be re-downloaded (overwritten)
SKIP_EXISTING = True
# ──────────────────────────────────────────────
# UPLOAD SETTINGS (upload_blobs.py)
# ──────────────────────────────────────────────
# How many files to upload before stopping
# ⚠️  IMPORTANT: Always test with a small number first!
#
# Recommended steps:
#   1. Set TEST_LIMIT = 2
#   2. Run upload_blobs.py
#   3. Check those files on the media server
#   4. If they look good, set TEST_LIMIT = 0
#   5. Run upload_blobs.py again to upload everything
#
# Set to 0 to upload ALL files (no limit)
TEST_LIMIT = 0
# ──────────────────────────────────────────────
# DRY RUN (upload_blobs.py)
# ──────────────────────────────────────────────
# If True, shows what WOULD be uploaded without actually uploading
# Good for previewing before committing
DRY_RUN = False
# ──────────────────────────────────────────────
# LOGGING
# ──────────────────────────────────────────────
# If True, saves a log of all downloads/uploads to a text file
# Log files are saved in the LOG_DIR folder
# Example: logs/download_blobs_2026-06-08_14-30-22.log
ENABLE_LOGGING = True
# Folder where log files are saved (created automatically)
LOG_DIR = "logs"