"""
Run all EDA + ML steps independently to produce:
  - iris_cleaned.csv
  - 12 visualization PNGs
  - SQL results via sqlite3
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3, os, warnings
warnings.filterwarnings('ignore')

plt.rcParams['figure.dpi'] = 120
sns.set_style('whitegrid')
PALETTE = ['#4C72B0', '#DD8452', '#55A868']
numeric_cols = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']

# ──────────────────────────────────────────────
# 1. Load & Clean
# ──────────────────────────────────────────────
df_raw = pd.read_csv('iris.csv')
df = df_raw.copy()
df.drop_duplicates(inplace=True)
df.reset_index(drop=True, inplace=True)
for col in numeric_cols:
    df[col] = df[col].astype(float)
df.to_csv('iris_cleaned.csv', index=False)
print(f'[OK] Cleaned CSV saved: {df.shape}')

# ──────────────────────────────────────────────
# 2. Visualizations
# ──────────────────────────────────────────────

def save(name):
    plt.savefig(name, bbox_inches='tight')
    plt.close()
    print(f'   Saved: {name}')

# VIZ 1 – Species Distribution
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
counts = df['Species'].value_counts()
bars = axes[0].bar(counts.index, counts.values, color=PALETTE, edgecolor='black', linewidth=0.7)
axes[0].set_title('Species Count Distribution', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Species'); axes[0].set_ylabel('Count')
for bar, val in zip(bars, counts.values):
    axes[0].text(bar.get_x()+bar.get_width()/2, val+0.5, str(val), ha='center', va='bottom', fontweight='bold')
axes[1].pie(counts.values, labels=counts.index, autopct='%1.1f%%', colors=PALETTE,
            startangle=90, wedgeprops={'edgecolor':'black','linewidth':0.7})
axes[1].set_title('Species Proportion', fontsize=13, fontweight='bold')
plt.suptitle('Visualization 1 – Species Distribution', fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
save('viz1_species_distribution.png')

# VIZ 2 – Histograms
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes = axes.flatten()
for i, col in enumerate(numeric_cols):
    for j, sp in enumerate(df['Species'].unique()):
        axes[i].hist(df[df['Species']==sp][col], bins=15, alpha=0.7,
                     color=PALETTE[j], label=sp, edgecolor='white')
    axes[i].set_title(f'{col} Distribution', fontsize=11, fontweight='bold')
    axes[i].set_xlabel(col); axes[i].set_ylabel('Frequency')
    axes[i].legend(fontsize=8)
plt.suptitle('Visualization 2 – Feature Distributions by Species', fontsize=14, fontweight='bold')
plt.tight_layout()
save('viz2_histograms.png')

# VIZ 3 – Boxplots
fig, axes = plt.subplots(1, 4, figsize=(16, 5))
for i, col in enumerate(numeric_cols):
    sns.boxplot(data=df, x='Species', y=col, palette=PALETTE, ax=axes[i], width=0.5, linewidth=1.2)
    axes[i].set_title(col, fontsize=11, fontweight='bold'); axes[i].set_xlabel('')
    axes[i].tick_params(axis='x', rotation=15)
plt.suptitle('Visualization 3 – Boxplots by Species', fontsize=14, fontweight='bold')
plt.tight_layout()
save('viz3_boxplots.png')

# VIZ 4 – Violin
fig, axes = plt.subplots(1, 4, figsize=(16, 5))
for i, col in enumerate(numeric_cols):
    sns.violinplot(data=df, x='Species', y=col, palette=PALETTE, ax=axes[i], inner='quartile')
    axes[i].set_title(col, fontsize=11, fontweight='bold'); axes[i].set_xlabel('')
    axes[i].tick_params(axis='x', rotation=15)
plt.suptitle('Visualization 4 – Violin Plots by Species', fontsize=14, fontweight='bold')
plt.tight_layout()
save('viz4_violin.png')

# VIZ 5 – Heatmap
fig, ax = plt.subplots(figsize=(7, 5))
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', ax=ax,
            linewidths=0.5, square=True, vmin=-1, vmax=1, cbar_kws={'shrink': 0.8})
ax.set_title('Visualization 5 – Feature Correlation Heatmap', fontsize=13, fontweight='bold')
plt.tight_layout()
save('viz5_heatmap.png')

# VIZ 6 – Petal Scatter
fig, ax = plt.subplots(figsize=(8, 5))
for j, sp in enumerate(df['Species'].unique()):
    sub = df[df['Species']==sp]
    ax.scatter(sub['PetalLengthCm'], sub['PetalWidthCm'], c=PALETTE[j], label=sp,
               s=60, edgecolors='black', linewidths=0.4, alpha=0.85)
ax.set_xlabel('Petal Length (cm)', fontsize=12); ax.set_ylabel('Petal Width (cm)', fontsize=12)
ax.set_title('Visualization 6 – Petal Length vs Petal Width', fontsize=13, fontweight='bold')
ax.legend()
plt.tight_layout()
save('viz6_scatter_petal.png')

# VIZ 7 – Pair Plot
g = sns.pairplot(df, hue='Species', palette=PALETTE, diag_kind='kde',
                 plot_kws={'alpha':0.7, 's':30, 'edgecolor':'white', 'linewidth':0.3})
g.fig.suptitle('Visualization 7 – Pair Plot (All Features)', y=1.02, fontsize=14, fontweight='bold')
plt.savefig('viz7_pairplot.png', bbox_inches='tight')
plt.close()
print('   Saved: viz7_pairplot.png')

# VIZ 8 – Mean Bar
means = df.groupby('Species')[numeric_cols].mean().T
x = np.arange(len(means.index)); width = 0.25
fig, ax = plt.subplots(figsize=(10, 5))
for i, (sp, color) in enumerate(zip(means.columns, PALETTE)):
    ax.bar(x + i*width, means[sp], width, label=sp, color=color, edgecolor='black', linewidth=0.6)
ax.set_xticks(x + width); ax.set_xticklabels(means.index, fontsize=11)
ax.set_ylabel('Mean Value (cm)', fontsize=11)
ax.set_title('Visualization 8 – Mean Feature Values by Species', fontsize=13, fontweight='bold')
ax.legend()
plt.tight_layout()
save('viz8_mean_bar.png')

# VIZ 9 – Strip Plot
fig, axes = plt.subplots(1, 4, figsize=(16, 5))
for i, col in enumerate(numeric_cols):
    sns.stripplot(data=df, x='Species', y=col, palette=PALETTE, ax=axes[i], jitter=True, size=4, alpha=0.7)
    axes[i].set_title(col, fontsize=11, fontweight='bold'); axes[i].set_xlabel('')
    axes[i].tick_params(axis='x', rotation=15)
plt.suptitle('Visualization 9 – Strip Plots by Species', fontsize=14, fontweight='bold')
plt.tight_layout()
save('viz9_strip.png')

# VIZ 10 – Sepal Scatter
fig, ax = plt.subplots(figsize=(8, 5))
for j, sp in enumerate(df['Species'].unique()):
    sub = df[df['Species']==sp]
    ax.scatter(sub['SepalLengthCm'], sub['SepalWidthCm'], c=PALETTE[j], label=sp,
               s=60, edgecolors='black', linewidths=0.4, alpha=0.85)
ax.set_xlabel('Sepal Length (cm)', fontsize=12); ax.set_ylabel('Sepal Width (cm)', fontsize=12)
ax.set_title('Visualization 10 – Sepal Length vs Sepal Width', fontsize=13, fontweight='bold')
ax.legend()
plt.tight_layout()
save('viz10_scatter_sepal.png')

# ──────────────────────────────────────────────
# 3. ML
# ──────────────────────────────────────────────
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, ConfusionMatrixDisplay
from sklearn.decomposition import PCA

X = df[numeric_cols]
le = LabelEncoder()
y = le.fit_transform(df['Species'])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc  = scaler.transform(X_test)

models = {
    'Logistic Regression'  : LogisticRegression(max_iter=200, random_state=42),
    'K-Nearest Neighbors'  : KNeighborsClassifier(n_neighbors=5),
    'Support Vector Machine': SVC(kernel='rbf', C=1.0, random_state=42),
    'Random Forest'        : RandomForestClassifier(n_estimators=100, random_state=42)
}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
print(f'\n{"Model":<25} {"CV Mean":>10} {"CV Std":>9} {"Test Acc":>10}')
print('-'*57)
for name, model in models.items():
    cv_scores = cross_val_score(model, X_train_sc, y_train, cv=cv, scoring='accuracy')
    model.fit(X_train_sc, y_train)
    test_acc = accuracy_score(y_test, model.predict(X_test_sc))
    print(f'{name:<25} {cv_scores.mean():>10.4f} {cv_scores.std():>9.4f} {test_acc:>10.4f}')

# Best model
best = RandomForestClassifier(n_estimators=100, random_state=42)
best.fit(X_train_sc, y_train)
y_pred = best.predict(X_test_sc)
print('\n=== CLASSIFICATION REPORT ===')
print(classification_report(y_test, y_pred, target_names=le.classes_))

# Confusion Matrix
fig, ax = plt.subplots(figsize=(6, 5))
cm = confusion_matrix(y_test, y_pred)
disp = ConfusionMatrixDisplay(cm, display_labels=le.classes_)
disp.plot(ax=ax, colorbar=False, cmap='Blues')
ax.set_title('Confusion Matrix – Random Forest', fontsize=13, fontweight='bold')
plt.tight_layout()
save('viz_confusion_matrix.png')

# Feature Importance
fi = pd.Series(best.feature_importances_, index=numeric_cols).sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(fi.index, fi.values, color=PALETTE[0], edgecolor='black', linewidth=0.7)
for bar, val in zip(bars, fi.values):
    ax.text(val+0.005, bar.get_y()+bar.get_height()/2, f'{val:.3f}', va='center', fontsize=10)
ax.set_xlabel('Importance Score', fontsize=11)
ax.set_title('Feature Importance – Random Forest', fontsize=13, fontweight='bold')
plt.tight_layout()
save('viz_feature_importance.png')

# PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(scaler.fit_transform(X))
df_pca = pd.DataFrame(X_pca, columns=['PC1','PC2'])
df_pca['Species'] = df['Species'].values
fig, ax = plt.subplots(figsize=(8, 5))
for j, sp in enumerate(df['Species'].unique()):
    sub = df_pca[df_pca['Species']==sp]
    ax.scatter(sub['PC1'], sub['PC2'], c=PALETTE[j], label=sp, s=60, edgecolors='black', linewidths=0.4, alpha=0.85)
ax.set_xlabel(f'PC1 ({pca.explained_variance_ratio_[0]*100:.1f}% variance)', fontsize=11)
ax.set_ylabel(f'PC2 ({pca.explained_variance_ratio_[1]*100:.1f}% variance)', fontsize=11)
ax.set_title('PCA – 2D Visualization of Species Clusters', fontsize=13, fontweight='bold')
ax.legend()
plt.tight_layout()
save('viz_pca.png')

# ──────────────────────────────────────────────
# 4. SQL via SQLite
# ──────────────────────────────────────────────
conn = sqlite3.connect('iris_analysis.db')
df.to_sql('iris', conn, if_exists='replace', index=False)

queries = {
    'Q1 – Total Records'       : 'SELECT COUNT(*) AS TotalRecords FROM iris',
    'Q2 – Distinct Species'    : 'SELECT DISTINCT Species FROM iris ORDER BY Species',
    'Q3 – Count per Species'   : 'SELECT Species, COUNT(*) AS Count FROM iris GROUP BY Species',
    'Q4 – Avg Stats per Species': '''SELECT Species,
        ROUND(AVG(SepalLengthCm),2) AS Avg_SepalLen,
        ROUND(AVG(SepalWidthCm),2)  AS Avg_SepalWid,
        ROUND(AVG(PetalLengthCm),2) AS Avg_PetalLen,
        ROUND(AVG(PetalWidthCm),2)  AS Avg_PetalWid
        FROM iris GROUP BY Species ORDER BY Avg_PetalLen DESC''',
    'Q5 – Large Petals (>5cm)' : 'SELECT * FROM iris WHERE PetalLengthCm > 5.0 ORDER BY PetalLengthCm DESC LIMIT 5',
    'Q6 – HAVING Avg Sepal>6'  : '''SELECT Species, ROUND(AVG(SepalLengthCm),2) AS AvgSepal
        FROM iris GROUP BY Species HAVING AvgSepal > 6.0''',
    'Q7 – Petal Size Category' : '''SELECT Species, PetalLengthCm,
        CASE WHEN PetalLengthCm < 2.0 THEN "Small"
             WHEN PetalLengthCm < 4.5 THEN "Medium"
             ELSE "Large" END AS PetalSize
        FROM iris ORDER BY PetalLengthCm LIMIT 10''',
    'Q8 – Petal Area by Species': '''SELECT Species,
        ROUND(AVG(PetalLengthCm*PetalWidthCm),2) AS Avg_PetalArea
        FROM iris GROUP BY Species ORDER BY Avg_PetalArea DESC''',
}
with open('sql_results.txt', 'w') as f:
    for title, sql in queries.items():
        f.write(f'\n{"="*60}\n{title}\n{"="*60}\n')
        result = pd.read_sql_query(sql, conn)
        f.write(result.to_string(index=False))
        f.write('\n')
        print(f'\n{title}')
        print(result.to_string(index=False))

conn.close()
print('\n[OK] SQL results saved to sql_results.txt')
print('\n[OK] ALL DONE!')
files = [f for f in os.listdir('.') if f.endswith(('.csv','.png','.sql','.txt','.db'))]
for f in sorted(files):
    print(f'   {f}')
