import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the scored dataset
scored_file = "scored_indonesian_sentiment.csv"
print(f"Loading scored dataset: {scored_file}...")
df = pd.read_csv(scored_file)

# Count raw totals per candidate per sentiment label
counts_df = df.groupby(['target_candidate', 'sentiment_label']).size().reset_index(name='count')

# Calculate percentages to ensure fair scale comparison
total_counts = df.groupby('target_candidate').size().reset_index(name='total')
merged_df = pd.merge(counts_df, total_counts, on='target_candidate')
merged_df['percentage'] = (merged_df['count'] / merged_df['total']) * 100

# Set up the visual style
sns.set_theme(style="whitegrid")
plt.figure(figsize=(10, 6))

# Define an intuitive color palette: Negative = Red, Neutral = Gray, Positive = Green
sentiment_colors = {"Negative": "#e74c3c", "Neutral": "#95a5a6", "Positive": "#2ecc71"}

# Create the grouped bar chart
ax = sns.barplot(
    data=merged_df,
    x="target_candidate",
    y="percentage",
    hue="sentiment_label",
    palette=sentiment_colors,
    edgecolor="black"
)

# Add titles and labels
plt.title("Comparative Sentiment Analysis: Ahok vs. Sherly Annavita\n(Potential Next-Gen Indonesian Presidential Candidates)", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Target Candidate", fontsize=12, fontweight='bold')
plt.ylabel("Percentage of Total Public Discourse (%)", fontsize=12, fontweight='bold')
plt.ylim(0, 100)

# Add percentage text labels on top of each bar for easier scanning
for p in ax.patches:
    height = p.get_height()
    if height > 0:  # Only label bars that actually have value
        ax.annotate(f'{height:.1f}%',
                    (p.get_x() + p.get_width() / 2., height),
                    ha='center', va='center',
                    xytext=(0, 8),
                    textcoords='offset points',
                    fontsize=10, fontweight='bold')

plt.legend(title="Sentiment", loc="upper right")
plt.tight_layout()

# Save the plot as an image file
output_image = "political_sentiment_comparison.png"
plt.savefig(output_image, dpi=300)
print(f"🚀 Dashboard generated successfully and saved as '{output_image}'!")

# Display the window
plt.show()