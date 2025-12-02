# NBA 2024-25 Season: Injury & Fatigue Impact Analysis
## Exploratory Data Analysis

**Research Question**: How do player injuries and fatigue (measured through minutes played and back-to-back games) affect team performance outcomes in the NBA?

---

## Summary Statistics

### Table 1: Team Performance, Injury, and Fatigue Metrics (2024-25 NBA Season)

| Statistic | Win % | PPG | Point Diff | Games Lost (Injury) | B2B Games |
|-----------|-------|-----|------------|---------------------|-----------|
| **Count** | 30 | 30 | 30 | 30 | 30 |
| **Mean** | 0.50 | 112.21 | 0.01 | 322.53 | 14.43 |
| **Std Dev** | 0.15 | 4.28 | 5.60 | 86.26 | 2.96 |
| **Min** | 0.24 | 103.70 | -11.70 | 110.00 | 0.00 |
| **25%** | 0.43 | 109.43 | -2.90 | 268.50 | 14.00 |
| **Median** | 0.49 | 112.50 | 0.55 | 310.50 | 15.00 |
| **75%** | 0.61 | 114.92 | 4.10 | 392.00 | 16.00 |
| **Max** | 0.79 | 120.30 | 11.30 | 482.00 | 17.00 |

**Data Source**: NBA.com official statistics and injury reports for complete 2024-25 regular season (82 games per team)

---

## Visualizations

### Figure 1: Impact of Injuries on Team Performance

![Injury Impact](visualization_1_injury_impact.png)

**Key Observations**:
- Strong negative correlation (r = -0.450) between games lost to injury and win percentage
- Teams range from 110 to 482 games lost to injury across the season
- Clear downward trend shows teams with more injuries tend to have lower win percentages
- Scatter shows some variance - indicating injuries aren't the only factor in team success

---

### Figure 2: Schedule Fatigue and Performance Tiers

![Fatigue Impact](visualization_2_fatigue_combined.png)

**Key Observations**:
- **Left panel**: Weaker negative correlation (r = -0.132) between back-to-back games and win percentage
- Back-to-back games range from 0 to 17 per team (relatively balanced scheduling)
- **Right panel**: Performance tiers show clear injury burden differences:
  - Low performing teams (<40% win rate): Average 419 games lost to injury
  - Middle tier (40-60%): Average 300 games lost
  - High performing teams (>60%): Average 281 games lost

---

## Key Findings

### 1. Injury Burden Significantly Impacts Team Success

The analysis reveals a moderate negative correlation (r = -0.450) between games lost to injury and team win percentage. This suggests that **injuries do negatively affect team performance**, though they are not the sole determinant of success.

**Supporting Evidence**:
- Average team loses 322.5 games to injury over the season
- Range: 110-482 games lost per team (massive variation)
- Bottom 5 teams averaged 409 games lost vs. top 5 teams at 325 games lost

**Notable Exception**: Oklahoma City Thunder had the most wins (71) despite 464 games lost to injury, suggesting roster depth and management can mitigate injury impact.

### 2. Schedule Fatigue Shows Weaker but Present Effects

Back-to-back games show a weak negative correlation (r = -0.132) with win percentage. While the effect is smaller than injuries, it's still present.

**Observations**:
- NBA scheduling is relatively balanced: teams play 0-17 back-to-back games (average 14.4)
- The weak correlation suggests most NBA teams manage B2B situations reasonably well
- Top tier teams average fewer B2B games (13.1) vs. bottom tier (15.0), though the difference is small

### 3. Performance Tiers Show Clear Health Patterns

When dividing teams into performance tiers, a clear pattern emerges:

| Performance Tier | Avg Win % | Avg Games Lost | Avg B2B Games |
|-----------------|-----------|----------------|---------------|
| **Low (<40%)** | 0.29 | 419.1 | 15.0 |
| **Middle (40-60%)** | 0.49 | 299.5 | 14.9 |
| **High (>60%)** | 0.70 | 281.2 | 13.1 |

**Interpretation**: Higher performing teams consistently have:
- Fewer games lost to injury (138 game difference between low and high tiers)
- Slightly fewer back-to-back games
- Better injury management and/or deeper rosters

### 4. Top vs. Bottom Team Comparison

**Top 5 Teams (by Win %)**:
- Oklahoma City Thunder: 0.789 win%, 464 games lost
- Cleveland Cavaliers: 0.759 win%, 304 games lost
- Boston Celtics: 0.724 win%, 260 games lost
- Houston Rockets: 0.621 win%, 284 games lost
- LA Clippers: 0.621 win%, 313 games lost

**Bottom 5 Teams**:
- New Orleans Pelicans: 0.241 win%, 428 games lost
- Washington Wizards: 0.241 win%, 364 games lost
- Utah Jazz: 0.244 win%, 401 games lost
- Charlotte Hornets: 0.289 win%, 432 games lost
- Philadelphia 76ers: 0.322 win%, 421 games lost

**Key Insight**: While bottom teams average more injuries (409 vs. 325), the relationship isn't absolute. OKC had high injuries but excellent performance, suggesting **roster depth and team quality matter significantly**.

---

## Reflection on Findings

### Strengths of This Analysis

1. **Complete season data**: Used full 82-game regular season for all 30 NBA teams
2. **Real injury tracking**: 13,463 official injury reports from game-by-game data
3. **Actual schedule data**: Back-to-back games calculated from real NBA schedules
4. **Clear correlations**: Quantified relationships with correlation coefficients

### Limitations

1. **Correlation ≠ Causation**: While we observe relationships, we cannot definitively say injuries *cause* poor performance
   - Confounding factors: Team talent, coaching quality, opponent strength
   - Reverse causality possible: Poor teams might push players harder, leading to more injuries

2. **Missing Player Context**:
   - All injuries treated equally (losing a star player vs. bench player has vastly different impacts)
   - No account for player importance, All-Star status, or minutes played

3. **Incomplete Fatigue Metrics**:
   - Only measured back-to-back games, not individual player minutes or cumulative fatigue
   - No data on travel distance, time zones, or rest days beyond B2B situations
   - Home vs. away B2B games not differentiated

4. **Timing Not Considered**:
   - Early season injury vs. playoff-race injury may have different impacts
   - Doesn't account for when injuries occurred or cumulative effects

### Implications

This exploratory analysis provides **evidence that both injuries and schedule fatigue negatively correlate with team success**, though the injury effect is more pronounced.

**For NBA Teams**:
- Injury prevention and management appear critical to success
- Roster depth may help mitigate injury impact (e.g., Oklahoma City Thunder)
- While B2B games have some effect, most teams handle them reasonably well

**For Future Research**:
- Analyze player-level data to weight injuries by player importance
- Examine temporal patterns (when during season injuries occur)
- Include additional fatigue metrics (total travel, rest days, minutes played)
- Use regression analysis to control for team talent and other confounding variables

### Conclusion

Based on this exploratory data analysis of the 2024-25 NBA season:

✓ **Injuries negatively correlate with team performance** (r = -0.450)
✓ **Teams in the bottom tier have 49% more games lost to injury** than top tier
✓ **Back-to-back games show weaker negative correlation** (r = -0.132)
✓ **NBA scheduling is relatively balanced** for fatigue (13-17 B2B games per team)
✓ **Roster depth and management can mitigate injury effects** (as shown by successful teams with high injuries)

While this analysis demonstrates clear patterns, **causation cannot be established** without more sophisticated statistical modeling. The findings suggest that staying healthy is associated with better performance, but team quality, coaching, and roster depth all play important roles.

---

## Data Summary

- **Teams Analyzed**: 30 NBA teams
- **Season**: 2024-25 Regular Season (82 games per team)
- **Total Injury Reports**: 13,463 instances
- **Average Games Lost per Team**: 322.5
- **Back-to-Back Games Range**: 0-17 per team
- **Data Sources**: NBA.com official statistics, official injury reports

---

**Analysis Date**: October 31, 2025
**Analyst**: [Your Name]
