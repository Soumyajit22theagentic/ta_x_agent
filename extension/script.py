import os
import time
import zipfile
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Step 1: Unzip extension if needed
def unzip_extension(zip_path, extract_to):
    if not os.path.isdir(extract_to):
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_to)

# Step 2: Launch Chrome with the extension
def launch_browser(extension_path):
    options = Options()
    options.add_argument(f"--load-extension={os.path.abspath(extension_path)}")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    driver = webdriver.Chrome(service=Service(), options=options)
    driver.get("https://twitter.com/login")
    print("Browser launched. Please log in to Twitter.")
    return driver

# Step 3: Save cookies to a file
def save_cookies_to_file(cookies, file_path):
    lines = []
    for cookie in cookies:
        if cookie["name"] in ["ct0", "auth_token"]:
            lines.append(f"{cookie['name']}={cookie['value']}")
    with open(file_path, "w") as f:
        f.write("\n".join(lines))
    print(f"Cookies saved to {file_path}")

# Step 4: Locate Downloads folder
def get_downloads_folder():
    return str(Path.home() / "Downloads")

# Run all
if __name__ == "__main__":
    extension_zip = "cookie-grabber.zip"
    extension_dir = "cookie-grabber"

    unzip_extension(extension_zip, extension_dir)

    driver = launch_browser(extension_dir)

    # Give the user time to log in manually
    for i in range(60):
        print(f"Waiting for login... ({60 - i} sec left)", end='\r')
        time.sleep(1)

    # Grab all cookies
    cookies = driver.get_cookies()
    cookie_file = os.path.join(get_downloads_folder(), "twitter_cookies.txt")

    save_cookies_to_file(cookies, cookie_file)

    # Optional: close browser
    # driver.quit()
    


