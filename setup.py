#!/usr/bin/env python3
"""
Setup script for Madden League Tracker Bot
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies. Please run: pip install -r requirements.txt")
        return False
    return True

def check_token():
    """Check if Discord token is set"""
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("❌ Discord token not found!")
        print("\nTo set your Discord token:")
        print("1. Get your bot token from: https://discord.com/developers/applications")
        print("2. Set it as an environment variable:")
        print("   export DISCORD_TOKEN='your_token_here'")
        print("\nOr create a .env file with:")
        print("DISCORD_TOKEN=your_token_here")
        return False
    else:
        print("✅ Discord token found!")
        return True

def create_env_file():
    """Create .env file template"""
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write("# Discord Bot Token\n")
            f.write("DISCORD_TOKEN=your_token_here\n")
        print("📝 Created .env file template")
        print("Please edit .env and add your Discord bot token")

def main():
    print("🏈 Madden League Tracker Bot Setup")
    print("=" * 40)
    
    # Install requirements
    if not install_requirements():
        return
    
    # Create .env file if it doesn't exist
    create_env_file()
    
    # Check token
    if check_token():
        print("\n🎉 Setup complete! You can now run:")
        print("python main.py")
    else:
        print("\n⚠️  Please set your Discord token before running the bot")

if __name__ == "__main__":
    main() 