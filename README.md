# 🏈 Madden League Tracker Bot

A Discord bot that tracks head-to-head records, statistics, and leaderboards for your Madden league. Keep everyone's records organized in one place with beautiful Discord embeds!

## ✨ Features

### 📊 Comprehensive Statistics
- **Player Records**: Wins, losses, win percentage
- **Scoring Stats**: Points scored, points allowed, point differential
- **Streaks**: Current streak, longest win/loss streaks
- **Head-to-Head Records**: Complete history between any two players

### 🏆 Leaderboards & Rankings
- **League Leaderboard**: Sorted by win percentage and total wins
- **Player List**: Overview of all league members
- **Individual Stats**: Detailed breakdown for each player

### 🎮 Easy Game Recording
- Simple commands to record completed games
- Automatic stat updates and streak tracking
- Validation to prevent invalid entries

### 💾 Persistent Data Storage
- JSON-based data storage (no database required)
- Automatic data persistence between bot restarts
- Backup-friendly file format

## 🚀 Quick Start

### 1. Create a Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to the "Bot" section and click "Add Bot"
4. Copy the bot token (you'll need this later)
5. Under "Privileged Gateway Intents", enable:
   - Message Content Intent
   - Server Members Intent

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Environment

Set your Discord bot token as an environment variable:

```bash
export DISCORD_TOKEN="your_bot_token_here"
```

Or create a `.env` file:
```
DISCORD_TOKEN=your_bot_token_here
```

### 4. Invite Bot to Server

Use this URL (replace `YOUR_BOT_CLIENT_ID` with your bot's client ID):
```
https://discord.com/api/oauth2/authorize?client_id=YOUR_BOT_CLIENT_ID&permissions=2048&scope=bot
```

### 5. Run the Bot

```bash
python main.py
```

## 📁 Project Structure

```
SbatMutBot/
├── main.py              # Main bot entry point
├── tracker.py           # Data management and statistics
├── commands.py          # Discord bot commands
├── events.py            # Bot events and error handling
├── config.py            # Configuration and settings
├── requirements.txt     # Python dependencies
├── setup.py            # Setup and installation script
├── README.md           # Documentation
└── .gitignore          # Git ignore rules
```

## 📋 Commands

| Command | Usage | Description |
|---------|-------|-------------|
| `!join [gamertag]` | `!join` or `!join XboxGamer123` | Join the Madden league |
| `!record` | `!record @winner @loser 28 14` | Record a completed game |
| `!stats [@player]` | `!stats` or `!stats @player` | Show player statistics |
| `!h2h` | `!h2h @player1 @player2` | Show head-to-head record |
| `!leaderboard` | `!leaderboard` | Show league leaderboard |
| `!players` | `!players` | List all league players |
| `!help` | `!help` | Show all commands |

## 🎯 Example Usage

### Joining the League
```
!join XboxGamer123
```
*Adds you to the league with your gamertag*

### Recording a Game
```
!record @PlayerA @PlayerB 35 21
```
*Records that PlayerA beat PlayerB 35-21*

### Checking Stats
```
!stats @PlayerA
```
*Shows comprehensive stats for PlayerA*

### Head-to-Head History
```
!h2h @PlayerA @PlayerB
```
*Shows the record between PlayerA and PlayerB*

## 📊 Data Structure

The bot stores all data in `madden_league_data.json`:

```json
{
  "players": {
    "discord_id": {
      "discord_name": "Player Name",
      "gamertag": "XboxGamer123",
      "wins": 5,
      "losses": 2,
      "points_scored": 245,
      "points_allowed": 189,
      "joined_date": "2024-01-15T10:30:00"
    }
  },
  "games": [
    {
      "winner_id": "discord_id",
      "loser_id": "discord_id",
      "winner_score": 35,
      "loser_score": 21,
      "date": "2024-01-15T10:30:00"
    }
  ],
  "head_to_head": {
    "player1_id_player2_id": {
      "wins": 3,
      "losses": 1
    }
  },
  "streaks": {
    "discord_id": {
      "current_streak": 2,
      "longest_win_streak": 4,
      "longest_loss_streak": 2
    }
  }
}
```

## 🔧 Customization

### Adding New Features

The bot is built with a modular structure that makes it easy to add new features:

1. **New Statistics**: Add fields to the player data structure in `tracker.py`
2. **New Commands**: Add new Discord commands in `commands.py`
3. **Data Validation**: Add validation logic in the command functions
4. **UI Enhancements**: Customize Discord embeds for better presentation
5. **Configuration**: Modify settings in `config.py`

### Example: Adding a New Stat

```python
# In tracker.py, add_player method:
'new_stat': 0,

# In tracker.py, record_game method:
self.data['players'][winner_id]['new_stat'] += 1

# In tracker.py, get_player_stats method:
'new_stat': player['new_stat'],

# In commands.py, add the stat to the embed:
embed.add_field(name="New Stat", value=stats['new_stat'], inline=True)
```

### File Organization

- **`main.py`**: Entry point and bot initialization
- **`tracker.py`**: All data management, statistics, and game logic
- **`commands.py`**: All Discord bot commands and their handlers
- **`events.py`**: Bot events, error handling, and status updates
- **`config.py`**: Configuration constants and settings

## 🛠️ Troubleshooting

### Common Issues

1. **Bot not responding**: Check that the bot token is correct and the bot has proper permissions
2. **Commands not working**: Ensure the bot has "Message Content Intent" enabled
3. **Data not saving**: Check file permissions in the bot's directory
4. **Invalid mentions**: Make sure to use @mentions for player parameters

### Permissions Required

The bot needs these permissions:
- Send Messages
- Embed Links
- Read Message History
- Use Slash Commands (if using slash commands)

## 🤝 Contributing

Feel free to fork this project and add your own features! Some ideas:
- Season-based tracking
- Tournament brackets
- Advanced analytics
- Integration with Madden API (if available)
- Web dashboard

## 📝 License

This project is open source. Feel free to use and modify as needed for your league!

---

**Happy gaming! 🏈** 