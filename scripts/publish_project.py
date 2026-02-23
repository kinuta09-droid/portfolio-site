import os
import shutil
import glob
from pathlib import Path

# ※ユーザーのローカル環境に合わせてパスを定義
INBOX_DIR = r"C:\obsidian\Obsidian\00_Inbox\Projects"
ASTRO_CONTENT_DIR = r"C:\obsidian\Obsidian\Dev_Logs\portfolio-site\src\content\projects"

def sync_projects():
    print(f"Syncing projects from {INBOX_DIR} to {ASTRO_CONTENT_DIR}...")
    
    if not os.path.exists(INBOX_DIR):
        print(f"Warning: Inbox directory '{INBOX_DIR}' does not exist. Creating it.")
        os.makedirs(INBOX_DIR, exist_ok=True)
        # テスト用のダミーファイルを作成
        with open(os.path.join(INBOX_DIR, "demo-project.md"), "w", encoding="utf-8") as f:
            f.write("---\n")
            f.write("title: '自動反映テストプロジェクト'\n")
            f.write("date: '2026-02-23'\n")
            f.write("tags: ['Canva', 'YouTube']\n")
            f.write("---\n")
            f.write("これは自動化テスト用のプロジェクト記事です。\n")
    
    os.makedirs(ASTRO_CONTENT_DIR, exist_ok=True)
    
    # MDファイルのコピー
    md_files = glob.glob(os.path.join(INBOX_DIR, "*.md"))
    count = 0
    for f_path in md_files:
        filename = os.path.basename(f_path)
        dest_path = os.path.join(ASTRO_CONTENT_DIR, filename)
        shutil.copy2(f_path, dest_path)
        count += 1
        print(f"Copied: {filename}")
        
    print(f"Sync complete. {count} files copied.")
    print("Run 'npm run build' to generate the static site.")

if __name__ == "__main__":
    sync_projects()
