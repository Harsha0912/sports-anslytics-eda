"""
NBA 2024-25 Season: Injury & Fatigue Impact Analysis
Standalone script to generate all visualizations and analysis
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set visualization style
sns.set_style('whitegrid')
sns.set_palette('husl')
plt.rcParams['figure.figsize'] = (16, 8)
plt.rcParams['font.size'] = 11

print("="*100)
print("NBA 2024-25 SEASON: INJURY & FATIGUE IMPACT ANALYSIS")
print("="*100)

# ============================================================================
# 1. LOAD DATA
# ============================================================================
print("\n[1/6] Loading data...")

# Load team stats
team_stats = pd.read_csv('nba_complete_stats_2024_25.csv')
team_stats = team_stats[team_stats['Games_Played'] >= 82].copy()
team_stats['Back_to_Back_Games'] = team_stats['Back_to_Back_Games'].fillna(0)

print(f"  ✓ Loaded {len(team_stats)} NBA teams")

# Load injury data
injury_raw = pd.read_csv('data-956Jc.csv')
print(f"  ✓ Loaded {len(injury_raw):,} injury reports")

# ============================================================================
# 2. PROCESS INJURY DATA
# ============================================================================
print("\n[2/6] Processing injury data...")

def categorize_severity(status):
    if status == 'Out':
        return 'Out'
    elif status == 'Questionable':
        return 'Questionable'
    elif status == 'Probable':
        return 'Probable'
    elif status == 'Available':
        return 'Available'
    else:
        return 'Other'

injury_raw['Severity'] = injury_raw['STATUS'].apply(categorize_severity)

# Aggregate by team
team_injury_counts = injury_raw.groupby(['TEAM', 'Severity']).size().unstack(fill_value=0)
team_injury_counts['Total_Injury_Instances'] = team_injury_counts.sum(axis=1)

# Count unique players
unique_players_injured = injury_raw[injury_raw['STATUS'] == 'Out'].groupby('TEAM')['PLAYER'].nunique()
unique_players_injured.name = 'Unique_Players_Injured'

# Weighted injury score
severity_weights = {'Out': 3, 'Questionable': 1, 'Probable': 0.5, 'Available': 0, 'Other': 1}
team_injury_counts['Injury_Impact_Score'] = 0
for severity, weight in severity_weights.items():
    if severity in team_injury_counts.columns:
        team_injury_counts['Injury_Impact_Score'] += team_injury_counts[severity] * weight

team_injury_counts = team_injury_counts.reset_index()
team_injury_counts = team_injury_counts.merge(unique_players_injured, left_on='TEAM', right_index=True, how='left')
team_injury_counts.rename(columns={'TEAM': 'Team'}, inplace=True)

print(f"  ✓ Processed injury data for {len(team_injury_counts)} teams")

# ============================================================================
# 3. MERGE DATASETS
# ============================================================================
print("\n[3/6] Merging datasets...")

nba_complete = pd.merge(team_stats, team_injury_counts, on='Team', how='left')

injury_cols = ['Out', 'Questionable', 'Probable', 'Available', 'Total_Injury_Instances',
               'Injury_Impact_Score', 'Unique_Players_Injured']
for col in injury_cols:
    if col in nba_complete.columns:
        nba_complete[col] = nba_complete[col].fillna(0)

nba_complete['Games_Lost_to_Injury'] = nba_complete['Out']

print(f"  ✓ Complete dataset: {nba_complete.shape[0]} teams, {nba_complete.shape[1]} variables")

# Save merged data
nba_complete.to_csv('nba_2024_25_complete_analysis.csv', index=False)
print(f"  ✓ Saved: nba_2024_25_complete_analysis.csv")

# ============================================================================
# 4. SUMMARY STATISTICS
# ============================================================================
print("\n[4/6] Calculating summary statistics...")

summary_cols = [
    'Win_Pct', 'Point_Differential', 'Points_Per_Game',
    'Games_Lost_to_Injury', 'Injury_Impact_Score', 'Unique_Players_Injured',
    'Back_to_Back_Games', 'Assists_Per_Game', 'Turnovers_Per_Game'
]

summary_stats = nba_complete[summary_cols].describe().round(2)
summary_stats.loc['median'] = nba_complete[summary_cols].median().round(2)

summary_stats.columns = [
    'Win %', 'Pt Diff', 'PPG', 'Games Lost\n(Injury)',
    'Injury Score', 'Players\nInjured', 'B2B Games', 'APG', 'TOV/G'
]

print("\n" + "="*100)
print("TABLE 1: Summary Statistics - 2024-25 NBA Season")
print("="*100)
print(summary_stats.to_string())
print("="*100)

summary_stats.to_csv('summary_stats_2024_25.csv')
print("\n  ✓ Saved: summary_stats_2024_25.csv")

# ============================================================================
# 5. VISUALIZATION 1: INJURY IMPACT
# ============================================================================
print("\n[5/6] Generating Visualization 1: Injury Impact Analysis...")

fig = plt.figure(figsize=(20, 12))
gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
ax3 = fig.add_subplot(gs[1, 0])
ax4 = fig.add_subplot(gs[1, 1])

# Plot 1: Games Lost vs Win %
scatter1 = ax1.scatter(nba_complete['Games_Lost_to_Injury'],
                       nba_complete['Win_Pct'],
                       s=nba_complete['Unique_Players_Injured']*50,
                       c=nba_complete['Point_Differential'],
                       cmap='RdYlGn',
                       alpha=0.7,
                       edgecolors='black',
                       linewidth=2)

if nba_complete['Games_Lost_to_Injury'].std() > 0:
    z = np.polyfit(nba_complete['Games_Lost_to_Injury'], nba_complete['Win_Pct'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(nba_complete['Games_Lost_to_Injury'].min(),
                          nba_complete['Games_Lost_to_Injury'].max(), 100)
    ax1.plot(x_line, p(x_line), "r--", alpha=0.8, linewidth=3, label='Trend Line')

    corr = nba_complete['Games_Lost_to_Injury'].corr(nba_complete['Win_Pct'])
    ax1.text(0.05, 0.95, f'Correlation: {corr:.3f}',
             transform=ax1.transAxes,
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.9),
             fontsize=12, verticalalignment='top', fontweight='bold')

ax1.set_xlabel('Games Lost to Injury', fontsize=14, fontweight='bold')
ax1.set_ylabel('Win Percentage', fontsize=14, fontweight='bold')
ax1.set_title('Impact of Injury Burden on Team Win Rate\n(Size = Players Injured)',
              fontsize=16, fontweight='bold', pad=15)
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=11)
cbar1 = plt.colorbar(scatter1, ax=ax1)
cbar1.set_label('Point Differential', fontsize=12, fontweight='bold')

# Plot 2: Injury Score vs Point Diff
scatter2 = ax2.scatter(nba_complete['Injury_Impact_Score'],
                       nba_complete['Point_Differential'],
                       s=nba_complete['Wins']*5,
                       c=nba_complete['Win_Pct'],
                       cmap='viridis',
                       alpha=0.7,
                       edgecolors='black',
                       linewidth=2)

if nba_complete['Injury_Impact_Score'].std() > 0:
    z2 = np.polyfit(nba_complete['Injury_Impact_Score'], nba_complete['Point_Differential'], 1)
    p2 = np.poly1d(z2)
    x_line2 = np.linspace(nba_complete['Injury_Impact_Score'].min(),
                           nba_complete['Injury_Impact_Score'].max(), 100)
    ax2.plot(x_line2, p2(x_line2), "b--", alpha=0.8, linewidth=3, label='Trend Line')

    corr2 = nba_complete['Injury_Impact_Score'].corr(nba_complete['Point_Differential'])
    ax2.text(0.05, 0.95, f'Correlation: {corr2:.3f}',
             transform=ax2.transAxes,
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.9),
             fontsize=12, verticalalignment='top', fontweight='bold')

ax2.set_xlabel('Injury Impact Score (Weighted)', fontsize=14, fontweight='bold')
ax2.set_ylabel('Point Differential (PPG)', fontsize=14, fontweight='bold')
ax2.set_title('Injury Severity vs Scoring Margin\n(Size = Wins)',
              fontsize=16, fontweight='bold', pad=15)
ax2.axhline(y=0, color='black', linestyle='-', linewidth=1.5, alpha=0.5)
ax2.grid(True, alpha=0.3)
ax2.legend(fontsize=11)
cbar2 = plt.colorbar(scatter2, ax=ax2)
cbar2.set_label('Win %', fontsize=12, fontweight='bold')

# Plot 3: Top 10 Most Injured
top_injured = nba_complete.nlargest(10, 'Games_Lost_to_Injury')[['Team', 'Games_Lost_to_Injury', 'Win_Pct']].copy()
top_injured = top_injured.sort_values('Games_Lost_to_Injury')

bars3 = ax3.barh(range(len(top_injured)),
                  top_injured['Games_Lost_to_Injury'],
                  color=plt.cm.RdYlGn(top_injured['Win_Pct']),
                  edgecolor='black',
                  linewidth=1.5)

ax3.set_yticks(range(len(top_injured)))
ax3.set_yticklabels(top_injured['Team'], fontsize=11)
ax3.set_xlabel('Games Lost to Injury', fontsize=14, fontweight='bold')
ax3.set_title('Top 10 Most Injured Teams (2024-25)\n(Color = Win%: Red=Low, Green=High)',
              fontsize=16, fontweight='bold', pad=15)
ax3.grid(True, alpha=0.3, axis='x')

for i, (idx, row) in enumerate(top_injured.iterrows()):
    ax3.text(row['Games_Lost_to_Injury'] + 5, i,
             f"{row['Games_Lost_to_Injury']:.0f} ({row['Win_Pct']:.3f})",
             va='center', fontsize=10, fontweight='bold')

# Plot 4: Status Distribution
status_counts = nba_complete[['Out', 'Questionable', 'Probable']].sum()
colors_status = ['#e74c3c', '#f39c12', '#3498db']

wedges, texts, autotexts = ax4.pie(status_counts.values,
                                     labels=['Out', 'Questionable', 'Probable'],
                                     autopct='%1.1f%%',
                                     colors=colors_status,
                                     startangle=90,
                                     explode=(0.05, 0, 0),
                                     textprops={'fontsize': 13, 'fontweight': 'bold'})

for autotext in autotexts:
    autotext.set_color('white')
    autotext.set_fontweight('bold')
    autotext.set_fontsize(14)

ax4.set_title('Distribution of Injury Reports by Status\n(League-Wide, 2024-25 Season)',
              fontsize=16, fontweight='bold', pad=15)

plt.suptitle('Figure 1: Impact of Injuries on NBA Team Performance (2024-25 Season)',
             fontsize=18, fontweight='bold', y=0.995)

plt.savefig('viz1_injury_impact_2024_25.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: viz1_injury_impact_2024_25.png")
plt.close()

# ============================================================================
# 6. VISUALIZATION 2: FATIGUE & COMBINED EFFECTS
# ============================================================================
print("\n[6/6] Generating Visualization 2: Fatigue & Combined Effects...")

fig = plt.figure(figsize=(20, 12))
gs = fig.add_gridspec(2, 2, hspace=0.3, wspace=0.3)

ax1 = fig.add_subplot(gs[0, 0])
ax2 = fig.add_subplot(gs[0, 1])
ax3 = fig.add_subplot(gs[1, :])

# Plot 1: B2B vs Win %
scatter3 = ax1.scatter(nba_complete['Back_to_Back_Games'],
                       nba_complete['Win_Pct'],
                       s=nba_complete['Games_Lost_to_Injury']*2,
                       c=nba_complete['Point_Differential'],
                       cmap='coolwarm',
                       alpha=0.7,
                       edgecolors='black',
                       linewidth=2)

if nba_complete['Back_to_Back_Games'].std() > 0:
    z3 = np.polyfit(nba_complete['Back_to_Back_Games'], nba_complete['Win_Pct'], 1)
    p3 = np.poly1d(z3)
    x_line3 = np.linspace(nba_complete['Back_to_Back_Games'].min(),
                           nba_complete['Back_to_Back_Games'].max(), 100)
    ax1.plot(x_line3, p3(x_line3), "g--", alpha=0.8, linewidth=3, label='Trend Line')

    corr3 = nba_complete['Back_to_Back_Games'].corr(nba_complete['Win_Pct'])
    ax1.text(0.05, 0.95, f'Correlation: {corr3:.3f}',
             transform=ax1.transAxes,
             bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.9),
             fontsize=12, verticalalignment='top', fontweight='bold')

ax1.set_xlabel('Back-to-Back Games Played', fontsize=14, fontweight='bold')
ax1.set_ylabel('Win Percentage', fontsize=14, fontweight='bold')
ax1.set_title('Schedule Fatigue Impact on Performance\n(Size = Games Lost to Injury)',
              fontsize=16, fontweight='bold', pad=15)
ax1.grid(True, alpha=0.3)
ax1.legend(fontsize=11)
cbar3 = plt.colorbar(scatter3, ax=ax1)
cbar3.set_label('Point Differential', fontsize=12, fontweight='bold')

# Plot 2: Combined Stress
nba_complete['Combined_Stress'] = (
    (nba_complete['Injury_Impact_Score'] / nba_complete['Injury_Impact_Score'].max()) * 50 +
    (nba_complete['Back_to_Back_Games'] / nba_complete['Back_to_Back_Games'].max()) * 50
)

scatter4 = ax2.scatter(nba_complete['Combined_Stress'],
                       nba_complete['Win_Pct'],
                       s=nba_complete['Points_Per_Game']*3,
                       c=nba_complete['Wins'],
                       cmap='plasma',
                       alpha=0.7,
                       edgecolors='black',
                       linewidth=2)

if nba_complete['Combined_Stress'].std() > 0:
    z4 = np.polyfit(nba_complete['Combined_Stress'], nba_complete['Win_Pct'], 1)
    p4 = np.poly1d(z4)
    x_line4 = np.linspace(nba_complete['Combined_Stress'].min(),
                           nba_complete['Combined_Stress'].max(), 100)
    ax2.plot(x_line4, p4(x_line4), "r--", alpha=0.8, linewidth=3, label='Trend Line')

    corr4 = nba_complete['Combined_Stress'].corr(nba_complete['Win_Pct'])
    ax2.text(0.05, 0.95, f'Correlation: {corr4:.3f}',
             transform=ax2.transAxes,
             bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.9),
             fontsize=12, verticalalignment='top', fontweight='bold')

ax2.set_xlabel('Combined Stress Score (Injuries + Fatigue)', fontsize=14, fontweight='bold')
ax2.set_ylabel('Win Percentage', fontsize=14, fontweight='bold')
ax2.set_title('Combined Impact of Injuries and Schedule Fatigue\n(Size = PPG)',
              fontsize=16, fontweight='bold', pad=15)
ax2.grid(True, alpha=0.3)
ax2.legend(fontsize=11)
cbar4 = plt.colorbar(scatter4, ax=ax2)
cbar4.set_label('Total Wins', fontsize=12, fontweight='bold')

# Plot 3: Performance Tiers
nba_complete['Performance_Tier'] = pd.cut(nba_complete['Win_Pct'],
                                           bins=[0, 0.40, 0.60, 1.0],
                                           labels=['Bottom Tier (<40%)',
                                                   'Middle Tier (40-60%)',
                                                   'Top Tier (>60%)'])

tier_analysis = nba_complete.groupby('Performance_Tier').agg({
    'Games_Lost_to_Injury': 'mean',
    'Injury_Impact_Score': 'mean',
    'Back_to_Back_Games': 'mean',
    'Win_Pct': 'mean'
}).reset_index()

x_pos = np.arange(len(tier_analysis))
width = 0.25

bars1 = ax3.bar(x_pos - width, tier_analysis['Games_Lost_to_Injury'],
                width, label='Avg Games Lost (Injury)',
                color='#e74c3c', alpha=0.85, edgecolor='black', linewidth=2)
bars2 = ax3.bar(x_pos, tier_analysis['Injury_Impact_Score']/10,
                width, label='Avg Injury Score (÷10)',
                color='#f39c12', alpha=0.85, edgecolor='black', linewidth=2)
bars3 = ax3.bar(x_pos + width, tier_analysis['Back_to_Back_Games'],
                width, label='Avg B2B Games',
                color='#3498db', alpha=0.85, edgecolor='black', linewidth=2)

ax3.set_xlabel('Team Performance Tier', fontsize=14, fontweight='bold')
ax3.set_ylabel('Average Count', fontsize=14, fontweight='bold')
ax3.set_title('Injury & Fatigue Burden by Team Performance Level (2024-25)',
              fontsize=16, fontweight='bold', pad=15)
ax3.set_xticks(x_pos)
ax3.set_xticklabels(tier_analysis['Performance_Tier'], fontsize=12)
ax3.legend(fontsize=13, loc='upper left')
ax3.grid(True, alpha=0.3, axis='y')

for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.suptitle('Figure 2: Schedule Fatigue and Combined Effects on Team Success (2024-25)',
             fontsize=18, fontweight='bold', y=0.995)

plt.savefig('viz2_fatigue_combined_2024_25.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: viz2_fatigue_combined_2024_25.png")
plt.close()

# ============================================================================
# CORRELATION MATRIX
# ============================================================================
print("\nGenerating Correlation Matrix...")

corr_cols = ['Win_Pct', 'Point_Differential', 'Points_Per_Game',
             'Games_Lost_to_Injury', 'Injury_Impact_Score',
             'Back_to_Back_Games', 'Assists_Per_Game', 'Turnovers_Per_Game']

correlation_matrix = nba_complete[corr_cols].corr()

plt.figure(figsize=(12, 10))
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
sns.heatmap(correlation_matrix,
            mask=mask,
            annot=True,
            fmt='.3f',
            cmap='coolwarm',
            center=0,
            square=True,
            linewidths=2,
            cbar_kws={"shrink": 0.85},
            vmin=-1, vmax=1,
            annot_kws={'fontsize': 11, 'fontweight': 'bold'})

plt.title('Correlation Matrix: Performance, Injuries, and Fatigue\n(2024-25 NBA Season)',
          fontsize=16, fontweight='bold', pad=20)
plt.xticks(rotation=45, ha='right', fontsize=11, fontweight='bold')
plt.yticks(rotation=0, fontsize=11, fontweight='bold')
plt.tight_layout()
plt.savefig('correlation_matrix_2024_25.png', dpi=300, bbox_inches='tight')
print("  ✓ Saved: correlation_matrix_2024_25.png")
plt.close()

correlation_matrix.to_csv('correlations_2024_25.csv')

# ============================================================================
# TOP/BOTTOM TEAMS
# ============================================================================
print("\nAnalyzing top and bottom performers...")

top_5 = nba_complete.nlargest(5, 'Win_Pct')
bottom_5 = nba_complete.nsmallest(5, 'Win_Pct')

pd.concat([top_5, bottom_5]).to_csv('top_bottom_teams_2024_25.csv', index=False)

print("\n" + "="*100)
print("TOP 5 PERFORMING TEAMS (2024-25 Season)")
print("="*100)
print(top_5[['Team', 'Wins', 'Losses', 'Win_Pct', 'Point_Differential',
             'Games_Lost_to_Injury', 'Back_to_Back_Games']].to_string(index=False))

print("\n" + "="*100)
print("BOTTOM 5 PERFORMING TEAMS (2024-25 Season)")
print("="*100)
print(bottom_5[['Team', 'Wins', 'Losses', 'Win_Pct', 'Point_Differential',
                'Games_Lost_to_Injury', 'Back_to_Back_Games']].to_string(index=False))
print("="*100)

# ============================================================================
# FINAL SUMMARY
# ============================================================================
print("\n" + "="*100)
print("ANALYSIS COMPLETE!")
print("="*100)
print("\n📁 Files Generated:")
print("  DATA:")
print("    • nba_2024_25_complete_analysis.csv")
print("    • summary_stats_2024_25.csv")
print("    • correlations_2024_25.csv")
print("    • top_bottom_teams_2024_25.csv")
print("\n  VISUALIZATIONS:")
print("    • viz1_injury_impact_2024_25.png")
print("    • viz2_fatigue_combined_2024_25.png")
print("    • correlation_matrix_2024_25.png")
print("\n📊 Key Statistics:")
print(f"    • Teams analyzed: {len(nba_complete)}")
print(f"    • Total injury instances: {nba_complete['Total_Injury_Instances'].sum():.0f}")
print(f"    • Average games lost per team: {nba_complete['Games_Lost_to_Injury'].mean():.1f}")
print(f"    • B2B games range: {nba_complete['Back_to_Back_Games'].min():.0f}-{nba_complete['Back_to_Back_Games'].max():.0f}")
print("\n✅ All visualizations ready for review!")
print("="*100)
