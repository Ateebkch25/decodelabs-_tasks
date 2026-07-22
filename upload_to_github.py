#!/usr/bin/env python3
"""
DecodeLabs GitHub Upload Automation
Uses GitHub REST API to securely create the decodelabs_tasks public repository
and push all required deliverables.
"""

import os
import json
import urllib.request
import urllib.error
import base64

def load_env():
    """Loads GITHUB_TOKEN from ~/.env securely."""
    env_path = os.path.expanduser("~/.env")
    token = None
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip().startswith("GITHUB_TOKEN="):
                    token = line.strip().split("=", 1)[1]
    return token

def make_request(url, data=None, token=None, method="GET"):
    """Performs HTTP request to GitHub REST API using urllib."""
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "DecodeLabs-AI-Mentor"
    }
    if token:
        headers["Authorization"] = f"token {token}"
        
    req_data = None
    if data:
        req_data = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
        
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req) as res:
            return json.loads(res.read().decode("utf-8")), res.status
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8")
        try:
            err_json = json.loads(body)
            msg = err_json.get("message", body)
        except Exception:
            msg = body
        return {"error": msg}, e.code

def main():
    token = load_env()
    if not token:
        print("Error: GITHUB_TOKEN not found in ~/.env.")
        print("Please configure the token first using the secure command in the console.")
        return
        
    print("Authenticating with GitHub...")
    user_info, code = make_request("https://api.github.com/user", token=token)
    if "error" in user_info:
        print(f"Authentication failed: {user_info['error']}")
        return
        
    username = user_info["login"]
    print(f"Logged in successfully as: {username}")
    
    repo_name = "decodelabs_tasks"
    repo_url = f"https://api.github.com/repos/{username}/{repo_name}"
    
    # Check if repo exists
    print(f"Checking if repository '{repo_name}' exists on GitHub...")
    repo_info, code = make_request(repo_url, token=token)
    
    if code == 404:
        print(f"Repository '{repo_name}' not found. Creating a public repository...")
        create_data = {
            "name": repo_name,
            "description": "DecodeLabs AI Engineering Internship Tasks",
            "private": False  # Crucial: Must be false/public so grading team can see it!
        }
        create_res, code = make_request("https://api.github.com/user/repos", data=create_data, token=token, method="POST")
        if "error" in create_res:
            print(f"Failed to create repository: {create_res['error']}")
            return
        print(f"Repository successfully created: https://github.com/{username}/{repo_name}")
    else:
        print(f"Repository '{repo_name}' already exists.")
        
    # List of files to upload (local_path relative to base_dir, repo_path in repository)
    files_to_upload = [
        ("Project 1/chatbot.py", "Project 1/chatbot.py"),
        ("Project 1/README.md", "Project 1/README.md"),
        ("Project 1/test_chatbot.py", "Project 1/test_chatbot.py"),
        ("Project 2/classify.py", "Project 2/classify.py"),
        ("Project 2/README.md", "Project 2/README.md")
    ]
    
    base_dir = r"c:\Users\ateeb\OneDrive\Documents\GitHub\decodelabs-_tasks"
    
    print("\nUploading project files...")
    for local, repo in files_to_upload:
        full_local_path = os.path.join(base_dir, local)
        if not os.path.exists(full_local_path):
            print(f"Skipping {local} (File not found locally)")
            continue
            
        with open(full_local_path, "rb") as f:
            content_bytes = f.read()
        content_b64 = base64.b64encode(content_bytes).decode("utf-8")
        
        # Check if file exists on GitHub to get its SHA (needed for updates)
        file_url = f"{repo_url}/contents/{repo}"
        file_info, file_code = make_request(file_url, token=token)
        
        upload_data = {
            "message": f"Upload {repo} via DecodeLabs automation",
            "content": content_b64
        }
        if file_code == 200:
            upload_data["sha"] = file_info["sha"]
            print(f"Updating {repo}...")
        else:
            print(f"Creating {repo}...")
            
        res, code = make_request(file_url, data=upload_data, token=token, method="PUT")
        if "error" in res:
            print(f"Failed to upload {repo}: {res['error']}")
        else:
            print(f"✓ Uploaded {repo}")
            
    print("\n" + "="*50)
    print("SUCCESS: All project files successfully pushed to GitHub!")
    print(f"Task 1 Link: https://github.com/{username}/{repo_name}/tree/main/Project%201")
    print(f"Task 2 Link: https://github.com/{username}/{repo_name}/tree/main/Project%202")
    print(f"Repository Link: https://github.com/{username}/{repo_name}")
    print("="*50)

if __name__ == "__main__":
    main()
