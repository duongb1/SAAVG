import os
import shutil
from PIL import Image

# Configuration settings
LIST_FILE = 'images_list.txt'
SOURCE_DIRS = ['HRSID_JPG', 'SAR', 'SAR-AIRCRAFT-1.0', 'SAR-Airport_Dataset']
OUTPUT_DIR = 'SAAVG'
MAX_SIZE = 800

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Read required image list (ignoring extensions)
    if not os.path.exists(LIST_FILE):
        print(f"Error: Could not find {LIST_FILE}")
        return
        
    with open(LIST_FILE, 'r') as f:
        target_bases = {os.path.splitext(line.strip())[0] for line in f if line.strip()}

    count = 0

    # 2. Iterate through source directories
    for src_dir in SOURCE_DIRS:
        if not os.path.exists(src_dir):
            continue
            
        for root, dirs, files in os.walk(src_dir):
            for file in files:
                base, ext = os.path.splitext(file)
                
                # Check if the file is in the target list
                if base in target_bases:
                    target_bases.remove(base) # Remove to avoid processing duplicate files
                    src_path = os.path.join(root, file)
                    dst_path = os.path.join(OUTPUT_DIR, base + ".jpg")
                    
                    # Optimization: HRSID format (e.g. P0001_0_800...) is already 800x800.
                    # We can skip size inspection and just copy directly if it's already a JPG.
                    is_hrsid = base.startswith('P') and '_' in base and base[1].isdigit()
                    
                    if is_hrsid and ext.lower() in ['.jpg', '.jpeg']:
                        shutil.copy2(src_path, dst_path)
                        count += 1
                        continue

                    # 3. Process the image (resize and convert format if needed)
                    try:
                        with Image.open(src_path) as img:
                            w, h = img.size
                            
                            # Check conditions: size is not 800x800 or format is not JPG
                            if w != MAX_SIZE or h != MAX_SIZE or ext.lower() not in ['.jpg', '.jpeg']:
                                if img.mode != 'RGB':
                                    img = img.convert('RGB')
                                    
                                if w != MAX_SIZE or h != MAX_SIZE:
                                    img = img.resize((MAX_SIZE, MAX_SIZE), Image.Resampling.LANCZOS)
                                    
                                img.save(dst_path, 'JPEG', quality=95)
                            else:
                                img.close()
                                shutil.copy2(src_path, dst_path)
                                
                        count += 1
                            
                    except Exception as e:
                        print(f"Error processing {file}: {e}")

    # 4. Summary output
    print(f"Done! Successfully processed and copied {count} images to '{OUTPUT_DIR}'.")
    if target_bases:
        print(f"Warning: {len(target_bases)} images were not found.")

if __name__ == '__main__':
    main()