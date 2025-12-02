# NBA 2024-25 Season: Injury and Fatigue Impact Analysis
## Exploratory Data Analysis

**Research Question**: How do player injuries and fatigue (measured through minutes played and back-to-back games) affect team performance outcomes in the NBA?

**Data Source**: Complete 2024-25 NBA regular season (30 teams, 82 games each)

---

## Summary Statistics

![Summary Statistics Table](summary_statistics_table.png)

**Table 1** presents descriptive statistics for 30 NBA teams across the 2024-25 season. The data shows substantial variation in injury burden, with teams losing between 110 and 482 games to injury (mean = 322.5 games). Win percentages range from 0.24 to 0.79, indicating clear performance differences across the league. Back-to-back (B2B) games are relatively balanced across teams (range: 0-17, mean = 14.4), reflecting NBA's effort to maintain fair scheduling. The median team has a win percentage of 0.49, loses approximately 310 games to injury, and plays 15 back-to-back games.

**Relevance to Research Question**: These statistics establish that both injury burden and fatigue (B2B games) vary across teams, setting the foundation for examining their relationship with team performance. The wide range in games lost to injury (372-game spread) suggests this could be a meaningful factor in explaining performance differences.

---

## Visualization 1: Injury Impact on Team Performance

![Injury Impact on Win Percentage](visualization_1_injury_impact.png)

**Figure 1** reveals a moderate negative correlation (r = -0.450) between games lost to injury and win percentage. The downward-sloping trend line demonstrates that teams experiencing more injuries tend to win fewer games. This directly addresses our research question by showing **injuries do negatively impact team performance**.

However, the scatter around the trend line indicates injuries are not the sole determinant of success. Notably, some teams with high injury counts (e.g., around 460 games lost) still achieve win percentages near 0.80, while others with fewer injuries (around 250 games lost) perform poorly. This variance suggests that **roster depth, team quality, and management strategies** can mitigate injury effects.

**Key Interpretation**: The correlation of -0.450 indicates a moderate relationship—for roughly every 100 additional games lost to injury, teams lose approximately 4-5 percentage points in win rate. While statistically significant, this leaves room for other factors (talent, coaching, chemistry) to influence outcomes.

---

## Visualization 2: Fatigue and Performance Tier Analysis

![Fatigue Impact and Performance Tiers](visualization_2_fatigue_combined.png)

**Figure 2** (left panel) shows a weak negative correlation (r = -0.132) between back-to-back games and win percentage. Unlike injuries, the fatigue effect from B2B games appears minimal, with the trend line showing only a slight downward slope. This suggests that while **schedule fatigue exists, its impact is much smaller than injuries**.

The weak correlation may reflect that: (1) NBA teams have adapted to manage B2B situations effectively, (2) the relatively balanced scheduling (most teams play 13-17 B2B games) limits competitive advantage/disadvantage, and (3) modern sports science and load management help mitigate fatigue effects.

The right panel reveals a striking pattern across performance tiers. **Low-performing teams (<40% win rate) average 419 games lost to injury**—49% more than high-performing teams (>60% win rate) who average 281 games lost. This tier analysis strengthens our findings by showing that successful teams consistently maintain better health, whether through superior injury prevention programs, roster construction, or both.

**Relevance to Research Question**: These results indicate that **injuries have a stronger impact on performance than schedule fatigue**. The fatigue metric (B2B games) shows only a weak relationship with wins, suggesting teams have largely adapted to this challenge. In contrast, injury burden clearly differentiates performance tiers.

---

## Conclusions

This exploratory analysis provides evidence that **player injuries significantly impact team performance** in the NBA, while **schedule fatigue from back-to-back games shows a weaker effect**.

**Key Findings**:
1. **Injury burden negatively correlates with win percentage (r = -0.450)**, with teams losing 110-482 games to injury over the season
2. **Performance tiers differ substantially in health**: bottom-tier teams average 138 more games lost to injury than top-tier teams
3. **Back-to-back games show minimal impact (r = -0.132)**, likely due to balanced scheduling and effective fatigue management
4. **Exceptions exist**: Some teams (e.g., Oklahoma City Thunder) succeed despite high injuries, highlighting the importance of roster depth

**Limitations**: This analysis identifies correlations but cannot prove causation. Confounding factors like team talent, coaching quality, and opponent strength are not controlled for. Additionally, all injuries are treated equally—losing a star player likely has greater impact than losing a bench player, which this analysis does not capture.

**Implications**: NBA teams seeking to improve performance should prioritize injury prevention and roster depth. While back-to-back games present scheduling challenges, their effect on season-long performance appears manageable with modern sports science and load management strategies. Future research should examine player-level data to weight injuries by player importance and investigate whether specific injury types (e.g., lower body vs. upper body) have differential impacts on team success.

---

**Data Summary**: 30 NBA teams • 82 games per team • 13,463 total injury reports • 2024-25 regular season
