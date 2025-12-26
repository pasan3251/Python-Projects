import os
import shutil
import requests
import img2pdf
from PIL import Image
from data import title, urls

# --- CONFIGURATION ---
# How many chunks make up one page? 
# Only change this if your output PDF alignment looks wrong.
CHUNKS_PER_PAGE = 6 

# The folder where the final PDF will be saved
OUTPUT_DIR = r"C:\Users\wijer\Documents\GitHub\Python Projects\Perusal Downloader\PDFs"

# Ensure the output directory exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Create a temporary folder for the raw images (in the current directory)
temp_folder = title.replace(' ', '-')
if not os.path.exists(temp_folder):
    os.mkdir(temp_folder)

# Headers to make the script look like a real browser
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# Step 1: Download all images
print(f"Starting download for: {title}")
clean_urls = [u.strip() for u in urls.splitlines() if u.strip()]
total_images = 0

for i, u in enumerate(clean_urls):
    filename = f'{temp_folder}/{i:03}.png' # 03 ensures sorting works up to 999
    
    # Skip if already downloaded (saves time if script crashes)
    if os.path.exists(filename):
        print(f'Skipping chunk {i} (already exists)')
        total_images += 1
        continue

    print(f'Downloading chunk {i}...')
    try:
        response = requests.get(u, headers=HEADERS, timeout=10)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            f.write(response.content)
        total_images += 1
    except Exception as e:
        print(f"Failed to download chunk {i}: {e}")

# Step 2: Stack images and save as page
print(f"Stitching {total_images} chunks into pages...")
pgno = 1
page_files = []

for j in range(0, total_images, CHUNKS_PER_PAGE):
    images = []
    # Collect the chunks for this page
    for k in range(j, min(total_images, j + CHUNKS_PER_PAGE)):
        try:
            img = Image.open(f'{temp_folder}/{k:03}.png')
            images.append(img)
        except FileNotFoundError:
            print(f"Warning: Missing file for chunk {k}")

    if not images:
        continue

    # Calculate dimensions for the stacked page
    widths, heights = zip(*(img.size for img in images))
    max_width = max(widths)
    total_height = sum(heights)

    # Create new image with WHITE background (handles transparent chunks)
    combined = Image.new('RGB', (max_width, total_height), (255, 255, 255))
    
    y_offset = 0
    for img in images:
        # If the chunk is smaller than max width, center it or align left?
        # Usually left align (0) is safer for text.
        combined.paste(img, (0, y_offset))
        y_offset += img.height

    page_filename = f'{temp_folder}/page_{pgno:03}.png'
    combined.save(page_filename)
    page_files.append(page_filename)
    pgno += 1

# Step 3: Convert to PDF and Save to Target Directory
if page_files:
    print('Converting to PDF...')
    
    # Construct the full path using the OUTPUT_DIR
    output_pdf_path = os.path.join(OUTPUT_DIR, f'{title}.pdf')
    
    with open(output_pdf_path, 'wb') as f:
        f.write(img2pdf.convert(page_files))
        
    print(f'Done! Saved as: {output_pdf_path}')
    
        # --- CLEANUP ---
    print(f"Deleting temporary files in: {temp_folder}")
    try:
        # rmtree deletes the folder and everything inside it
        shutil.rmtree(temp_folder)
        print("Cleanup complete.")
    except Exception as e:
        print(f"Could not delete temporary folder: {e}")

else:
    print("No pages were created. Check your downloads.")