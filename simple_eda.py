"""
Simple EDA for NBA 2024-25 Season: Injury & Fatigue Impact
Minimal visualizations for academic report
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set clean style
sns.set_style('whitegrid')
plt.rcParams['font.size'] = 12

print("="*80)
print("NBA 2024-25: SIMPLE EDA - INJURY & FATIGUE IMPACT")
print("="*80)

# Load data
team_stats = pd.read_csv('nba_complete_stats_2024_25.csv')
team_stats = team_stats[team_stats['Games_Played'] >= 82].copy()
team_stats['Back_to_Back_Games'] = team_stats['Back_to_Back_Games'].fillna(0)

injury_raw = pd.read_csv('data-956Jc.csv')

# Process injuries
injury_raw['Severity'] = injury_raw['STATUS'].apply(
    lambda x: 'Out' if x == 'Out' else 'Questionable' if x == 'Questionable'
    else 'Probable' if x == 'Probable' else 'Other'
)

# Aggregate by team
team_injury_counts = injury_raw.groupby(['TEAM', 'Severity']).size().unstack(fill_value=0)
team_injury_counts['Total_Injuries'] = team_injury_counts.sum(axis=1)
team_injury_counts['Games_Lost_to_Injury'] = team_injury_counts.get('Out', 0)
team_injury_counts = team_injury_counts.reset_index()
team_injury_counts.rename(columns={'TEAM': 'Team'}, inplace=True)

# Merge
nba_data = pd.merge(team_stats, team_injury_counts[['Team', 'Games_Lost_to_Injury', 'Total_Injuries']],
                    on='Team', how='left')
nba_data['Games_Lost_to_Injury'] = nba_data['Games_Lost_to_Injury'].fillna(0)
nba_data['Total_Injuries'] = nba_data['Total_Injuries'].fillna(0)

print(f"\nAnalyzing {len(nba_data)} NBA teams from 2024-25 season")

# ============================================================================
# VISUALIZATION 1: Injury Impact on Win Percentage
# ============================================================================
print("\n[1/3] Creating Visualization 1: Injury Impact on Team Performance...")

plt.figure(figsize=(10, 6))

# Scatter plot
plt.scatter(nba_data['Games_Lost_to_Injury'],
            nba_data['Win_Pct'],
            s=150,
            alpha=0.6,
            c='steelblue',
            edgecolors='black',
            linewidth=1.5)

# Add trend line
z = np.polyfit(nba_data['Games_Lost_to_Injury'], nba_data['Win_Pct'], 1)
p = np.poly1d(z)
x_line = np.linspace(nba_data['Games_Lost_to_Injury'].min(),
                      nba_data['Games_Lost_to_Injury'].max(), 100)
plt.plot(x_line, p(x_line), "r--", linewidth=2, label='Trend Line', alpha=0.7)

# Calculate correlation
corr = nba_data['Games_Lost_to_Injury'].corr(nba_data['Win_Pct'])

# Labels and title
plt.xlabel('Games Lost to Injury', fontsize=14, fontweight='bold')
plt.ylabel('Win Percentage', fontsize=14, fontweight='bold')
plt.title('Impact of Injuries on Team Performance (2024-25 NBA Season)',
          fontsize=15, fontweight='bold', pad=20)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=11)

# Add correlation text
plt.text(0.05, 0.95, f'Correlation: {corr:.3f}',
         transform=plt.gca().transAxes,
         fontsize=12, fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.8),
         verticalalignment='top')

plt.tight_layout()
plt.savefig('visualization_1_injury_impact.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualization_1_injury_impact.png")
plt.close()

# ============================================================================
# VISUALIZATION 2: Back-to-Back Games and Combined Impact
# ============================================================================
print("\n[2/3] Creating Visualization 2: Fatigue and Combined Effects...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Plot A: B2B Games vs Win %
ax1.scatter(nba_data['Back_to_Back_Games'],
            nba_data['Win_Pct'],
            s=150,
            alpha=0.6,
            c='coral',
            edgecolors='black',
            linewidth=1.5)

# Trend line
z2 = np.polyfit(nba_data['Back_to_Back_Games'], nba_data['Win_Pct'], 1)
p2 = np.poly1d(z2)
x_line2 = np.linspace(nba_data['Back_to_Back_Games'].min(),
                       nba_data['Back_to_Back_Games'].max(), 100)
ax1.plot(x_line2, p2(x_line2), "b--", linewidth=2, label='Trend Line', alpha=0.7)

corr2 = nba_data['Back_to_Back_Games'].corr(nba_data['Win_Pct'])

ax1.set_xlabel('Back-to-Back Games Played', fontsize=13, fontweight='bold')
ax1.set_ylabel('Win Percentage', fontsize=13, fontweight='bold')
ax1.set_title('Schedule Fatigue Impact', fontsize=14, fontweight='bold', pad=15)
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=10)

ax1.text(0.05, 0.95, f'Correlation: {corr2:.3f}',
         transform=ax1.transAxes,
         fontsize=11, fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8),
         verticalalignment='top')

# Plot B: Performance by Tier
nba_data['Performance_Tier'] = pd.cut(nba_data['Win_Pct'],
                                       bins=[0, 0.40, 0.60, 1.0],
                                       labels=['Low (<40%)', 'Middle (40-60%)', 'High (>60%)'])

tier_stats = nba_data.groupby('Performance_Tier').agg({
    'Games_Lost_to_Injury': 'mean',
    'Back_to_Back_Games': 'mean'
}).reset_index()

x_pos = np.arange(len(tier_stats))
width = 0.35

bars1 = ax2.bar(x_pos - width/2, tier_stats['Games_Lost_to_Injury'],
                width, label='Avg Games Lost (Injury)',
                color='#e74c3c', alpha=0.7, edgecolor='black')
bars2 = ax2.bar(x_pos + width/2, tier_stats['Back_to_Back_Games']*20,  # Scale for visibility
                width, label='Avg B2B Games (×20)',
                color='#3498db', alpha=0.7, edgecolor='black')

ax2.set_xlabel('Team Performance Tier', fontsize=13, fontweight='bold')
ax2.set_ylabel('Average Count', fontsize=13, fontweight='bold')
ax2.set_title('Injury & Fatigue by Performance Level', fontsize=14, fontweight='bold', pad=15)
ax2.set_xticks(x_pos)
ax2.set_xticklabels(tier_stats['Performance_Tier'], fontsize=11)
ax2.legend(fontsize=10)
ax2.grid(True, alpha=0.3, axis='y')

# Add value labels
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.suptitle('Figure 2: Schedule Fatigue and Performance Tiers (2024-25 NBA Season)',
             fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('visualization_2_fatigue_combined.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: visualization_2_fatigue_combined.png")
plt.close()

# ============================================================================
# SUMMARY STATISTICS TABLE
# ============================================================================
print("\n[3/3] Creating Summary Statistics Table...")

# Select key metrics
summary_data = nba_data[[
    'Win_Pct', 'Points_Per_Game', 'Point_Differential',
    'Games_Lost_to_Injury', 'Back_to_Back_Games'
]].describe().round(2)

# Add median
summary_data.loc['median'] = nba_data[[
    'Win_Pct', 'Points_Per_Game', 'Point_Differential',
    'Games_Lost_to_Injury', 'Back_to_Back_Games'
]].median().round(2)

# Rename columns
summary_data.columns = [
    'Win %', 'PPG', 'Point Diff', 'Games Lost (Injury)', 'B2B Games'
]

# Save
summary_data.to_csv('summary_statistics_table.csv')

print("\n" + "="*80)
print("TABLE 1: Summary Statistics - NBA 2024-25 Season")
print("="*80)
print(summary_data.to_string())
print("="*80)

# Save complete dataset
nba_data.to_csv('final_analysis_data.csv', index=False)

# Print key findings
print("\n" + "="*80)
print("KEY FINDINGS")
print("="*80)
print(f"\n1. INJURY IMPACT:")
print(f"   • Correlation between injuries and win%: {corr:.3f}")
print(f"   • Average games lost to injury: {nba_data['Games_Lost_to_Injury'].mean():.1f}")
print(f"   • Range: {nba_data['Games_Lost_to_Injury'].min():.0f} to {nba_data['Games_Lost_to_Injury'].max():.0f} games")

print(f"\n2. FATIGUE IMPACT:")
print(f"   • Correlation between B2B games and win%: {corr2:.3f}")
print(f"   • Average B2B games per team: {nba_data['Back_to_Back_Games'].mean():.1f}")
print(f"   • Range: {nba_data['Back_to_Back_Games'].min():.0f} to {nba_data['Back_to_Back_Games'].max():.0f} B2B games")

print(f"\n3. PERFORMANCE TIERS:")
for _, row in tier_stats.iterrows():
    print(f"   • {row['Performance_Tier']}: {row['Games_Lost_to_Injury']:.1f} avg games lost, "
          f"{row['Back_to_Back_Games']:.1f} avg B2B games")

# Top and Bottom teams
top_5 = nba_data.nlargest(5, 'Win_Pct')[['Team', 'Win_Pct', 'Games_Lost_to_Injury']]
bottom_5 = nba_data.nsmallest(5, 'Win_Pct')[['Team', 'Win_Pct', 'Games_Lost_to_Injury']]

print(f"\n4. TOP 5 TEAMS (avg injuries: {top_5['Games_Lost_to_Injury'].mean():.1f})")
for _, team in top_5.iterrows():
    print(f"   • {team['Team']}: {team['Win_Pct']:.3f} win%, {team['Games_Lost_to_Injury']:.0f} games lost")

print(f"\n5. BOTTOM 5 TEAMS (avg injuries: {bottom_5['Games_Lost_to_Injury'].mean():.1f})")
for _, team in bottom_5.iterrows():
    print(f"   • {team['Team']}: {team['Win_Pct']:.3f} win%, {team['Games_Lost_to_Injury']:.0f} games lost")

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nFiles created:")
print("  • visualization_1_injury_impact.png")
print("  • visualization_2_fatigue_combined.png")
print("  • summary_statistics_table.csv")
print("  • final_analysis_data.csv")
print("\n✓ All deliverables ready for your EDA report!")
print("="*80)
