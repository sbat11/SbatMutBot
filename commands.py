import discord
from discord.ext import commands
import datetime
from tracker import MaddenLeagueTracker
from discord import ui
from discord.ui import Button, View

# Initialize tracker
tracker = MaddenLeagueTracker()

def setup_commands(bot):
    """Setup all bot commands"""
    
    @bot.command(name='join')
    async def join_league(ctx, gamertag: str = None):
        """Join the Madden league"""
        discord_id = str(ctx.author.id)
        discord_name = ctx.author.display_name
        
        if tracker.add_player(discord_id, discord_name, gamertag):
            embed = discord.Embed(
                title="🎮 Welcome to the Madden League!",
                description=f"**{discord_name}** has joined the league!",
                color=discord.Color.green()
            )
            if gamertag:
                embed.add_field(name="Gamertag", value=gamertag, inline=False)
            embed.add_field(name="Total Players", value=len(tracker.data['players']), inline=True)
        else:
            embed = discord.Embed(
                title="❌ Already in League",
                description="You're already registered in the Madden league!",
                color=discord.Color.red()
            )
        
        await ctx.send(embed=embed)

    @bot.command(name='record')
    async def record_game(ctx, winner: discord.Member, loser: discord.Member, winner_score: int, loser_score: int):
        """Record a completed game"""
        winner_id = str(winner.id)
        loser_id = str(loser.id)
        
        # Validate players are in the league
        if not tracker.is_player_registered(winner_id) or not tracker.is_player_registered(loser_id):
            embed = discord.Embed(
                title="❌ Player Not Found",
                description="Both players must be registered in the league first!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        # Validate scores
        if winner_score <= loser_score:
            embed = discord.Embed(
                title="❌ Invalid Score",
                description="Winner's score must be higher than loser's score!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        tracker.record_game(winner_id, loser_id, winner_score, loser_score)
        
        embed = discord.Embed(
            title="🏈 Game Recorded!",
            description=f"**{winner.display_name}** defeated **{loser.display_name}**",
            color=discord.Color.green()
        )
        embed.add_field(name="Score", value=f"{winner_score} - {loser_score}", inline=True)
        embed.add_field(name="Date", value=datetime.datetime.now().strftime("%m/%d/%Y"), inline=True)
        
        await ctx.send(embed=embed)

    @bot.command(name='stats')
    async def player_stats(ctx, player: discord.Member = None):
        """Show player statistics"""
        if player is None:
            player = ctx.author
        
        player_id = str(player.id)
        stats = tracker.get_player_stats(player_id)
        
        if not stats:
            embed = discord.Embed(
                title="❌ Player Not Found",
                description="This player is not registered in the league!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        embed = discord.Embed(
            title=f"📊 {stats['discord_name']}'s Stats",
            color=discord.Color.blue()
        )
        
        if stats['gamertag']:
            embed.add_field(name="Gamertag", value=stats['gamertag'], inline=True)
        
        embed.add_field(name="Record", value=f"{stats['wins']}-{stats['losses']}", inline=True)
        embed.add_field(name="Win %", value=f"{stats['win_percentage']}%", inline=True)
        embed.add_field(name="Points Scored", value=stats['points_scored'], inline=True)
        embed.add_field(name="Points Allowed", value=stats['points_allowed'], inline=True)
        embed.add_field(name="Point Differential", value=stats['point_differential'], inline=True)
        
        streak_text = f"{stats['current_streak']} {'W' if stats['current_streak'] > 0 else 'L'}"
        embed.add_field(name="Current Streak", value=streak_text, inline=True)
        embed.add_field(name="Longest Win Streak", value=stats['longest_win_streak'], inline=True)
        embed.add_field(name="Longest Loss Streak", value=stats['longest_loss_streak'], inline=True)
        
        await ctx.send(embed=embed)

    @bot.command(name='h2h')
    async def head_to_head(ctx, player1: discord.Member, player2: discord.Member):
        """Show head-to-head record between two players"""
        player1_id = str(player1.id)
        player2_id = str(player2.id)
        
        if not tracker.is_player_registered(player1_id) or not tracker.is_player_registered(player2_id):
            embed = discord.Embed(
                title="❌ Player Not Found",
                description="Both players must be registered in the league!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        h2h = tracker.get_head_to_head(player1_id, player2_id)
        
        embed = discord.Embed(
            title="🤝 Head-to-Head Record",
            description=f"**{player1.display_name}** vs **{player2.display_name}**",
            color=discord.Color.purple()
        )
        
        embed.add_field(name=f"{player1.display_name} Wins", value=h2h['player1_wins'], inline=True)
        embed.add_field(name=f"{player2.display_name} Wins", value=h2h['player2_wins'], inline=True)
        embed.add_field(name="Total Games", value=h2h['total_games'], inline=True)
        
        if h2h['total_games'] > 0:
            p1_win_pct = (h2h['player1_wins'] / h2h['total_games']) * 100
            embed.add_field(name=f"{player1.display_name} Win %", value=f"{p1_win_pct:.1f}%", inline=True)
            p2_win_pct = (h2h['player2_wins'] / h2h['total_games']) * 100
            embed.add_field(name=f"{player2.display_name} Win %", value=f"{p2_win_pct:.1f}%", inline=True)
        
        await ctx.send(embed=embed)

    @bot.command(name='leaderboard')
    async def show_leaderboard(ctx):
        """Show the league leaderboard"""
        leaderboard = tracker.get_leaderboard()
        
        if not leaderboard:
            embed = discord.Embed(
                title="❌ No Players",
                description="No players are registered in the league yet!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        embed = discord.Embed(
            title="🏆 Madden League Leaderboard",
            color=discord.Color.gold()
        )
        
        for i, player in enumerate(leaderboard[:10], 1):  # Top 10
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            embed.add_field(
                name=f"{medal} {player['name']}",
                value=f"Record: {player['wins']}-{player['losses']} ({player['win_percentage']:.1f}%)",
                inline=False
            )
        
        await ctx.send(embed=embed)

    @bot.command(name='players')
    async def list_players(ctx):
        """List all players in the league"""
        players = tracker.get_all_players()
        
        if not players:
            embed = discord.Embed(
                title="❌ No Players",
                description="No players are registered in the league yet!",
                color=discord.Color.red()
            )
            await ctx.send(embed=embed)
            return
        
        embed = discord.Embed(
            title="👥 League Players",
            description=f"Total Players: {len(players)}",
            color=discord.Color.blue()
        )
        
        for player_id, player_data in players.items():
            total_games = player_data['wins'] + player_data['losses']
            win_pct = (player_data['wins'] / total_games * 100) if total_games > 0 else 0
            
            player_text = f"Record: {player_data['wins']}-{player_data['losses']} ({win_pct:.1f}%)"
            if player_data['gamertag']:
                player_text += f" | GT: {player_data['gamertag']}"
            
            embed.add_field(
                name=player_data['discord_name'],
                value=player_text,
                inline=True
            )
        
        await ctx.send(embed=embed)

    @bot.command(name='log')
    async def show_logging_examples(ctx):
        """Show examples of how to log games naturally"""
        embed = discord.Embed(
            title="📝 How to Log Games Naturally",
            description="Just type any of these formats in the channel and the bot will automatically record the game!",
            color=discord.Color.blue()
        )
        
        examples = [
            "**PlayerA beat PlayerB 35-21**",
            "**PlayerA defeated PlayerB 28-14**",
            "**PlayerA won against PlayerB 42-17**",
            "**PlayerA 35 PlayerB 21**",
            "**PlayerA vs PlayerB: 28-14**",
            "**PlayerA over PlayerB 42-17**",
            "**PlayerA defeats PlayerB 35-21**"
        ]
        
        for example in examples:
            embed.add_field(name="Example", value=example, inline=False)
        
        embed.add_field(
            name="💡 Tips", 
            value="• Use exact player names as they appear in Discord\n• Make sure both players are registered with !join\n• The bot will automatically determine winner/loser", 
            inline=False
        )
        
        embed.add_field(
            name="Alternative", 
            value="You can also use: `!record @winner @loser score1 score2`", 
            inline=False
        )
        
        await ctx.send(embed=embed)

    @bot.command(name='help')
    async def show_help(ctx):
        """Show available commands"""
        embed = discord.Embed(
            title="🤖 Madden League Tracker Commands",
            description="Here are all the available commands:",
            color=discord.Color.blue()
        )
        
        commands_info = [
            ("!join [gamertag]", "Join the Madden league"),
            ("!record @winner @loser winner_score loser_score", "Record a completed game"),
            ("!stats [@player]", "Show player statistics (defaults to yourself)"),
            ("!h2h @player1 @player2", "Show head-to-head record between two players"),
            ("!leaderboard", "Show the league leaderboard"),
            ("!players", "List all players in the league"),
            ("!log", "Show examples of natural game logging"),
            ("!help", "Show this help message")
        ]
        
        for cmd, desc in commands_info:
            embed.add_field(name=cmd, value=desc, inline=False)
        
        embed.add_field(
            name="🎯 Natural Game Logging", 
            value="You can also just type game results naturally like:\n**PlayerA beat PlayerB 35-21**\nThe bot will automatically record it!", 
            inline=False
        )
        
        embed.set_footer(text="Use @mentions to specify players in commands")
        
        await ctx.send(embed=embed) 