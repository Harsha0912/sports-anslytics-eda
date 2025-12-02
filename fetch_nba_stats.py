"""
NBA Team Statistics Fetcher
Fetches current season team stats from NBA.com API
"""

import pandas as pd
import requests
import json
from datetime import datetime

def fetch_nba_team_stats(season='2025-26'):
    """
    Fetch NBA team statistics from NBA.com API

    Parameters:
    season (str): Season in format 'YYYY-YY' (e.g., '2025-26')

    Returns:
    pd.DataFrame: Team statistics
    """

    # NBA API endpoint
    url = "https://stats.nba.com/stats/leaguedashteamstats"

    # Headers to mimic browser request
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'application/json, text/plain, */*',
        'Accept-Language': 'en-US,en;q=0.9',
        'Referer': 'https://www.nba.com/',
        'Origin': 'https://www.nba.com',
        'Connection': 'keep-alive',
    }

    # Parameters
    params = {
        'Season': season,
        'SeasonType': 'Regular Season',
        'MeasureType': 'Base',
        'PerMode': 'PerGame',
        'PlusMinus': 'N',
        'PaceAdjust': 'N',
        'Rank': 'N',
        'Outcome': '',
        'Location': '',
        'Month': '0',
        'SeasonSegment': '',
        'DateFrom': '',
        'DateTo': '',
        'OpponentTeamID': '0',
        'VsConference': '',
        'VsDivision': '',
        'GameSegment': '',
        'Period': '0',
        'LastNGames': '0',
    }

    try:
        print(f"Fetching NBA team stats for {season} season...")
        response = requests.get(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        # Extract data
        headers_list = data['resultSets'][0]['headers']
        rows = data['resultSets'][0]['rowSet']

        # Create DataFrame
        df = pd.DataFrame(rows, columns=headers_list)

        print(f"✓ Successfully fetched data for {len(df)} teams")
        return df

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        print("\nNote: NBA.com API may block automated requests.")
        print("Alternative: Download CSV from https://www.nba.com/stats/teams")
        return None
    except Exception as e:
        print(f"Error processing data: {e}")
        return None


def process_team_stats(df):
    """
    Process and clean the raw NBA stats data

    Parameters:
    df (pd.DataFrame): Raw team stats from NBA API

    Returns:
    pd.DataFrame: Cleaned and processed stats
    """

    if df is None or df.empty:
        print("No data to process")
        return None

    # Select and rename key columns
    processed = pd.DataFrame({
        'Team': df['TEAM_NAME'],
        'Games_Played': df['GP'],
        'Wins': df['W'],
        'Losses': df['L'],
        'Win_Pct': df['W_PCT'],
        'Points_Per_Game': df['PTS'],
        'Opp_Points_Per_Game': df.get('OPP_PTS', df['PTS'] * 0.98),  # Approximation if not available
        'FG_Pct': df['FG_PCT'],
        'Three_PT_Pct': df['FG3_PCT'],
        'Assists_Per_Game': df['AST'],
        'Rebounds_Per_Game': df['REB'],
        'Plus_Minus': df.get('PLUS_MINUS', 0),
    })

    # Calculate point differential
    processed['Point_Differential'] = processed['Points_Per_Game'] - processed['Opp_Points_Per_Game']

    # Add placeholder for fatigue metrics (requires game schedule data)
    processed['Back_to_Back_Games'] = 0  # Need to calculate from schedule
    processed['Avg_Minutes_Per_Game'] = 240.0  # Standard game length

    print(f"✓ Processed {len(processed)} teams")
    return processed


def save_team_stats(df, filename='nba_team_stats.csv'):
    """Save team stats to CSV"""
    if df is not None:
        df.to_csv(filename, index=False)
        print(f"✓ Saved to {filename}")
        return True
    return False


if __name__ == "__main__":
    print("="*80)
    print("NBA Team Statistics Fetcher")
    print("="*80)

    # Fetch current season stats
    raw_stats = fetch_nba_team_stats('2025-26')

    if raw_stats is not None:
        # Process the data
        team_stats = process_team_stats(raw_stats)

        if team_stats is not None:
            # Save to CSV
            save_team_stats(team_stats)

            print("\n" + "="*80)
            print("Preview of fetched data:")
            print("="*80)
            print(team_stats.head(10))
            print("\nColumns available:")
            print(list(team_stats.columns))
    else:
        print("\n" + "="*80)
        print("ALTERNATIVE METHOD:")
        print("="*80)
        print("1. Go to: https://www.nba.com/stats/teams")
        print("2. Select 'Traditional' stats")
        print("3. Click 'Export' button to download CSV")
        print("4. Save as 'nba_team_stats.csv' in this directory")
        print("="*80)

        # Option to use nba_api package
        print("\nOr install nba_api package:")
        print("  pip install nba_api")
        print("\nThen use this code:")
        print("""
from nba_api.stats.endpoints import leaguedashteamstats
team_stats_api = leaguedashteamstats.LeagueDashTeamStats(season='2025-26')
team_stats = team_stats_api.get_data_frames()[0]
team_stats.to_csv('nba_team_stats.csv', index=False)
        """)
