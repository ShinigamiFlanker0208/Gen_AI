import os
from huggingface_hub import hf_hub_download

# 1. Define the model repository and the specific quantized file
repo_id = "ggml-org/gemma-4-E4B-it-GGUF"
filename = "gemma-4-E4B-it-Q4_K_M.gguf"

# 2. Set your specific D: drive directory here
target_dir = r"D:\Local_LLMs\Gemma4"

# Ensure the directory exists before downloading
os.makedirs(target_dir, exist_ok=True)

print(f"Preparing to download {filename}...")
print(f"Destination: {target_dir}")
print("This may take a few minutes depending on your connection...\n")

# 3. Download the model directly to the target folder
downloaded_path = hf_hub_download(
    repo_id=repo_id,
    filename=filename,
    local_dir=target_dir,
    cache_dir=target_dir # This replaces the old symlink command to protect your C: drive
)

print(f"\nDownload complete! File saved at: {downloaded_path}")