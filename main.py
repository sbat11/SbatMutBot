import discord
from discord.ext import commands
import os

# Import our modules
from config import get_intents, get_token, validate_token, BOT_PREFIX
from commands import setup_commands
from events import setup_events

def main():
    """Main function to run the bot"""
    # Get bot token
    TOKEN = get_token()
    if not TOKEN:
        return
    
    # Validate token format
    is_valid, message = validate_token(TOKEN)
    if not is_valid:
        print(f"❌ Token validation failed: {message}")
        print("Please check your Discord bot token and try again.")
        return
    
    print("✅ Token format looks valid!")
    print("🔄 Attempting to connect to Discord...")
    
    try:
        # Create bot instance (disable default help to use our custom one)
        bot = commands.Bot(command_prefix=BOT_PREFIX, intents=get_intents(), help_command=None)
        
        # Setup commands and events
        setup_commands(bot)
        setup_events(bot)
        
        # Run the bot
        print("Starting Madden League Tracker Bot...")
        bot.run(TOKEN)
        
    except discord.errors.LoginFailure:
        print("❌ Login failed! Invalid bot token.")
        print("Please check your Discord bot token and make sure:")
        print("1. The token is correct and complete")
        print("2. The bot application exists and is active")
        print("3. You copied the entire token (it should be ~59 characters)")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        print("Please check your internet connection and try again.")

if __name__ == "__main__":
    main()
