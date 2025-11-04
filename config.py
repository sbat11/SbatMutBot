import os
from discord import Intents
from dotenv import load_dotenv

# Bot configuration
BOT_PREFIX = '!'
DATA_FILE = 'madden_league_data.json'

# Load environment variables from .env file
load_dotenv()

def get_intents():
    """Get Discord bot intents"""
    intents = Intents.default()
    intents.message_content = True
    intents.members = True
    return intents

def get_token():
    """Get Discord bot token from environment"""
    token = os.getenv('DISCORD_TOKEN')
    
    if not token:
        print("❌ Discord token not found!")
        print("\nTo set your Discord token:")
        print("1. Get your bot token from: https://discord.com/developers/applications")
        print("2. Set it as an environment variable:")
        print("   export DISCORD_TOKEN='your_token_here'")
        print("\nOr create a .env file with:")
        print("DISCORD_TOKEN=your_token_here")
        return None
    
    # Basic token validation (Discord tokens are typically 59 characters)
    if len(token) < 50:
        print("❌ Invalid token format!")
        print("Discord bot tokens are typically 59 characters long.")
        print("Please check your token and try again.")
        return None
    
    return token

def validate_token(token):
    """Validate Discord bot token format"""
    if not token:
        return False, "Token is empty"
    
    if len(token) < 50:
        return False, "Token appears to be too short"
    
    if not token.startswith('MT') or '.' not in token:
        return False, "Token format appears invalid"
    
    return True, "Token format looks valid"

#Testing Tesseract OCR

 