# %% [markdown]
# # ViZARTS 3.0 Workshop Data Analysis
# Interactive analysis of survey responses from all four workshop iterations
# Load the consolidated_responses.csv and extract insights related to the report

# %% 
# Import Required Libraries and Load Data
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import re
import warnings
warnings.filterwarnings('ignore')

# Set up plotting style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 6)

# Load the data
data_path = Path('Data/processed/consolidated_responses.csv')
df = pd.read_csv(data_path)

print("Dataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nFirst few rows:")
df.head()

# %% [markdown]
# ## Data Overview
# Check basic info about the dataset

# %%
print("Data Types:")
print(df.dtypes)
print("\n" + "="*80)
print("Missing Values by Column:")
missing = df.isnull().sum()
print(missing[missing > 0].sort_values(ascending=False))

# %% [markdown]
# ## Workshop Distribution
# See how many responses we have per workshop

# %%
# Identify workshop column
workshop_col = None
for col in df.columns:
    if 'workshop' in col.lower():
        workshop_col = col
        break

if workshop_col:
    print(f"Workshop column found: {workshop_col}")
    print("\nResponses per workshop:")
    print(df[workshop_col].value_counts().sort_index())
else:
    print("Workshop column not found. Checking available columns for workshop info...")
    # Try to infer from timestamps or other columns
    print(df.columns)

# %% [markdown]
# ## Participant Roles Analysis
# Analyze what roles participated in each workshop

# %%
# Find the role column
role_col = None
for col in df.columns:
    if 'role' in col.lower() and ('production' in col.lower() or 'which' in col.lower()):
        if 'missing' not in col.lower():
            role_col = col
            break

if role_col:
    print(f"Role column: {role_col}\n")
    # Count roles - they might be comma-separated
    all_roles = []
    for val in df[role_col].dropna():
        if isinstance(val, str):
            roles = [r.strip() for r in str(val).split(',')]
            all_roles.extend(roles)
    
    role_counts = pd.Series(all_roles).value_counts()
    print("Most common roles:")
    print(role_counts.head(15))
else:
    print("Checking columns for role info...")
    for col in df.columns:
        if 'role' in col.lower():
            print(f"\nFound: {col}")

# %% [markdown]
# ## Prior Experience with VP and AI
# Understanding participant backgrounds

# %%
# Find VP and AI experience columns
vp_cols = [col for col in df.columns if 'virtual production' in col.lower()]
ai_cols = [col for col in df.columns if ('ai' in col.lower() or 'artificial' in col.lower()) and 'before' in col.lower()]

print("VP Experience Columns:", vp_cols[:2] if vp_cols else "Not found")
print("AI Experience Columns:", ai_cols[:2] if ai_cols else "Not found")

if vp_cols:
    vp_col = vp_cols[0]
    print(f"\n{vp_col}:")
    print(df[vp_col].value_counts())

if ai_cols:
    ai_col = ai_cols[0]
    print(f"\n{ai_col}:")
    print(df[ai_col].value_counts())

# %% [markdown]
# ## Learning Outcomes - What did participants learn?
# Analyze key insights about learning

# %%
# Find columns related to learning and valuable things learned
learning_cols = [col for col in df.columns if 'learn' in col.lower() or 'valuable' in col.lower()]

print("Learning-related columns found:")
for col in learning_cols[:5]:
    print(f"\n{col}")
    # Show some sample responses
    samples = df[col].dropna().head(3)
    for i, sample in enumerate(samples, 1):
        if isinstance(sample, str) and len(sample) > 50:
            print(f"  {i}. {sample[:100]}...")
        elif isinstance(sample, str):
            print(f"  {i}. {sample}")

# %% [markdown]
# ## Creativity and Efficiency Metrics
# Numerical ratings comparing AI/VP to traditional filmmaking

# %%
# Find numeric rating columns (0-10 scale)
numeric_cols = []
for col in df.columns:
    if df[col].dtype in ['float64', 'int64']:
        # Check if values are in 0-10 range
        valid_vals = df[col].dropna()
        if len(valid_vals) > 0 and valid_vals.max() <= 10 and valid_vals.min() >= 0:
            numeric_cols.append(col)

print(f"Found {len(numeric_cols)} numeric rating columns")
print("\nSample numeric columns:")
for col in numeric_cols[:10]:
    print(f"  - {col}")
    stats = df[col].describe()
    print(f"    Mean: {stats['mean']:.2f}, Median: {stats['50%']:.2f}")

# %% [markdown]
# ## Best Experiences and Improvements
# What worked well and what could be better

# %%
# Find columns about best experience and improvements
best_exp_cols = [col for col in df.columns if 'best experience' in col.lower()]
improve_cols = [col for col in df.columns if 'better' in col.lower() or 'improve' in col.lower()]

print("=" * 80)
print("BEST EXPERIENCES:")
print("=" * 80)
if best_exp_cols:
    col = best_exp_cols[0]
    samples = df[col].dropna().head(5)
    for i, sample in enumerate(samples, 1):
        if isinstance(sample, str):
            print(f"\n{i}. {sample}")

print("\n" + "=" * 80)
print("IMPROVEMENTS MENTIONED:")
print("=" * 80)
if improve_cols:
    col = improve_cols[0]
    samples = df[col].dropna().head(5)
    for i, sample in enumerate(samples, 1):
        if isinstance(sample, str) and len(sample) > 0:
            print(f"\n{i}. {sample[:150]}")

# %% [markdown]
# ## Future Participation Intentions
# Would participants continue with VP/AI and ViZARTS?

# %%
# Find future participation columns
future_cols = [col for col in df.columns if 'future' in col.lower() or 'motivated' in col.lower()]

print("Future participation columns:")
for col in future_cols:
    print(f"\n{col}")
    # Try to get numeric values
    numeric_vals = pd.to_numeric(df[col], errors='coerce').dropna()
    if len(numeric_vals) > 0:
        print(f"  Mean score: {numeric_vals.mean():.2f}/10")
        print(f"  Median: {numeric_vals.median():.1f}")
        print(f"  Responses: {len(numeric_vals)}")
    else:
        print(f"  Value counts:")
        print(f"  {df[col].value_counts().head()}")

# %% [markdown]
# ## Feedback on Final Video/Results
# How participants felt about the outputs

# %%
# Find columns about the final video/results
video_cols = [col for col in df.columns if 'final video' in col.lower() or 'result' in col.lower()]

print("Final video/results feedback:")
for col in video_cols[:3]:
    print(f"\n{col}:")
    samples = df[col].dropna().head(3)
    for i, sample in enumerate(samples, 1):
        if isinstance(sample, str):
            print(f"  {i}. {sample[:120]}")

# %% [markdown]
# ## Key Quotes for the Report
# Extract particularly strong quotes that validate project goals

# %%
# Find columns with extended responses
quote_fields = [
    'Why? (Now, after the production week, please elaborate',
    'Any final comments',
    'Why / Why not',
    'best experience'
]

print("="*80)
print("STRONG QUOTES FOR REPORT:")
print("="*80)

for quote_field in quote_fields:
    matching_cols = [col for col in df.columns if quote_field.lower() in col.lower()]
    if matching_cols:
        col = matching_cols[0]
        responses = df[col].dropna()
        strong_quotes = [r for r in responses if isinstance(r, str) and len(r) > 50]
        if strong_quotes:
            print(f"\n{col[:60]}...")
            for quote in strong_quotes[:2]:
                print(f'  "{quote}"')

# %% [markdown]
# ## Themes Analysis - Text Processing
# Identify recurring themes in responses

# %%
# Combine text responses and look for themes
all_text = []
for col in df.columns:
    if df[col].dtype == 'object':
        text_responses = df[col].dropna()
        valid_text = [str(t) for t in text_responses if isinstance(t, str) and len(str(t)) > 30]
        all_text.extend(valid_text)

# Count key theme words
themes = {
    'Creativity': ['creative', 'creativity', 'creative freedom', 'imagination'],
    'Efficiency': ['efficient', 'fast', 'quick', 'time saving', 'streamline'],
    'Learning': ['learn', 'understanding', 'knowledge', 'skill', 'education'],
    'Collaboration': ['teamwork', 'collaboration', 'together', 'cooperation', 'network'],
    'Real-time': ['real-time', 'in-camera', 'live', 'immediate'],
    'Cost': ['budget', 'cheap', 'affordable', 'cost', 'expensive'],
    'Technical': ['technical', 'workflow', 'pipeline', 'tool', 'engine'],
    'Industry Future': ['future', 'industry', 'professional', 'Denmark', 'production']
}

print("RECURRING THEMES IN RESPONSES:")
print("="*80)
theme_counts = {}
for theme, keywords in themes.items():
    count = 0
    for text in all_text:
        for keyword in keywords:
            if keyword.lower() in text.lower():
                count += 1
                break  # Count only once per text
    theme_counts[theme] = count

for theme, count in sorted(theme_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"{theme:.<30} {count:>3} mentions")

# %% [markdown]
# ## Statistical Summary - Numeric Patterns
# Analyze trends in the rating scales

# %%
# Extract and analyze the key rating questions
rating_questions = {}

for col in numeric_cols:
    if 'creativity' in col.lower() or 'efficiency' in col.lower() or 'motivation' in col.lower():
        valid_ratings = pd.to_numeric(df[col], errors='coerce').dropna()
        if len(valid_ratings) > 3:
            rating_questions[col[:50]] = {
                'mean': valid_ratings.mean(),
                'std': valid_ratings.std(),
                'count': len(valid_ratings),
                'min': valid_ratings.min(),
                'max': valid_ratings.max()
            }

print("KEY RATING METRICS (0-10 scale):")
print("="*80)
for q, stats in sorted(rating_questions.items(), key=lambda x: x[1]['mean'], reverse=True):
    print(f"\n{q}")
    print(f"  Mean: {stats['mean']:.2f} | Std: {stats['std']:.2f} | N={stats['count']}")
    print(f"  Range: {stats['min']:.0f}-{stats['max']:.0f}")

# %% [markdown]
# ## Workshop Progression
# How did responses evolve from W1 to W4?

# %%
# Try to identify workshop column
workshop_identifier = None
for col in df.columns:
    if 'workshop' in col.lower():
        workshop_identifier = col
        break

if workshop_identifier:
    print(f"Analyzing progression across workshops using: {workshop_identifier}")
    
    # Group numeric responses by workshop
    progression = {}
    for col in numeric_cols[:10]:  # Sample of numeric columns
        grouped = df.groupby(workshop_identifier)[col].mean()
        if len(grouped) > 1:
            col_short = col[:40]
            progression[col_short] = grouped
    
    if progression:
        print("\nMean scores by workshop iteration:")
        prog_df = pd.DataFrame(progression).dropna()
        print(prog_df.to_string())
else:
    print("Could not identify workshop column for progression analysis")

# %% [markdown]
# ## Summary Statistics for Report
# Key numbers to include in ViZARTS 3.0 report

# %%
print("="*80)
print("KEY STATISTICS FOR NFF REPORT")
print("="*80)
print(f"\nTotal Responses: {len(df)}")
print(f"Total Participants (estimated): {df['Full name'].nunique() if 'Full name' in df.columns else 'N/A'}")

# Extract numbers mentioned in report context
ansøgere = 145
deltager_total = 95
optagelsesrate = 65

print(f"\nParticipant Statistics:")
print(f"  - Total Applicants: {ansøgere}")
print(f"  - Total Participants: {deltager_total}")
print(f"  - Selection Rate: {optagelsesrate}%")

# Average engagement scores
engagement_cols = [col for col in numeric_cols if 'motivation' in col.lower() or 'participate' in col.lower()]
if engagement_cols:
    avg_engagement = []
    for col in engagement_cols:
        vals = pd.to_numeric(df[col], errors='coerce').dropna()
        if len(vals) > 2:
            avg_engagement.append(vals.mean())
    
    if avg_engagement:
        print(f"\nAverage Motivation/Participation Scores: {np.mean(avg_engagement):.1f}/10")

# %% [markdown]
# ## Interactive Data Exploration
# Use this cell to ask custom questions about the data

# %%
# Example: Search for specific themes in responses
def search_responses(keyword, columns=None):
    """Search for keyword in text responses"""
    if columns is None:
        columns = [col for col in df.columns if df[col].dtype == 'object']
    
    results = []
    for col in columns:
        matches = df[col].dropna()
        for idx, text in enumerate(matches):
            if isinstance(text, str) and keyword.lower() in text.lower():
                results.append({
                    'column': col[:50],
                    'text': text[:150],
                    'index': idx
                })
    
    return pd.DataFrame(results)

# Try some example searches
print("Examples of how to search the data:")
print("\n1. Search for 'sci-fi':")
sci_fi_results = search_responses('sci-fi')
print(f"   Found {len(sci_fi_results)} mentions")

print("\n2. Search for 'budget':")
budget_results = search_responses('budget')
print(f"   Found {len(budget_results)} mentions")

print("\n3. Search for 'professional':")
prof_results = search_responses('professional')
print(f"   Found {len(prof_results)} mentions")

# %% [markdown]
# ## Visualizations - Creativity Metrics
# Plot how creativity perceptions evolved across workshops

# %%
# Helper function to shorten long question text
def shorten_question(q, max_len=50):
    if len(q) > max_len:
        return q[:max_len].rsplit(' ', 1)[0] + '...'
    return q

# Extract creativity ratings
creativity_data = []
for col in numeric_cols:
    if 'creativity' in col.lower():
        clean_ratings = pd.to_numeric(df[col], errors='coerce').dropna()
        if len(clean_ratings) > 3:
            creativity_data.append({
                'question': shorten_question(col, 45),
                'full_question': col,
                'mean': clean_ratings.mean(),
                'std': clean_ratings.std(),
                'count': len(clean_ratings)
            })

if creativity_data:
    fig, ax = plt.subplots(figsize=(13, 5))
    cdata = pd.DataFrame(creativity_data)
    bars = ax.barh(range(len(cdata)), cdata['mean'], xerr=cdata['std'], capsize=5, alpha=0.7, color='steelblue')
    ax.set_yticks(range(len(cdata)))
    ax.set_yticklabels(cdata['question'], fontsize=9)
    ax.set_xlabel('Rating (0-10 scale)', fontsize=10)
    ax.set_title('Creativity Perceptions in AI & VP Workflows', fontsize=12, fontweight='bold')
    ax.set_xlim(0, 10)
    ax.axvline(x=5, color='red', linestyle='--', alpha=0.3, linewidth=1)
    # Add value labels on bars
    for i, (idx, row) in enumerate(cdata.iterrows()):
        ax.text(row['mean'] + 0.2, i, f"{row['mean']:.1f}", va='center', fontsize=8)
    plt.tight_layout()
    plt.show()
    print(f"Plotted {len(creativity_data)} creativity questions")

# %% [markdown]
# ## Efficiency Ratings Comparison
# How efficient is AI/VP compared to traditional methods?

# %%
# Extract efficiency ratings
efficiency_data = []
for col in numeric_cols:
    if 'efficiency' in col.lower() or ('time' in col.lower() and 'aspect' not in col.lower()):
        clean_ratings = pd.to_numeric(df[col], errors='coerce').dropna()
        if len(clean_ratings) > 3:
            efficiency_data.append({
                'question': shorten_question(col, 45),
                'full_question': col,
                'mean': clean_ratings.mean(),
                'count': len(clean_ratings)
            })

if efficiency_data:
    fig, ax = plt.subplots(figsize=(13, 5))
    edata = pd.DataFrame(efficiency_data)
    colors = ['green' if x > 5 else 'orange' if x > 3 else 'red' for x in edata['mean']]
    bars = ax.barh(range(len(edata)), edata['mean'], alpha=0.7, color=colors)
    ax.set_yticks(range(len(edata)))
    ax.set_yticklabels(edata['question'], fontsize=9)
    ax.set_xlabel('Rating (0-10 scale)', fontsize=10)
    ax.set_title('Efficiency & Time Perceptions - AI/VP vs Traditional', fontsize=12, fontweight='bold')
    ax.set_xlim(0, 10)
    ax.axvline(x=5, color='gray', linestyle='--', alpha=0.3, linewidth=1)
    # Add value labels
    for i, (idx, row) in enumerate(edata.iterrows()):
        ax.text(row['mean'] + 0.2, i, f"{row['mean']:.1f}", va='center', fontsize=8)
    plt.tight_layout()
    plt.show()
    print(f"Plotted {len(efficiency_data)} efficiency questions")

# %% [markdown]
# ## Future Participation & Motivation Trends
# How motivated are participants for future work?

# %%
# Extract motivation scores
motivation_data = []
for col in numeric_cols:
    if 'motivated' in col.lower() or ('future' in col.lower() and 'would' in col.lower()):
        clean_ratings = pd.to_numeric(df[col], errors='coerce').dropna()
        if len(clean_ratings) > 3:
            # Simplify question names
            q_short = col.split('(')[0].replace('If I', '').replace('would be motivated', '').strip()
            q_short = shorten_question(q_short, 40)
            motivation_data.append({
                'question': q_short if q_short else shorten_question(col, 40),
                'full_question': col,
                'mean': clean_ratings.mean(),
                'std': clean_ratings.std(),
                'count': len(clean_ratings)
            })

if motivation_data:
    fig, ax = plt.subplots(figsize=(13, 5))
    mdata = pd.DataFrame(motivation_data).sort_values('mean', ascending=True)
    bars = ax.barh(range(len(mdata)), mdata['mean'], xerr=mdata['std'], capsize=5, alpha=0.75, color='darkgreen')
    ax.set_yticks(range(len(mdata)))
    ax.set_yticklabels(mdata['question'], fontsize=9)
    ax.set_xlabel('Motivation Score (0-10)', fontsize=10)
    ax.set_title('Future Participation & Motivation Levels', fontsize=12, fontweight='bold')
    ax.set_xlim(0, 10)
    ax.axvline(x=5, color='gray', linestyle='--', alpha=0.3, linewidth=1)
    # Add value labels
    for i, (idx, row) in enumerate(mdata.iterrows()):
        ax.text(row['mean'] + 0.2, i, f"{row['mean']:.1f}", va='center', fontsize=8)
    plt.tight_layout()
    plt.show()
    print(f"Plotted {len(motivation_data)} motivation questions")

# %% [markdown]
# ## Distribution of Ratings for Key Questions
# Histograms showing how responses spread across the scale

# %%
# Identify top questions by response count
top_rating_cols = sorted(
    [(col, pd.to_numeric(df[col], errors='coerce').dropna().__len__()) 
     for col in numeric_cols if pd.to_numeric(df[col], errors='coerce').dropna().__len__() > 5],
    key=lambda x: x[1],
    reverse=True
)[:4]

if top_rating_cols:
    fig, axes = plt.subplots(2, 2, figsize=(15, 9))
    axes = axes.flatten()
    
    for idx, (col, count) in enumerate(top_rating_cols):
        clean_ratings = pd.to_numeric(df[col], errors='coerce').dropna()
        axes[idx].hist(clean_ratings, bins=11, alpha=0.7, color='steelblue', edgecolor='black')
        axes[idx].set_xlabel('Rating (0-10)', fontsize=9)
        axes[idx].set_ylabel('Frequency', fontsize=9)
        
        # Shorten title
        title_short = shorten_question(col, 60)
        axes[idx].set_title(f'{title_short}\n(n={count}, μ={clean_ratings.mean():.1f})', 
                           fontsize=9, fontweight='bold')
        axes[idx].set_xlim(-0.5, 10.5)
        axes[idx].axvline(clean_ratings.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {clean_ratings.mean():.1f}')
        axes[idx].legend(fontsize=8)
        axes[idx].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    print(f"Plotted distribution of {len(top_rating_cols)} key questions")

# %% [markdown]
# ## Workshop Progression Over Time
# How did metrics evolve from Workshop 1 to 4?

# %%
if workshop_identifier:
    # Get numeric columns that are clearly rating questions
    progression_cols = [col for col in numeric_cols 
                       if ('creativity' in col.lower() or 'efficiency' in col.lower() or 'motivated' in col.lower())
                       and len(df[col].dropna()) > 3]
    
    if progression_cols:
        fig, axes = plt.subplots(1, 3, figsize=(16, 5))
        
        # Group by workshop
        ws_groups = df.groupby(workshop_identifier)
        
        # Plot 1: Average creativity across workshops
        creativity_prog = []
        for ws_name, group in ws_groups:
            creativ_cols = [col for col in progression_cols if 'creativity' in col.lower()]
            if creativ_cols:
                avg = pd.to_numeric(group[creativ_cols[0]], errors='coerce').mean()
                creativity_prog.append({'workshop': str(ws_name), 'avg': avg})
        
        if creativity_prog:
            cp_df = pd.DataFrame(creativity_prog).sort_values('workshop')
            axes[0].plot(range(len(cp_df)), cp_df['avg'].values, marker='o', linewidth=2.5, markersize=10, color='steelblue')
            axes[0].set_xticks(range(len(cp_df)))
            axes[0].set_xticklabels(cp_df['workshop'].values, fontsize=10)
            axes[0].set_ylabel('Avg Rating', fontsize=10)
            axes[0].set_xlabel('Workshop', fontsize=10)
            axes[0].set_title('Creativity Score Progression', fontsize=11, fontweight='bold')
            axes[0].set_ylim(0, 10)
            axes[0].grid(True, alpha=0.3)
            # Add value labels
            for i, v in enumerate(cp_df['avg'].values):
                axes[0].text(i, v+0.2, f'{v:.1f}', ha='center', fontsize=9, fontweight='bold')
        
        # Plot 2: Average efficiency across workshops
        efficiency_prog = []
        for ws_name, group in ws_groups:
            eff_cols = [col for col in progression_cols if 'efficiency' in col.lower()]
            if eff_cols:
                avg = pd.to_numeric(group[eff_cols[0]], errors='coerce').mean()
                efficiency_prog.append({'workshop': str(ws_name), 'avg': avg})
        
        if efficiency_prog:
            ep_df = pd.DataFrame(efficiency_prog).sort_values('workshop')
            axes[1].plot(range(len(ep_df)), ep_df['avg'].values, marker='s', linewidth=2.5, markersize=10, color='darkgreen')
            axes[1].set_xticks(range(len(ep_df)))
            axes[1].set_xticklabels(ep_df['workshop'].values, fontsize=10)
            axes[1].set_ylabel('Avg Rating', fontsize=10)
            axes[1].set_xlabel('Workshop', fontsize=10)
            axes[1].set_title('Efficiency Score Progression', fontsize=11, fontweight='bold')
            axes[1].set_ylim(0, 10)
            axes[1].grid(True, alpha=0.3)
            # Add value labels
            for i, v in enumerate(ep_df['avg'].values):
                axes[1].text(i, v+0.2, f'{v:.1f}', ha='center', fontsize=9, fontweight='bold')
        
        # Plot 3: Participation numbers by workshop
        ws_counts = df[workshop_identifier].value_counts().sort_index()
        axes[2].bar(range(len(ws_counts)), ws_counts.values, alpha=0.7, color='coral', edgecolor='darkred', linewidth=1.5)
        axes[2].set_xticks(range(len(ws_counts)))
        axes[2].set_xticklabels([str(x) for x in ws_counts.index], fontsize=10)
        axes[2].set_ylabel('Number of Responses', fontsize=10)
        axes[2].set_xlabel('Workshop', fontsize=10)
        axes[2].set_title('Participant Response Rate', fontsize=11, fontweight='bold')
        # Add value labels
        for i, v in enumerate(ws_counts.values):
            axes[2].text(i, v+0.3, str(v), ha='center', fontsize=9, fontweight='bold')
        
        plt.tight_layout()
        plt.show()
        print("Plotted workshop progression")

# %% [markdown]
# ## Correlation Matrix - Relationships Between Metrics
# See which aspects of learning correlate with each other

# %%
# Create correlation matrix of numeric columns
if len(numeric_cols) > 5:
    corr_subset = df[numeric_cols[:12]].apply(pd.to_numeric, errors='coerce')
    
    # Create shorter labels for better display
    short_labels = [shorten_question(col, 25) for col in numeric_cols[:12]]
    
    corr_matrix = corr_subset.corr()
    corr_matrix.index = short_labels
    corr_matrix.columns = short_labels
    
    fig, ax = plt.subplots(figsize=(13, 11))
    sns.heatmap(corr_matrix, annot=False, cmap='coolwarm', center=0, 
                square=True, ax=ax, cbar_kws={'label': 'Correlation'}, vmin=-1, vmax=1)
    ax.set_title('Correlation Matrix - Survey Metrics', fontsize=12, fontweight='bold')
    plt.xticks(rotation=45, ha='right', fontsize=8)
    plt.yticks(rotation=0, fontsize=8)
    plt.tight_layout()
    plt.show()
    print(f"Plotted correlation matrix for {len(numeric_cols[:12])} metrics")

# %% [markdown]
# ## Export Key Findings
# Prepare insights for the report

# %%
# Create a summary DataFrame for report
summary_insights = {
    'Total Responses': len(df),
    'Workshops': df[workshop_identifier].nunique() if workshop_identifier else 'N/A',
    'Most Common Roles': role_counts.index[0] if 'role_counts' in globals() else 'N/A',
    'Average Creativity Score': np.mean([s['mean'] for s in rating_questions.values() if 'creativity' in str(s)]) if rating_questions else 'N/A',
    'Key Theme': max(theme_counts.items(), key=lambda x: x[1])[0] if theme_counts else 'N/A'
}

print("SUMMARY FOR REPORT:")
print("="*80)
for key, value in summary_insights.items():
    print(f"{key:.<40} {value}")

print("\n" + "="*80)
print("Data exploration complete! You can now:")
print("  - Modify queries above to dig deeper")
print("  - Use search_responses() to find specific themes")
print("  - Visualize data with matplotlib/seaborn")
print("="*80)
