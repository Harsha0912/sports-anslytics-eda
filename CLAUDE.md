# NBA Injury & Fatigue Impact Analysis

## 🎯 Research Question
How do player injuries and fatigue (measured through minutes played and back-to-back games) affect team performance outcomes in the NBA?

## 📊 Data Sources
1. **NBA Team Stats**: https://www.nba.com/stats/teams
2. **Injury Data**: https://www.basketball-reference.com/friv/injuries.fcgi
3. **Transaction Data**: https://www.prosportstransactions.com/basketball/Search/Search.php

## 🚀 Project Structure
```
sports analytics eda/
├── CLAUDE.md
├── nba_eda.py           # Main analysis script
├── data/                # Raw data files
└── outputs/             # Visualizations and results
```

## 📋 EDA Requirements
- ✅ At least 2 visualizations
- ✅ One summary statistics table
- ✅ Clear labels and titles
- ✅ Written analysis and reflection

## 🔑 Key Variables
- **Fatigue Metrics**: Minutes played, back-to-back games
- **Injury Metrics**: Number of injured players, injury severity, games missed
- **Performance Metrics**: Win/loss record, points differential, team efficiency

## 📝 Analysis Plan
1. Load and clean all datasets
2. Merge injury/transaction data with team performance
3. Calculate fatigue indicators (minutes per game, rest days)
4. Visualize relationships between injuries/fatigue and performance
5. Generate summary statistics by team/season
6. Interpret findings and identify patterns

## 🔧 Dependencies
- pandas
- numpy
- matplotlib
- seaborn
- requests
- beautifulsoup4 (for web scraping if needed)

## ⚠️ Notes
- NBA.com data may require API or web scraping
- Injury data updated regularly - check dates
- Consider seasonal variations in analysis
