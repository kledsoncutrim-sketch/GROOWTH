import os
import shutil
import stat
from urllib.parse import unquote

src_dir = '.'
dist_dir = 'dist'

# Directories to copy
dirs_to_copy = ['assets', 'fontes', 'locations', 'services', 'projetos']

# Extensions to copy from root
exts_to_copy = ['.html', '.css', '.js', '.xml', '.txt', '.webm', '.mp4', '.jpg', '.png', '.webp', '.ico', '.webmanifest']

# Specific files to copy
files_to_copy = ['_redirects']

def _unlock(folder):
    """Windows refuses to delete read-only copies (e.g. the font): unlock them first."""
    for d, _, fs in os.walk(folder):
        for f in fs:
            os.chmod(os.path.join(d, f), stat.S_IWRITE | stat.S_IREAD)


def build_dist():
    if os.path.exists(dist_dir):
        _unlock(dist_dir)
        shutil.rmtree(dist_dir)
    os.makedirs(dist_dir)
    
    # Copy directories
    for d in dirs_to_copy:
        src_path = os.path.join(src_dir, d)
        dst_path = os.path.join(dist_dir, d)
        if os.path.exists(src_path):
            shutil.copytree(src_path, dst_path)
            print(f"Copied directory: {d}")
            
    # Copy files
    for f in os.listdir(src_dir):
        if os.path.isfile(f):
            _, ext = os.path.splitext(f)
            if ext in exts_to_copy or f in files_to_copy:
                shutil.copy2(f, os.path.join(dist_dir, f))
                print(f"Copied file: {f}")

def remove_unused_media():
    """Drop images/videos from dist that no page, style or script mentions (originals stay)."""
    files = [(d, f) for d, _, fs in os.walk(dist_dir) for f in fs]
    text = ''
    for d, f in files:
        if f.endswith(('.html', '.css', '.js', '.xml', '.webmanifest')):
            with open(os.path.join(d, f), encoding='utf-8', errors='ignore') as fh:
                text += fh.read()
    text = unquote(text)
    for d, f in files:
        if f.lower().endswith(('.mp4', '.webm', '.png', '.jpg', '.jpeg', '.webp')) and f not in text:
            os.remove(os.path.join(d, f))
            print(f"Left out unused media: {f}")

if __name__ == '__main__':
    build_dist()
    remove_unused_media()
    print("dist folder created successfully!")
