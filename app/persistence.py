import csv
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / 'posts.csv'

def ensure_csv_exists():
    if not CSV_PATH.exists():
        CSV_PATH.write_text('title,content\n', encoding='utf-8')

def load_posts():
    posts = []
    if not CSV_PATH.exists():
        return posts
    with CSV_PATH.open('r', encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            posts.append({'title': row.get('title', ''), 'content': row.get('content', '')})
    return posts

def append_post(title, content):
    file_exists = CSV_PATH.exists()
    with CSV_PATH.open('a', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'content'])
        if not file_exists or CSV_PATH.stat().st_size == 0:
            writer.writeheader()
        writer.writerow({'title': title, 'content': content})
