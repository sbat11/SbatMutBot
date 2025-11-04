import discord
from discord.ext import commands
from tracker import MaddenLeagueTracker

# Initialize tracker
tracker = MaddenLeagueTracker()

def setup_events(bot):
    """Setup bot events and error handling"""
    
    @bot.event
    async def on_ready():
        """Called when the bot is ready"""
        print(f'{bot.user} has connected to Discord!')
        print(f'Bot is in {len(bot.guilds)} guild(s)')
        
        # Set bot status
        await bot.change_presence(
            activity=discord.Game(name="🏈 Madden League | !help")
        )

    @bot.event
    async def on_message(message):
        """Handle incoming messages for automatic game detection"""
        # Ignore bot messages
        if message.author.bot:
            return
        
        # Check if this is a game result message
        game_data = tracker.parse_game_message(
            message.content, 
            str(message.author.id), 
            {}
        )
        
        if game_data:
            # Record the game
            tracker.record_game(
                game_data['winner_id'],
                game_data['loser_id'],
                game_data['winner_score'],
                game_data['loser_score']
            )
            
            # Create confirmation embed
            embed = discord.Embed(
                title="🏈 Game Automatically Recorded!",
                description=f"**{game_data['winner_name']}** defeated **{game_data['loser_name']}**",
                color=discord.Color.green()
            )
            embed.add_field(
                name="Score", 
                value=f"{game_data['winner_score']} - {game_data['loser_score']}", 
                inline=True
            )
            embed.add_field(
                name="Recorded by", 
                value=message.author.display_name, 
                inline=True
            )
            embed.set_footer(text="💡 Tip: You can also use !record @winner @loser score1 score2")
            
            await message.channel.send(embed=embed)
            
            # Add reaction to original message
            await message.add_reaction('✅')
        
        # Process commands (important!)
        await bot.process_commands(message)

    @bot.event
    async def on_command_error(ctx, error):
        """Handle command errors"""
        if isinstance(error, commands.MissingRequiredArgument):
            embed = discord.Embed(
                title="❌ Missing Argument",
                description=f"You're missing a required argument. Use `!help` to see command usage.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
        elif isinstance(error, commands.BadArgument):
            embed = discord.Embed(
                title="❌ Invalid Argument",
                description="One or more arguments are invalid. Check your input and try again.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
        elif isinstance(error, commands.CommandNotFound):
            # Ignore command not found errors to avoid spam
            pass
        else:
            print(f"Error: {error}")
            embed = discord.Embed(
                title="❌ Unexpected Error",
                description="An unexpected error occurred. Please try again or contact an administrator.",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed) 