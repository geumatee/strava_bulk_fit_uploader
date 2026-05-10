# Strava Bulk FIT Uploader
A Python-based automation tool designed to migrate large historical Garmin activity libraries to Strava. This script handles Strava's API rate limits and maintains a local log to resume uploads over multiple days.

# Description
When exporting data from Garmin, you often end up with thousands of `.fit` files. Strava's web interface only allows uploading 15-25 files at a time. This script automates the process for libraries of any size (e.g., 10,000+ files) by:
- Authenticating via Strava OAuth.
- Uploading files in batches.
- **Persistent Logging:** Remembers which files were already uploaded to avoid duplicates and save API quota.
- **Rate Limit Management:** Automatically pauses to respect Strava’s "100 uploads per 15 minutes" and "1,000 uploads per day" limits.

# Requirements
- **Python 3.x**
- **Strava Account**
- **Strava API Application:** You must create a dummy app to get credentials.
- **Python Libraries:** `stravalib`

# Technical Details
- **Language:** Python
- **API:** Strava V3 API via stravalib
- **Data Format:** `.fit` (Original Garmin Activity Files)
- **Rate Limiting:**
  - 9.5-second delay between files (to stay under 100/15min).
  - Hard cap of 1,000 files per session (to stay under 1,000/day).
- **History Tracking:** Saves filenames to `uploaded_history.txt` locally.

# Setup & How to Use
**1. Create a Strava API Application**
  1. Visit the [Strava Developers portal](https://developers.strava.com/).
  2. Log in and navigate to My API App.
  3. Fill out the application form:
    1. **Application Name:** `GarminHistoryUploader` (or any name you prefer).
    2. **Category:** `Data Tools`.
    3. **Club:** (Leave blank).
    4. **Website:** `https://localhost`.
    5. **Authorization Callback Domain:** `localhost`.
  4. Once created, note down your **Client ID** and **Client Secret**. Keep these private; **never share** your client secret in public forums.
**2. Install Dependencies**
Run the following command in your terminal:
```bash
pip install stravalib
```
**3. Configure the Script**
Open `strava_bulk_upload.py` and update the configuration section:
```python
CLIENT_ID = 'YOUR_ID_HERE'
CLIENT_SECRET = 'YOUR_SECRET_HERE'
FOLDER_PATH = r'C:\Path\To\Your\Garmin\Files'
```
**4. Run the Script**
Execute the script from your terminal:
```bash
python strava_bulk_upload.py
```
**5. Authentication Flow**
1. The script will print a URL. **Copy and paste** it into your web browser.
2. Click **Authorize**.
3. You will be redirected to a page that may look like an error (e.g., localhost refused to connect). **Look at the URL bar**.
4. Copy the string of characters after `&code=` and before the next &.
5. Paste that code back into the terminal prompt.

# Daily Usage Note
Because Strava limits free API applications to **1,000 uploads per day**, you will need to run the script once every 24 hours until your entire library is uploaded. The script will automatically skip files recorded in `uploaded_history.txt` from previous days.
