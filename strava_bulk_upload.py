import os
import time
from stravalib.client import Client

# --- CONFIGURATION ---
CLIENT_ID = 'YOUR_CLIENT_ID'
CLIENT_SECRET = 'YOUR_CLIENT_SECRET'
FOLDER_PATH = r'C:\Path\To\DI-Connect-Fitness-Uploaded-Files'
LOG_FILE = 'uploaded_history.txt' # Tracks successfully uploaded files
# ---------------------

client = Client()

# 1. AUTHENTICATION (OAuth)
url = client.authorization_url(client_id=CLIENT_ID, redirect_uri='http://localhost:8282', scope=['activity:write'])
print(f"1. Open this URL in your browser: {url}")
code = input("2. After clicking 'Authorize', copy the 'code=...' value from the URL and paste it here: ")

token_response = client.exchange_code_for_token(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, code=code)
client.access_token = token_response['access_token']

# 2. LOAD UPLOAD HISTORY
uploaded_files = set()
if os.path.exists(LOG_FILE):
    with open(LOG_FILE, 'r') as f:
        uploaded_files = set(line.strip() for line in f)

# 3. SCAN FOLDER FOR NEW FILES
all_files = [f for f in os.listdir(FOLDER_PATH) if f.endswith('.fit')]
remaining_files = [f for f in all_files if f not in uploaded_files]

print(f"Total files found: {len(all_files)}")
print(f"Already uploaded: {len(uploaded_files)}")
print(f"Remaining to upload: {len(remaining_files)}")

# 4. START BULK UPLOAD
count = 0
DAILY_LIMIT = 1000 # Strava's daily API limit for free apps

for filename in remaining_files:
    if count >= DAILY_LIMIT:
        print(f"\n=== Daily limit of {DAILY_LIMIT} reached. Please run the script again tomorrow. ===")
        break
        
    file_path = os.path.join(FOLDER_PATH, filename)
    
    try:
        with open(file_path, 'rb') as f:
            client.upload_activity(f, data_type='fit')
            
        # Log success immediately
        with open(LOG_FILE, 'a') as f:
            f.write(filename + '\n')
            
        count += 1
        print(f"[{count}/{DAILY_LIMIT}] Success: {filename}")
        
        # Delay to stay within 100 uploads per 15 mins (approx 9-10 seconds per file)
        time.sleep(9.5)

    except Exception as e:
        err_msg = str(e).lower()
        if "duplicate" in err_msg:
            # If duplicate, mark as done so we don't try again tomorrow
            with open(LOG_FILE, 'a') as f:
                f.write(filename + '\n')
            print(f"Skipped (Duplicate on Strava): {filename}")
        elif "rate limit" in err_msg:
            print("!!! Rate limit exceeded. Sleeping for 15 minutes...")
            time.sleep(900)
        else:
            print(f"Error uploading {filename}: {e}")
            time.sleep(30) # Brief pause before next attempt

print(f"\nSession finished. Uploaded {count} files today.")
