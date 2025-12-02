"""
Fetch 2024-25 NBA Season Data
Including team stats, schedules, and back-to-back game calculations
"""

import pandas as pd
from nba_api.stats.endpoints import leaguedashteamstats, leaguegamefinder
from nba_api.stats.static import teams
from datetime import datetime, timedelta
import time

print("="*80)
print("Fetching 2024-25 NBA Season Data")
print("="*80)

# 1. Fetch Team Statistics for 2024-25 Season
print("\n1. Fetching team statistics...")
try:
    team_stats_api = leaguedashteamstats.LeagueDashTeamStats(
        season='2024-25',
        season_type_all_star='Regular Season',
        per_mode_detailed='PerGame'
    )
    team_stats_df = team_stats_api.get_data_frames()[0]

    # Select and rename relevant columns
    team_stats = team_stats_df[[
        'TEAM_NAME', 'GP', 'W', 'L', 'W_PCT',
        'PTS', 'FG_PCT', 'FG3_PCT', 'FT_PCT',
        'REB', 'AST', 'TOV', 'STL', 'BLK',
        'PLUS_MINUS'
    ]].copy()

    team_stats.columns = [
        'Team', 'Games_Played', 'Wins', 'Losses', 'Win_Pct',
        'Points_Per_Game', 'FG_Pct', 'Three_PT_Pct', 'FT_Pct',
        'Rebounds_Per_Game', 'Assists_Per_Game', 'Turnovers_Per_Game',
        'Steals_Per_Game', 'Blocks_Per_Game', 'Plus_Minus'
    ]

    team_stats.to_csv('nba_team_stats_2024_25.csv', index=False)
    print(f"✓ Fetched stats for {len(team_stats)} teams")
    print(f"✓ Saved to: nba_team_stats_2024_25.csv")
    print(f"\nSample data:")
    print(team_stats.head(5))

except Exception as e:
    print(f"✗ Error fetching team stats: {e}")
    team_stats = None

time.sleep(1)  # Be nice to the API

# 2. Fetch Game Log Data to Calculate Back-to-Back Games
print("\n\n2. Fetching game schedule data...")
try:
    # Get all teams
    all_teams = teams.get_teams()

    # We'll fetch game logs and calculate back-to-backs
    schedule_data = []

    print("   Fetching game logs for each team (this may take a minute)...")

    for i, team in enumerate(all_teams[:30]):  # All 30 NBA teams
        try:
            team_name = team['full_name']
            team_id = team['id']

            # Fetch games for this team
            gamefinder = leaguegamefinder.LeagueGameFinder(
                team_id_nullable=team_id,
                season_nullable='2024-25',
                season_type_nullable='Regular Season'
            )
            games = gamefinder.get_data_frames()[0]

            if not games.empty:
                # Sort by game date
                games['GAME_DATE'] = pd.to_datetime(games['GAME_DATE'])
                games = games.sort_values('GAME_DATE')

                # Calculate back-to-backs
                games['Days_Rest'] = games['GAME_DATE'].diff().dt.days
                b2b_count = (games['Days_Rest'] == 1).sum()

                schedule_data.append({
                    'Team': team_name,
                    'Total_Games': len(games),
                    'Back_to_Back_Games': b2b_count,
                    'First_Game': games['GAME_DATE'].min(),
                    'Last_Game': games['GAME_DATE'].max()
                })

                print(f"   [{i+1}/30] {team_name}: {len(games)} games, {b2b_count} B2B")

            time.sleep(0.6)  # Rate limiting

        except Exception as e:
            print(f"   ✗ Error for {team_name}: {e}")
            continue

    schedule_df = pd.DataFrame(schedule_data)
    schedule_df.to_csv('nba_schedule_b2b_2024_25.csv', index=False)

    print(f"\n✓ Schedule data saved to: nba_schedule_b2b_2024_25.csv")
    print(f"\nBack-to-Back Games Summary:")
    print(schedule_df[['Team', 'Total_Games', 'Back_to_Back_Games']])

except Exception as e:
    print(f"✗ Error fetching schedule data: {e}")
    schedule_df = None

# 3. Calculate opponent statistics if we have team stats
if team_stats is not None:
    print("\n\n3. Fetching opponent statistics...")
    try:
        opp_stats_api = leaguedashteamstats.LeagueDashTeamStats(
            season='2024-25',
            season_type_all_star='Regular Season',
            measure_type_detailed_defense='Opponent',
            per_mode_detailed='PerGame'
        )
        opp_stats_df = opp_stats_api.get_data_frames()[0]

        # Get opponent points
        opp_points = opp_stats_df[['TEAM_NAME', 'OPP_PTS']].copy()
        opp_points.columns = ['Team', 'Opp_Points_Per_Game']

        # Merge with team stats
        team_stats_full = pd.merge(team_stats, opp_points, on='Team', how='left')
        team_stats_full['Point_Differential'] = (
            team_stats_full['Points_Per_Game'] - team_stats_full['Opp_Points_Per_Game']
        )

        # Merge with schedule data
        if schedule_df is not None:
            team_stats_full = pd.merge(
                team_stats_full,
                schedule_df[['Team', 'Back_to_Back_Games']],
                on='Team',
                how='left'
            )

        team_stats_full.to_csv('nba_complete_stats_2024_25.csv', index=False)
        print(f"✓ Complete stats saved to: nba_complete_stats_2024_25.csv")

    except Exception as e:
        print(f"✗ Error with opponent stats: {e}")

print("\n" + "="*80)
print("DATA FETCH COMPLETE!")
print("="*80)
print("\nFiles created:")
print("  1. nba_team_stats_2024_25.csv - Team performance statistics")
print("  2. nba_schedule_b2b_2024_25.csv - Schedule & back-to-back games")
print("  3. nba_complete_stats_2024_25.csv - Combined dataset")
print("\nYou also have:")
print("  4. data-956Jc.csv - Game-by-game injury data")
print("\n✓ Ready for analysis!")
print("="*80)
