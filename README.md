# Azure Media Server — Bulk File Tool

## Setup

1. Install Python 3.x
2. Run `python -m pip install -r requirements.txt`
3. Paste your connection string into `credentials.env`
4. Edit `config.py` with your settings

## Usage

### Download files from the media server

python download_blobs.py

### Make your changes

- Open Notepad++
- Press Ctrl + Shift + F (Find in Files)
- Set Directory to your downloads folder
- Set Filters to *.html (or your extension)
- Do your find/replace

### Upload files back to the media server

python upload_blobs.py


## Files

| File               | Purpose                          |
|--------------------|----------------------------------|
| config.py          | All settings — edit this         |
| credentials.env    | Azure connection string          |
| download_blobs.py  | Downloads files from server      |
| upload_blobs.py    | Uploads modified files back      |
| requirements.txt   | Python package dependencies      |
| README.md          | This file                        |

## Settings Quick Reference

| Setting            | What it does                                           |
|--------------------|--------------------------------------------------------|
| CONTAINER_NAME     | Which container to connect to                          |
| PREFIX_FOLDER      | Top-level folder to search (e.g. "HS/")                |
| FILENAME_PREFIXES  | Only match files starting with these (e.g. "TB.")      |
| FILE_EXTENSIONS    | Only match files with these extensions (e.g. ".html")  |
| LOCAL_TARGET_DIR   | Local folder for downloads/uploads                     |
| SKIP_EXISTING      | Skip already-downloaded files (True/False)             |
| TEST_LIMIT         | Upload only X files for testing (0 = all)              |
| DRY_RUN            | Preview uploads without actually uploading              |
| ENABLE_LOGGING     | Save output to a timestamped log file                  |

## ⚠️ Important

- Always set TEST_LIMIT to 2 before uploading
- Verify test files on the server before doing a full upload
- Never share credentials.env
- Use DRY_RUN = True to preview before uploading

## Author

**Christopher Mogush**