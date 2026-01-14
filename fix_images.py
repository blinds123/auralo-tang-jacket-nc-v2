import os
import glob
from PIL import Image

def convert_and_rename():
    base_dir = "images"
    
    # helper to process
    def process_file(old_path, new_name_no_ext, target_dir=None):
        if target_dir is None:
            target_dir = os.path.dirname(old_path)
            
        new_path = os.path.join(target_dir, new_name_no_ext + ".webp")
        print(f"Converting {old_path} -> {new_path}")
        
        try:
            with Image.open(old_path) as im:
                im.save(new_path, "WEBP")
            # Remove old file to clean up
            os.remove(old_path)
        except Exception as e:
            print(f"Error converting {old_path}: {e}")

    # 1. Product Images
    for f in glob.glob(f"{base_dir}/product/*.png"):
        name = os.path.basename(f).replace(".png", "")
        # ensure product-01 format (already seems correct from ls)
        process_file(f, name)

    # 2. Testimonials (plural to singular)
    for f in glob.glob(f"{base_dir}/testimonials/*.png"):
        name = os.path.basename(f)
        # testimonials-01.png -> testimonial-01
        new_name = name.replace("testimonials-", "testimonial-").replace(".png", "")
        process_file(f, new_name)

    # 3. Comparison
    comp_map = {
        "comparison-01.png": "comparison-bad",
        "comparison-02.png": "comparison-good"
    }
    for f in glob.glob(f"{base_dir}/comparison/*.png"):
        fname = os.path.basename(f)
        if fname in comp_map:
            process_file(f, comp_map[fname])
        else:
            # fallback
            process_file(f, fname.replace(".png", ""))

    # 4. Founder
    for f in glob.glob(f"{base_dir}/founder/*.png"):
        name = os.path.basename(f).replace(".png", "")
        process_file(f, name)

    # 5. Order Bump
    for f in glob.glob(f"{base_dir}/order-bump/*.png"):
        name = os.path.basename(f).replace(".png", "")
        process_file(f, name)

if __name__ == "__main__":
    convert_and_rename()
