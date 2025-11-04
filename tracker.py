import json
import datetime
import os
import re
from typing import Dict, List, Optional, Tuple

class MaddenLeagueTracker:
    def __init__(self):
        self.data = self.load_data()
    
    def load_data(self) -> Dict:
        """Load data from JSON file"""
        if os.path.exists('madden_league_data.json'):
            try:
                with open('madden_league_data.json', 'r') as f:
                    return json.load(f)
            except:
                pass
        return {
            'players': {},
            'games': [],
            'head_to_head': {},
            'streaks': {}
        }
    
    def save_data(self):
        """Save data to JSON file"""
        with open('madden_league_data.json', 'w') as f:
            json.dump(self.data, f, indent=2)
    
    def add_player(self, discord_id: str, discord_name: str, gamertag: str = None):
        """Add a new player to the league"""
        if discord_id not in self.data['players']:
            self.data['players'][discord_id] = {
                'discord_name': discord_name,
                'gamertag': gamertag,
                'wins': 0,
                'losses': 0,
                'points_scored': 0,
                'points_allowed': 0,
                'joined_date': datetime.datetime.now().isoformat()
            }
            self.data['streaks'][discord_id] = {
                'current_streak': 0,
                'longest_win_streak': 0,
                'longest_loss_streak': 0
            }
            self.save_data()
            return True
        return False
    
    def record_game(self, winner_id: str, loser_id: str, winner_score: int, loser_score: int):
        """Record a completed game"""
        game = {
            'winner_id': winner_id,
            'loser_id': loser_id,
            'winner_score': winner_score,
            'loser_score': loser_score,
            'date': datetime.datetime.now().isoformat()
        }
        
        self.data['games'].append(game)
        
        # Update player records
        self.data['players'][winner_id]['wins'] += 1
        self.data['players'][winner_id]['points_scored'] += winner_score
        self.data['players'][winner_id]['points_allowed'] += loser_score
        
        self.data['players'][loser_id]['losses'] += 1
        self.data['players'][loser_id]['points_scored'] += loser_score
        self.data['players'][loser_id]['points_allowed'] += winner_score
        
        # Update head-to-head records
        h2h_key = f"{winner_id}_{loser_id}"
        if h2h_key not in self.data['head_to_head']:
            self.data['head_to_head'][h2h_key] = {'wins': 0, 'losses': 0}
        self.data['head_to_head'][h2h_key]['wins'] += 1
        
        # Update streaks
        self._update_streaks(winner_id, True)
        self._update_streaks(loser_id, False)
        
        self.save_data()
    
    def parse_game_message(self, message_content: str, author_id: str, players_dict: Dict[str, str]) -> Optional[Dict]:
        """
        Parse a natural language game result message
        Returns game data if valid, None if not a game result
        """
        # Convert to lowercase for easier parsing
        content = message_content.lower().strip()
        
        # Skip if it's a bot command
        if content.startswith('!'):
            return None
        
        # Common game result patterns
        patterns = [
            # "PlayerA beat PlayerB 35-21"
            r'(\w+)\s+(?:beat|defeated|won|wins?)\s+(\w+)\s+(\d+)[-–](\d+)',
            # "PlayerA 35 PlayerB 21"
            r'(\w+)\s+(\d+)\s+(\w+)\s+(\d+)',
            # "PlayerA vs PlayerB: 35-21"
            r'(\w+)\s+vs\s+(\w+)[:\s]+(\d+)[-–](\d+)',
            # "PlayerA over PlayerB 35-21"
            r'(\w+)\s+over\s+(\w+)\s+(\d+)[-–](\d+)',
            # "PlayerA defeats PlayerB 35-21"
            r'(\w+)\s+defeats?\s+(\w+)\s+(\d+)[-–](\d+)',
        ]
        
        for pattern in patterns:
            match = re.search(pattern, content)
            if match:
                player1_name = match.group(1).strip()
                player2_name = match.group(2).strip()
                score1 = int(match.group(3))
                score2 = int(match.group(4))
                
                # Find player IDs by name
                player1_id = None
                player2_id = None
                
                for player_id, player_data in self.data['players'].items():
                    if player_data['discord_name'].lower() == player1_name:
                        player1_id = player_id
                    elif player_data['discord_name'].lower() == player2_name:
                        player2_id = player_id
                
                if player1_id and player2_id:
                    # Determine winner and loser
                    if score1 > score2:
                        winner_id, loser_id = player1_id, player2_id
                        winner_score, loser_score = score1, score2
                    elif score2 > score1:
                        winner_id, loser_id = player2_id, player1_id
                        winner_score, loser_score = score2, score1
                    else:
                        # Tie game - not supported yet
                        return None
                    
                    return {
                        'winner_id': winner_id,
                        'loser_id': loser_id,
                        'winner_score': winner_score,
                        'loser_score': loser_score,
                        'winner_name': self.data['players'][winner_id]['discord_name'],
                        'loser_name': self.data['players'][loser_id]['discord_name']
                    }
        
        return None
    
    def _update_streaks(self, player_id: str, won: bool):
        """Update player streaks"""
        if player_id not in self.data['streaks']:
            self.data['streaks'][player_id] = {
                'current_streak': 0,
                'longest_win_streak': 0,
                'longest_loss_streak': 0
            }
        
        streak = self.data['streaks'][player_id]
        
        if won:
            if streak['current_streak'] >= 0:
                streak['current_streak'] += 1
            else:
                streak['current_streak'] = 1
            streak['longest_win_streak'] = max(streak['longest_win_streak'], streak['current_streak'])
        else:
            if streak['current_streak'] <= 0:
                streak['current_streak'] -= 1
            else:
                streak['current_streak'] = -1
            streak['longest_loss_streak'] = max(streak['longest_loss_streak'], abs(streak['current_streak']))
    
    def get_player_stats(self, player_id: str) -> Optional[Dict]:
        """Get comprehensive stats for a player"""
        if player_id not in self.data['players']:
            return None
        
        player = self.data['players'][player_id]
        streak = self.data['streaks'].get(player_id, {})
        
        total_games = player['wins'] + player['losses']
        win_percentage = (player['wins'] / total_games * 100) if total_games > 0 else 0
        
        return {
            'discord_name': player['discord_name'],
            'gamertag': player['gamertag'],
            'wins': player['wins'],
            'losses': player['losses'],
            'win_percentage': round(win_percentage, 1),
            'points_scored': player['points_scored'],
            'points_allowed': player['points_allowed'],
            'point_differential': player['points_scored'] - player['points_allowed'],
            'current_streak': streak.get('current_streak', 0),
            'longest_win_streak': streak.get('longest_win_streak', 0),
            'longest_loss_streak': streak.get('longest_loss_streak', 0)
        }
    
    def get_head_to_head(self, player1_id: str, player2_id: str) -> Dict:
        """Get head-to-head record between two players"""
        h2h_key1 = f"{player1_id}_{player2_id}"
        h2h_key2 = f"{player2_id}_{player1_id}"
        
        p1_wins = self.data['head_to_head'].get(h2h_key1, {}).get('wins', 0)
        p2_wins = self.data['head_to_head'].get(h2h_key2, {}).get('wins', 0)
        
        return {
            'player1_wins': p1_wins,
            'player2_wins': p2_wins,
            'total_games': p1_wins + p2_wins
        }
    
    def get_leaderboard(self) -> List[Dict]:
        """Get sorted leaderboard by win percentage"""
        players = []
        for player_id, player_data in self.data['players'].items():
            total_games = player_data['wins'] + player_data['losses']
            if total_games > 0:
                win_percentage = player_data['wins'] / total_games
                players.append({
                    'id': player_id,
                    'name': player_data['discord_name'],
                    'wins': player_data['wins'],
                    'losses': player_data['losses'],
                    'win_percentage': win_percentage,
                    'total_games': total_games
                })
        
        return sorted(players, key=lambda x: (x['win_percentage'], x['wins']), reverse=True)
    
    def get_all_players(self) -> Dict:
        """Get all players data"""
        return self.data['players']
    
    def is_player_registered(self, player_id: str) -> bool:
        """Check if a player is registered in the league"""
        return player_id in self.data['players'] 