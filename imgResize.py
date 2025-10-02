from pathlib import Path
from PIL import Image, ImageOps

# --------------------
# USER SETTINGS
# --------------------
# Set your actual folders here 👇
input_dir = Path(r"C:\Users\satpa\Downloads\elevate labs\python\task7")   # input folder
output_dir = Path(r"C:\Users\satpa\Downloads\elevate labs\python\task7\out")  # output folder (new folder will be created)

width, height = 800, 600         # target size
keep_aspect = True               # True = keep ratio, False = exact size
out_format = "keep"              # keep | jpeg | png | webp | bmp | tiff | gif
quality = 85                     # only for JPEG/WEBP
recursive = False                # set True if you want to include subfolders
overwrite = True                 # True = replace existing files
dry_run = False                  # True = preview only
# --------------------

VALID_EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}

def is_image_file(p: Path):
    return p.suffix.lower() in VALID_EXTS

def chosen_resample():
    try:
        return Image.Resampling.LANCZOS
    except AttributeError:
        return Image.LANCZOS

def collect_images(input_dir: Path, recursive: bool):
    if recursive:
        return [p for p in input_dir.rglob('*') if p.is_file() and is_image_file(p)]
    else:
        return [p for p in input_dir.iterdir() if p.is_file() and is_image_file(p)]

def process_image(src: Path, dest_dir: Path):
    try:
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            resample = chosen_resample()

            if keep_aspect:
                im.thumbnail((width, height), resample=resample)
            else:
                im = im.resize((width, height), resample=resample)

            if out_format and out_format.lower() != 'keep':
                fmt = out_format.upper()
                out_suffix = '.' + out_format.lower()
            else:
                fmt = src.suffix.lstrip('.').upper()
                if fmt == 'JPG': fmt = 'JPEG'
                out_suffix = src.suffix.lower()

            out_name = src.stem + out_suffix
            out_path = dest_dir / out_name

            if dry_run:
                return ('dry-run', out_path)

            if fmt == 'JPEG' and im.mode in ('RGBA', 'LA', 'P'):
                im = im.convert('RGB')

            if out_path.exists() and not overwrite:
                return ('skipped (exists)', out_path)

            im.save(out_path, format=fmt, quality=quality)
            return ('saved', out_path)

    except Exception as e:
        return ('error', f"{src}: {e}")

# --------------------
# MAIN EXECUTION
# --------------------
if not input_dir.exists():
    print("❌ Input folder does not exist.")
else:
    output_dir.mkdir(parents=True, exist_ok=True)
    images = collect_images(input_dir, recursive)
    if not images:
        print("⚠️ No images found.")
    else:
        total = len(images)
        print(f"Found {total} image(s). Processing...\n")
        counts = {"saved":0, "skipped":0, "error":0, "dry-run":0}
        for idx, img in enumerate(images, start=1):
            status, info = process_image(img, output_dir)
            print(f"[{idx}/{total}] {status}: {info}")
            if "saved" in status: counts["saved"]+=1
            elif "skipped" in status: counts["skipped"]+=1
            elif "dry-run" in status: counts["dry-run"]+=1
            else: counts["error"]+=1

        print("\n✅ Done. Summary:")
        for k,v in counts.items():
            print(f"  {k}: {v}")
