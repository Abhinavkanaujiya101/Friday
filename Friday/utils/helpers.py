import datetime
import os

def get_timestamp():
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

def ensure_directory(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)

def clean_filename(filename):
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    return filename