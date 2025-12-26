import os
import time
import requests
import img2pdf
from PIL import Image
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

# --- CONFIGURATION ---
CHUNKS_PER_PAGE = 6 
# If you want to hardcode the URL, put it here. Otherwise leave empty to ask at runtime.
PERUSALL_URL = "" 

def automated_scraper():
    # 1. Setup the Browser (Chrome)
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Keep this commented out so you can see the login screen
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        # 2. Navigate and Login
        target_url = PERUSALL_URL if PERUSALL_URL else input("Paste the Perusall Document URL: ").strip()
        driver.get(target_url)

        print("\n--- ACTION REQUIRED ---")
        print("1. The browser window has opened.")
        print("2. Please LOG IN to Perusall manually in that window.")
        print("3. Navigate to the specific document if not already there.")
        print("4. Ensure the first page is visible.")
        input("Press ENTER in this terminal once you are ready to start scraping...")
        print("-----------------------\n")

        # 3. Automate the Scrolling (Replaces your JS script)
        print("Scrolling to load all images (this may take a moment)...")
        
        # We inject a script to scroll to the bottom slowly
        # This loop checks if the scroll height has changed
        last_height = driver.execute_script("return document.body.scrollHeight")
        while True:
            # Scroll down a bit
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2) # Wait for page to load
            
            # Check if we reached the bottom
            new_height = driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                # Try one more wait to be sure
                time.sleep(2)
                new_height = driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    break
            last_height = new_height

        print("Finished scrolling. Extracting URLs...")

        # 4. Extract Image URLs
        # Find all images with class 'chunk'
        images = driver.find_elements(By.CSS_SELECTOR, "img.chunk")
        image_urls = [img.get_attribute('src') for img in images]
        
        # Get title from URL or page title
        doc_title = driver.title.replace(" | Perusall", "").replace("/", "-")
        print(f"Found {len(image_urls)} chunks for document: {doc_title}")

        return doc_title, image_urls

    finally:
        # Close the browser when done scraping
        driver.quit()

def create_pdf(title, urls):
    folder = title.replace(' ', '-').replace(':', '') # Sanitize filename
    if not os.path.exists(folder):
        os.mkdir(folder)

    # Headers to mimic a browser
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    print(f"Starting download into folder: {folder}")
    downloaded_files = []

    # --- Step 1: Download ---
    for i, u in enumerate(urls):
        if not u: continue
        filename = f'{folder}/{i:03}.png'
        
        if not os.path.exists(filename):
            try:
                # We use a session to help with connection keeping
                response = requests.get(u, headers=headers, timeout=15)
                if response.status_code == 200:
                    with open(filename, 'wb') as f:
                        f.write(response.content)
                else:
                    print(f"Error {response.status_code} on chunk {i}")
            except Exception as e:
                print(f"Failed to download chunk {i}: {e}")
        
        if os.path.exists(filename):
            downloaded_files.append(filename)
        print(f"\rProcessed chunk {i+1}/{len(urls)}", end="")
    
    print("\nDownload complete. Stitching pages...")

    # --- Step 2: Stitch ---
    page_files = []
    pgno = 1
    
    for j in range(0, len(downloaded_files), CHUNKS_PER_PAGE):
        chunk_group = downloaded_files[j : j + CHUNKS_PER_PAGE]
        if not chunk_group: continue

        images = [Image.open(f) for f in chunk_group]
        
        # Calc dimensions
        widths, heights = zip(*(img.size for img in images))
        max_width = max(widths)
        total_height = sum(heights)

        # Create white background canvas
        combined = Image.new('RGB', (max_width, total_height), (255, 255, 255))
        
        y_offset = 0
        for img in images:
            combined.paste(img, (0, y_offset))
            y_offset += img.height

        page_filename = f'{folder}/page_{pgno:03}.png'
        combined.save(page_filename)
        page_files.append(page_filename)
        pgno += 1

    # --- Step 3: PDF ---
    if page_files:
        output_pdf = f'{title}.pdf'
        with open(output_pdf, 'wb') as f:
            f.write(img2pdf.convert(page_files))
        print(f'\nSUCCESS! PDF saved as: {output_pdf}')
    else:
        print("\nFailed to generate any pages.")

if __name__ == "__main__":
    try:
        # Run the automation
        doc_title, doc_urls = automated_scraper()
        
        # Run the downloader
        if doc_urls:
            create_pdf(doc_title, doc_urls)
        else:
            print("No URLs found. Did the page load correctly?")
            
    except Exception as e:
        print(f"An error occurred: {e}")