#!/usr/bin/env python3
"""
Portfolio Configuration Setup
Interactive script to configure your portfolio settings
"""

import json
from pathlib import Path

def setup_portfolio_config():
    """Interactive setup for portfolio configuration"""
    print("🎨 AI Portfolio Configuration Setup")
    print("=" * 50)
    
    config_path = Path(__file__).parent / "config.json"
    
    # Load existing config
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except FileNotFoundError:
        print("❌ config.json not found!")
        return
    
    # Get user inputs
    print("\n📝 Let's set up your portfolio information:")
    
    # Portfolio settings
    portfolio_settings = config.get("portfolio_settings", {})
    
    name = input(f"👤 Your name [{portfolio_settings.get('author_name', 'Your Name')}]: ").strip()
    if name:
        portfolio_settings["author_name"] = name
    
    github_username = input(f"🐙 GitHub username [{portfolio_settings.get('github_username', 'yourusername')}]: ").strip()
    if github_username:
        portfolio_settings["github_username"] = github_username
        portfolio_settings["github_base_url"] = f"https://github.com/{github_username}"
    
    email = input(f"📧 Email [{portfolio_settings.get('email', 'your.email@example.com')}]: ").strip()
    if email:
        portfolio_settings["email"] = email
    
    linkedin = input(f"💼 LinkedIn profile URL [{portfolio_settings.get('linkedin_url', 'https://linkedin.com/in/your-profile')}]: ").strip()
    if linkedin:
        portfolio_settings["linkedin_url"] = linkedin
    
    # Update config
    config["portfolio_settings"] = portfolio_settings
    
    # Ask about project folders
    print("\n📁 Project folder configuration:")
    print("Current project type mappings:")
    
    project_types = config.get("project_types", {})
    for folder, settings in project_types.items():
        print(f"  📂 {folder} → {settings.get('type', 'unknown')}")
    
    add_folders = input("\n➕ Add custom project folders? (y/n) [n]: ").strip().lower()
    if add_folders == 'y':
        while True:
            folder_name = input("📂 Folder name (or press Enter to finish): ").strip()
            if not folder_name:
                break
            
            folder_type = input(f"🏷️  Type for '{folder_name}' (kaggle/personal/learning/other): ").strip()
            if folder_type:
                project_types[folder_name] = {
                    "type": folder_type,
                    "icon": "fas fa-folder",
                    "color": "#6366F1"
                }
    
    config["project_types"] = project_types
    
    # Save updated config
    try:
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        
        print("\n✅ Configuration saved successfully!")
        print(f"📄 Config file: {config_path}")
        
        # Show summary
        print("\n📋 Configuration Summary:")
        print(f"👤 Name: {portfolio_settings.get('author_name')}")
        print(f"🐙 GitHub: {portfolio_settings.get('github_base_url')}")
        print(f"📧 Email: {portfolio_settings.get('email')}")
        print(f"📁 Project folders: {len(project_types)} configured")
        
        print("\n🚀 Next steps:")
        print("1. Run: python portfolio_scanner.py")
        print("2. Run: python serve_portfolio.py")
        print("3. Open: http://localhost:8000")
        
    except Exception as e:
        print(f"❌ Error saving config: {e}")

def validate_github_username(username):
    """Validate GitHub username format"""
    import re
    if not username:
        return False
    
    # GitHub username rules
    pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9-]*[a-zA-Z0-9])?$'
    return re.match(pattern, username) and len(username) <= 39

def test_github_connection(username):
    """Test if GitHub username exists"""
    try:
        import urllib.request
        url = f"https://api.github.com/users/{username}"
        with urllib.request.urlopen(url) as response:
            return response.status == 200
    except:
        return False

if __name__ == "__main__":
    setup_portfolio_config()