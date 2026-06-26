"""
Runs the full analytics pipeline locally and saves all dashboard charts.
Equivalent to running every cell in healthcare_analytics_demo.ipynb.
"""
import os, json, warnings
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

warnings.filterwarnings('ignore')
sns.set_theme(style='whitegrid', palette='muted')

OUT_DIR  = os.path.join(os.path.dirname(__file__), 'dashboard_output')
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data', 'sample_data')
os.makedirs(OUT_DIR, exist_ok=True)

print("Loading data...")
patients   = pd.read_csv(os.path.join(DATA_DIR, 'patients.csv'))
admissions = pd.read_csv(os.path.join(DATA_DIR, 'admissions.csv'),
                         parse_dates=['admit_date','discharge_date'])
with open(os.path.join(DATA_DIR, 'iot_vitals.json'), encoding='utf-8') as f:
    vitals = pd.DataFrame(json.load(f))
vitals['timestamp'] = pd.to_datetime(vitals['timestamp'])

# ── Enrich admissions ─────────────────────────────────────────────────────
df = admissions.merge(
    patients[['patient_id','age','gender','chronic_conditions','region']],
    on='patient_id', how='left')
bins   = [0, 17, 39, 64, 120]
labels = ['Pediatric', 'Young Adult', 'Adult', 'Senior']
df['age_group'] = pd.cut(df['age'], bins=bins, labels=labels)
df['year']  = df['admit_date'].dt.year
df['month'] = df['admit_date'].dt.month

TEAL   = '#028090'
NAVY   = '#1A2340'
CORAL  = '#E8437D'
ORANGE = '#DD6B20'
GREEN  = '#276749'
PURPLE = '#805AD5'

# ══════════════════════════════════════════════════════════════════════════
# CHART 1 – Readmission Rate by Department
# ══════════════════════════════════════════════════════════════════════════
dept_kpi = df.groupby('department').agg(
    total   = ('admission_id', 'count'),
    readmit = ('readmitted_within_30d', 'sum'),
    avg_los = ('length_of_stay_days', 'mean'),
    avg_wait= ('waiting_time_minutes', 'mean'),
    avg_cost= ('total_cost_usd', 'mean'),
).reset_index()
dept_kpi['readmission_rate_pct'] = (dept_kpi['readmit']/dept_kpi['total']*100).round(2)
dept_kpi = dept_kpi.sort_values('readmission_rate_pct', ascending=False)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('Department KPIs', fontsize=14, fontweight='bold', color=NAVY)

axes[0].barh(dept_kpi['department'], dept_kpi['readmission_rate_pct'], color=TEAL)
axes[0].set_xlabel('Readmission Rate (%)')
axes[0].set_title('30-Day Readmission Rate by Department')
for i, v in enumerate(dept_kpi['readmission_rate_pct']):
    axes[0].text(v + 0.2, i, f'{v:.1f}%', va='center', fontsize=9)

axes[1].bar(dept_kpi['department'], dept_kpi['avg_wait'], color=CORAL)
axes[1].set_ylabel('Minutes')
axes[1].set_title('Average Waiting Time by Department')
axes[1].tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '01_dept_kpi.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 01_dept_kpi.png")

# ══════════════════════════════════════════════════════════════════════════
# CHART 2 – Monthly Admission Trend
# ══════════════════════════════════════════════════════════════════════════
monthly = df.groupby(['year','month']).agg(
    admissions   = ('admission_id', 'count'),
    readmissions = ('readmitted_within_30d', 'sum'),
    avg_cost     = ('total_cost_usd', 'mean'),
).reset_index()
monthly['period'] = monthly['year'].astype(str)+'-'+monthly['month'].astype(str).str.zfill(2)

fig, ax1 = plt.subplots(figsize=(14, 5))
ax1.bar(monthly['period'], monthly['admissions'], color=TEAL, alpha=0.7, label='Admissions')
ax2 = ax1.twinx()
ax2.plot(monthly['period'], monthly['readmissions'], 'o-', color=CORAL, label='Readmissions', linewidth=2)
ax1.set_ylabel('Total Admissions', color=TEAL)
ax2.set_ylabel('Readmissions', color=CORAL)
ax1.set_title('Monthly Admission & Readmission Trend', fontsize=13, fontweight='bold', color=NAVY)
ax1.tick_params(axis='x', rotation=45)
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1+lines2, labels1+labels2, loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '02_monthly_trend.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 02_monthly_trend.png")

# ══════════════════════════════════════════════════════════════════════════
# CHART 3 – IoT Anomaly Detection
# ══════════════════════════════════════════════════════════════════════════
vitals['date'] = vitals['timestamp'].dt.date
daily_anom = vitals.groupby('date').agg(
    readings  = ('reading_id', 'count'),
    anomalies = ('anomaly_flag', 'sum'),
).reset_index()
daily_anom['anomaly_rate_pct'] = (daily_anom['anomalies']/daily_anom['readings']*100).round(2)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('IoT Vital Signs Monitoring', fontsize=14, fontweight='bold', color=NAVY)

axes[0].plot(daily_anom['date'], daily_anom['anomaly_rate_pct'], color=CORAL, linewidth=1.5)
axes[0].fill_between(daily_anom['date'], daily_anom['anomaly_rate_pct'], alpha=0.2, color=CORAL)
axes[0].set_title('Daily IoT Anomaly Rate (%)')
axes[0].set_xlabel('Date'); axes[0].set_ylabel('Anomaly Rate (%)')
axes[0].tick_params(axis='x', rotation=45)

axes[1].hist(vitals['heart_rate_bpm'], bins=50, color=TEAL, edgecolor='white', alpha=0.85)
axes[1].axvline(45,  color='red',    linestyle='--', linewidth=1.5, label='Low threshold (45 bpm)')
axes[1].axvline(120, color='orange', linestyle='--', linewidth=1.5, label='High threshold (120 bpm)')
axes[1].set_title('Heart Rate Distribution')
axes[1].set_xlabel('Heart Rate (bpm)'); axes[1].set_ylabel('Count')
axes[1].legend(fontsize=9)

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '03_iot_anomalies.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 03_iot_anomalies.png")

# ══════════════════════════════════════════════════════════════════════════
# CHART 4 – Cost & LOS by Age Group
# ══════════════════════════════════════════════════════════════════════════
cost_age = df.groupby('age_group', observed=True).agg(
    avg_cost = ('total_cost_usd', 'mean'),
    avg_los  = ('length_of_stay_days', 'mean'),
    count    = ('admission_id', 'count'),
).reset_index()

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.suptitle('Cost & Length of Stay by Age Group', fontsize=14, fontweight='bold', color=NAVY)

colors = [TEAL, '#00A896', '#B7791F', CORAL]
axes[0].bar(cost_age['age_group'].astype(str), cost_age['avg_cost'], color=colors)
axes[0].set_title('Average Cost (USD) by Age Group')
axes[0].set_ylabel('USD')
for i, v in enumerate(cost_age['avg_cost']):
    axes[0].text(i, v+300, f'${v:,.0f}', ha='center', fontsize=9)

axes[1].bar(cost_age['age_group'].astype(str), cost_age['avg_los'], color=colors)
axes[1].set_title('Average Length of Stay (Days) by Age Group')
axes[1].set_ylabel('Days')
for i, v in enumerate(cost_age['avg_los']):
    axes[1].text(i, v+0.1, f'{v:.1f}d', ha='center', fontsize=9)

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '04_cost_by_age.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 04_cost_by_age.png")

# ══════════════════════════════════════════════════════════════════════════
# CHART 5 – Vital Signs SpO2 vs Heart Rate scatter
# ══════════════════════════════════════════════════════════════════════════
sample = vitals.sample(1000, random_state=42)
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle('IoT Vital Signs Analysis', fontsize=14, fontweight='bold', color=NAVY)

sc = axes[0].scatter(sample['heart_rate_bpm'], sample['spo2_pct'],
                     c=sample['anomaly_flag'], cmap='RdYlGn_r', alpha=0.5, s=15)
axes[0].axvline(45, color='red', linestyle='--', linewidth=1, label='HR thresholds')
axes[0].axvline(120, color='red', linestyle='--', linewidth=1)
axes[0].axhline(90, color='orange', linestyle='--', linewidth=1, label='SpO2 < 90%')
axes[0].set_xlabel('Heart Rate (bpm)'); axes[0].set_ylabel('SpO2 (%)')
axes[0].set_title('Heart Rate vs SpO2 (red = anomaly)')
plt.colorbar(sc, ax=axes[0], label='Anomaly')
axes[0].legend(fontsize=8)

device_anom = vitals.groupby('device_id').agg(
    total     = ('reading_id', 'count'),
    anomalies = ('anomaly_flag', 'sum')
).reset_index()
device_anom['rate'] = device_anom['anomalies']/device_anom['total']*100
top10 = device_anom.nlargest(10, 'rate')
axes[1].barh(top10['device_id'], top10['rate'], color=CORAL)
axes[1].set_xlabel('Anomaly Rate (%)')
axes[1].set_title('Top 10 Devices by Anomaly Rate')

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '05_vitals_analysis.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 05_vitals_analysis.png")

# ══════════════════════════════════════════════════════════════════════════
# CHART 6 – ML: Readmission Prediction
# ══════════════════════════════════════════════════════════════════════════
features = ['age','chronic_conditions','length_of_stay_days','waiting_time_minutes','total_cost_usd']
df_ml = df[features+['readmitted_within_30d','department','admission_type','gender']].copy().dropna()
for col in ['department','admission_type','gender']:
    df_ml[col] = df_ml[col].astype('category').cat.codes
X = df_ml[features+['department','admission_type','gender']]
y = df_ml['readmitted_within_30d']

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42,stratify=y)
clf = RandomForestClassifier(n_estimators=100,max_depth=8,random_state=42,class_weight='balanced')
clf.fit(X_train,y_train)
y_pred = clf.predict(X_test)
y_prob = clf.predict_proba(X_test)[:,1]
auc = roc_auc_score(y_test, y_prob)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))
fig.suptitle(f'Readmission Prediction Model  (ROC-AUC = {auc:.3f})', fontsize=13, fontweight='bold', color=NAVY)

fi = pd.Series(clf.feature_importances_, index=X.columns).sort_values()
fi.plot(kind='barh', ax=axes[0], color=TEAL)
axes[0].set_title('Feature Importance')
axes[0].set_xlabel('Importance (Gini)')

cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=axes[1],
            xticklabels=['Not Readmitted','Readmitted'],
            yticklabels=['Not Readmitted','Readmitted'])
axes[1].set_title('Confusion Matrix')
axes[1].set_ylabel('Actual'); axes[1].set_xlabel('Predicted')

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '06_ml_model.png'), dpi=150, bbox_inches='tight')
plt.close()
print(f"  Saved 06_ml_model.png  (ROC-AUC={auc:.3f})")

# ══════════════════════════════════════════════════════════════════════════
# CHART 7 – Risk Score Distribution
# ══════════════════════════════════════════════════════════════════════════
df['risk_score'] = (
    df['chronic_conditions']*15
    + df['age'].apply(lambda a: 20 if a >= 65 else 0)
    + df['readmitted_within_30d']*30
    + df['length_of_stay_days'].apply(lambda l: 10 if l > 7 else 0)
    + df['admission_type'].apply(lambda t: 10 if t == 'Emergency' else 0)
)
df['risk_category'] = pd.cut(df['risk_score'], bins=[-1,29,59,999], labels=['Low','Medium','High'])

fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle('Patient Risk Assessment', fontsize=14, fontweight='bold', color=NAVY)

risk_counts = df['risk_category'].value_counts()
axes[0].pie(risk_counts, labels=risk_counts.index, autopct='%1.1f%%',
            colors=[GREEN, ORANGE, CORAL], startangle=90,
            wedgeprops={'edgecolor':'white','linewidth':2})
axes[0].set_title('Risk Category Distribution')

dept_risk = df.groupby(['department','risk_category'], observed=True)['admission_id'].count().unstack(fill_value=0)
dept_risk.plot(kind='bar', ax=axes[1], color=[GREEN,ORANGE,CORAL], edgecolor='white')
axes[1].set_title('Risk Categories by Department')
axes[1].set_ylabel('Admissions')
axes[1].tick_params(axis='x', rotation=30)
axes[1].legend(title='Risk')

plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '07_risk_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 07_risk_distribution.png")

# ══════════════════════════════════════════════════════════════════════════
# CHART 8 – Resource Utilisation (Bed Occupancy Proxy)
# ══════════════════════════════════════════════════════════════════════════
bed_occ = df.groupby(['department','month']).agg(
    admissions = ('admission_id','count'),
    avg_los    = ('length_of_stay_days','mean'),
).reset_index()
bed_occ['bed_days'] = bed_occ['admissions'] * bed_occ['avg_los']
pivot = bed_occ.pivot(index='month', columns='department', values='bed_days').fillna(0)

fig, ax = plt.subplots(figsize=(14, 5))
pivot.plot(kind='area', ax=ax, alpha=0.6,
           color=[TEAL,'#00A896',CORAL,ORANGE,GREEN,PURPLE])
ax.set_title('Estimated Bed-Days Used per Month by Department', fontsize=13, fontweight='bold', color=NAVY)
ax.set_xlabel('Month'); ax.set_ylabel('Estimated Bed-Days')
ax.set_xticks(range(1,13))
ax.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
ax.legend(title='Department', bbox_to_anchor=(1.01,1), loc='upper left', fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(OUT_DIR, '08_bed_occupancy.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  Saved 08_bed_occupancy.png")

# ══════════════════════════════════════════════════════════════════════════
# SUMMARY TABLE
# ══════════════════════════════════════════════════════════════════════════
print("\n=== KEY METRICS SUMMARY ===")
print(f"Total patients:          {len(patients):,}")
print(f"Total admissions:        {len(admissions):,}")
print(f"Total IoT readings:      {len(vitals):,}")
print(f"Overall readmission rate:{df['readmitted_within_30d'].mean()*100:.1f}%")
print(f"Overall anomaly rate:    {vitals['anomaly_flag'].mean()*100:.1f}%")
print(f"ML ROC-AUC:              {auc:.3f}")
print(f"High-risk patients:      {(df['risk_category']=='High').sum():,} ({(df['risk_category']=='High').mean()*100:.1f}%)")
print(f"\nAll charts saved to: {OUT_DIR}")
