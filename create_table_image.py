"""
Create a professional-looking table image for the EDA report
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load the summary statistics
summary_stats = pd.read_csv('summary_statistics_table.csv', index_col=0)

# Create figure
fig, ax = plt.subplots(figsize=(12, 6))
ax.axis('tight')
ax.axis('off')

# Prepare data for table
table_data = []
row_labels = []

for idx in summary_stats.index:
    row_labels.append(idx.capitalize())
    row_data = [f"{val:.2f}" for val in summary_stats.loc[idx].values]
    table_data.append(row_data)

# Column headers
col_labels = ['Win %', 'PPG', 'Point Diff', 'Games Lost\n(Injury)', 'B2B Games']

# Create table
table = ax.table(cellText=table_data,
                rowLabels=row_labels,
                colLabels=col_labels,
                cellLoc='center',
                rowLoc='center',
                loc='center',
                colWidths=[0.15, 0.15, 0.15, 0.2, 0.15])

# Style the table
table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 2.5)

# Header styling
for i in range(len(col_labels)):
    cell = table[(0, i)]
    cell.set_facecolor('#4472C4')
    cell.set_text_props(weight='bold', color='white', fontsize=12)

# Row label styling
for i in range(len(row_labels)):
    cell = table[(i+1, -1)]
    cell.set_facecolor('#D9E2F3')
    cell.set_text_props(weight='bold', fontsize=11)

# Alternate row colors
for i in range(len(row_labels)):
    for j in range(len(col_labels)):
        cell = table[(i+1, j)]
        if i % 2 == 0:
            cell.set_facecolor('#F2F2F2')
        else:
            cell.set_facecolor('white')
        cell.set_text_props(fontsize=11)

# Highlight median row
median_row = len(row_labels)  # Last row is median
for j in range(len(col_labels)):
    cell = table[(median_row, j)]
    cell.set_facecolor('#FFF2CC')
    cell.set_text_props(weight='bold')

# Add title
plt.title('Table 1: Summary Statistics - NBA 2024-25 Season Performance, Injuries, and Fatigue',
          fontsize=14, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('summary_statistics_table.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✓ Created: summary_statistics_table.png")
plt.close()

print("\nTable created successfully!")
print("  • File: summary_statistics_table.png")
print("  • Ready to paste into your document")
