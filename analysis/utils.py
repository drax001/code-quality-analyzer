import os
import tempfile
from git import Repo

def clone_repo(repo_url, base_dir):
    try:
        # ✅ Ensure the base directory exists
        os.makedirs(base_dir, exist_ok=True)

        temp_dir = tempfile.mkdtemp(dir=base_dir)
        Repo.clone_from(repo_url, temp_dir)
        return temp_dir
    except Exception as e:
        print(f"Error cloning repo: {e}")
        return None
