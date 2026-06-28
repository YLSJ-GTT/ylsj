import xarray as xr
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os, warnings
warnings.filterwarnings('ignore')
from scipy import stats

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

base = r'C:\Users\gttyl\Downloads\gdhy_data'
out_dir = os.path.join(base, 'output')
os.makedirs(out_dir, exist_ok=True)

df = pd.read_csv(os.path.join(base, 'all_yield_stats.csv'))
years = list(range(1981, 2017))

colors = {'maize': '#E69F00', 'rice': '#56B4E9', 'wheat': '#009E73', 'soybean': '#CC79A7'}
crop_names = {'maize': 'Corn', 'rice': 'Rice', 'wheat': 'Wheat', 'soybean': 'Soybean'}
crop_names_cn = {'maize': '玉米', 'rice': '水稻', 'wheat': '小麦', 'soybean': '大豆'}

# ====== Fig 1: Global Yield Trend ======
fig, ax = plt.subplots(figsize=(14, 7))
for crop in ['maize', 'rice', 'wheat', 'soybean']:
    sub = df[(df['crop_group'] == crop) & (df['sub_category'] == crop)].sort_values('year')
    ax.plot(sub['year'], sub['mean_yield'], color=colors[crop], linewidth=2.5,
            label=f"{crop_names_cn[crop]} ({crop_names[crop]})")
    slope, intercept, _, _, _ = stats.linregress(sub['year'], sub['mean_yield'])
    trend = slope * sub['year'] + intercept
    ax.plot(sub['year'], trend, color=colors[crop], linewidth=1.0, linestyle='--', alpha=0.5)

ax.set_xlabel('Year', fontsize=13)
ax.set_ylabel('Global Average Yield (tons/hectare)', fontsize=13)
ax.set_title('Global Crop Yields Trend (1981-2016)', fontsize=16, fontweight='bold')
ax.legend(fontsize=11, loc='upper left')
ax.grid(True, alpha=0.3)
ax.set_xlim(1980, 2017)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig1_yield_trend.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 1 done")

# ====== Fig 2: Box Plot Distribution ======
fig, ax = plt.subplots(figsize=(12, 6))
box_data = []
labels = []
for crop in ['maize', 'rice', 'wheat', 'soybean']:
    box_data.append(df[(df['crop_group'] == crop) & (df['sub_category'] == crop)]['mean_yield'].values)
    labels.append(f"{crop_names_cn[crop]}\n({crop_names[crop]})")
bp = ax.boxplot(box_data, labels=labels, patch_artist=True, widths=0.5)
for patch, color in zip(bp['boxes'], [colors[c] for c in ['maize', 'rice', 'wheat', 'soybean']]):
    patch.set_facecolor(color)
    patch.set_alpha(0.6)
ax.set_ylabel('Yield (tons/hectare)', fontsize=13)
ax.set_title('Yield Distribution by Crop Type (1981-2016)', fontsize=15, fontweight='bold')
ax.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig2_yield_distribution.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 2 done")

# ====== Fig 3: Seasonal Comparison ======
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
for idx, crop in enumerate(['maize', 'rice', 'wheat']):
    ax = axes[idx]
    overall = df[df['sub_category'] == crop].sort_values('year')
    ax.plot(overall['year'], overall['mean_yield'], color=colors[crop], linewidth=2, label='Overall', linestyle='-')

    if crop == 'wheat':
        spring = df[df['sub_category'] == 'wheat_spring'].sort_values('year')
        winter = df[df['sub_category'] == 'wheat_winter'].sort_values('year')
        ax.plot(spring['year'], spring['mean_yield'], color='#D55E00', linewidth=1.5, label='Spring', linestyle='--')
        ax.plot(winter['year'], winter['mean_yield'], color='#0072B2', linewidth=1.5, label='Winter', linestyle=':')
    else:
        major = df[df['sub_category'] == f'{crop}_major'].sort_values('year')
        second = df[df['sub_category'] == f'{crop}_second'].sort_values('year')
        ax.plot(major['year'], major['mean_yield'], color=colors[crop], linewidth=1.5, label='Major Season', linestyle='--')
        ax.plot(second['year'], second['mean_yield'], color=colors[crop], linewidth=1.5, label='Second Season', linestyle=':')

    ax.set_title(f'{crop_names_cn[crop]} ({crop_names[crop]})', fontsize=13, fontweight='bold')
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(1980, 2017)
    ax.set_ylabel('Yield (t/ha)', fontsize=11)

plt.suptitle('Seasonal Yield Comparison (1981-2016)', fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig3_season_comparison.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 3 done")

# ====== Fig 4: Latitude Band Comparison ======
crop_dirs_simple = {'maize': 'maize', 'rice': 'rice', 'wheat': 'wheat', 'soybean': 'soybean'}
lat_data = {}
for crop in ['maize', 'rice', 'wheat', 'soybean']:
    d = crop_dirs_simple[crop]
    low_vals = []
    mid_vals = []
    for y in years:
        f = os.path.join(base, d, 'yield_{}.nc4'.format(y))
        ds = xr.open_dataset(f, engine='netcdf4')
        var = ds['var'].values
        lats = ds['lat'].values
        for i, lat in enumerate(lats):
            if abs(lat) < 30:
                low_vals.extend(var[i, ~np.isnan(var[i])])
            elif abs(lat) < 60:
                mid_vals.extend(var[i, ~np.isnan(var[i])])
    lat_data[crop] = {
        'Low Latitude (0-30\xb0)': np.mean(low_vals) if low_vals else 0,
        'Mid Latitude (30-60\xb0)': np.mean(mid_vals) if mid_vals else 0
    }

fig, ax = plt.subplots(figsize=(12, 6))
lat_bands_list = ['Low Latitude (0-30\xb0)', 'Mid Latitude (30-60\xb0)']
band_colors = ['#F0E442', '#0072B2']
x = np.arange(len(crop_names))
width = 0.35

for i, band in enumerate(lat_bands_list):
    vals = [lat_data[c][band] for c in ['maize', 'rice', 'wheat', 'soybean']]
    offset = (i - 0.5) * width
    bars = ax.bar(x + offset, vals, width, label=band.split('(')[0].strip(), color=band_colors[i], alpha=0.8)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                '{:.2f}'.format(v), ha='center', va='bottom', fontsize=9)

ax.set_xticks(x)
ax.set_xticklabels(['{}\n({})'.format(crop_names_cn[c], crop_names[c]) for c in ['maize', 'rice', 'wheat', 'soybean']], fontsize=11)
ax.set_ylabel('Average Yield (tons/hectare)', fontsize=13)
ax.set_title('Yield Comparison by Latitude Zone', fontsize=15, fontweight='bold')
ax.legend(fontsize=11)
ax.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig4_latitude_comparison.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 4 done")

# ====== Fig 5: Growth Rate ======
fig, ax = plt.subplots(figsize=(14, 5))
for crop in ['maize', 'rice', 'wheat', 'soybean']:
    sub = df[(df['crop_group'] == crop) & (df['sub_category'] == crop)].sort_values('year')
    growth = sub['mean_yield'].pct_change() * 100
    growth_vals = growth.iloc[1:].values
    ax.plot(years[1:], growth_vals, color=colors[crop], linewidth=1.5, alpha=0.4, label='{} (YoY)'.format(crop_names[crop]))
    ma = pd.Series(growth_vals).rolling(window=5, center=True).mean()
    ax.plot(years[1:], ma, color=colors[crop], linewidth=2.5,
            label='{} (5yr MA)'.format(crop_names[crop]))

ax.axhline(y=0, color='gray', linestyle='-', alpha=0.5)
ax.set_xlabel('Year', fontsize=13)
ax.set_ylabel('Growth Rate (%)', fontsize=13)
ax.set_title('Annual Yield Growth Rate (1982-2016)', fontsize=15, fontweight='bold')
ax.legend(fontsize=10, ncol=2)
ax.grid(True, alpha=0.3)
ax.set_xlim(1981, 2017)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig5_growth_rate.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 5 done")

# ====== Fig 6: Decade Comparison ======
fig, ax = plt.subplots(figsize=(12, 6))
decades = [(1981, 1990), (1991, 2000), (2001, 2010), (2011, 2016)]
decade_labels = ['1981-1990', '1991-2000', '2001-2010', '2011-2016']
x = np.arange(len(decade_labels))
width = 0.2

for i, crop in enumerate(['maize', 'rice', 'wheat', 'soybean']):
    decade_means = []
    for d_start, d_end in decades:
        sub = df[(df['crop_group'] == crop) & (df['sub_category'] == crop) & (df['year'] >= d_start) & (df['year'] <= d_end)]
        decade_means.append(sub['mean_yield'].mean())
    offset = (i - 1.5) * width
    bars = ax.bar(x + offset, decade_means, width, label=crop_names_cn[crop], color=colors[crop], alpha=0.85)
    for bar, v in zip(bars, decade_means):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                '{:.2f}'.format(v), ha='center', va='bottom', fontsize=7.5)

ax.set_xticks(x)
ax.set_xticklabels(decade_labels, fontsize=12)
ax.set_ylabel('Average Yield (tons/hectare)', fontsize=13)
ax.set_title('Decadal Average Yield Comparison', fontsize=15, fontweight='bold')
ax.legend(fontsize=11)
ax.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig6_decade_comparison.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 6 done")

# ====== Fig 7: Spatial Yield Map (2016 example) ======
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
crops_list = ['maize', 'rice', 'wheat', 'soybean']
for idx, crop in enumerate(crops_list):
    ax = axes[idx // 2, idx % 2]
    d = crop_dirs_simple[crop]
    f = os.path.join(base, d, 'yield_2016.nc4')
    ds = xr.open_dataset(f, engine='netcdf4')
    var = ds['var'].values
    lats = ds['lat'].values
    lons = ds['lon'].values

    # Mask non-ag areas
    masked = np.ma.masked_invalid(var)
    im = ax.pcolormesh(lons, lats, masked, cmap='YlOrRd', shading='auto', vmin=0, vmax=12)
    ax.set_title('{} ({}) - 2016'.format(crop_names_cn[crop], crop_names[crop]), fontsize=13, fontweight='bold')
    ax.set_xlabel('Longitude')
    ax.set_ylabel('Latitude')
    plt.colorbar(im, ax=ax, label='Yield (t/ha)', shrink=0.8)

plt.suptitle('Global Crop Yield Spatial Distribution (2016)', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig7_spatial_map.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 7 done")

# ====== Fig 8: Crop Comparison Heatmap ======
fig, ax = plt.subplots(figsize=(14, 4))
comparison_data = []
for crop in ['maize', 'rice', 'wheat', 'soybean']:
    sub = df[(df['crop_group'] == crop) & (df['sub_category'] == crop)].sort_values('year')
    comparison_data.append(sub['mean_yield'].values)

comparison_data = np.array(comparison_data)
im = ax.imshow(comparison_data, aspect='auto', cmap='YlGn', vmin=0, vmax=6)
ax.set_yticks(range(4))
ax.set_yticklabels(['{}\n({})'.format(crop_names_cn[c], crop_names[c]) for c in ['maize', 'rice', 'wheat', 'soybean']], fontsize=11)
ax.set_xticks(range(0, 36, 5))
ax.set_xticklabels([str(1981 + i) for i in range(0, 36, 5)])
ax.set_xlabel('Year', fontsize=13)
ax.set_title('Heatmap: Crop Yields Over Time (1981-2016)', fontsize=15, fontweight='bold')
plt.colorbar(im, ax=ax, label='Yield (t/ha)', shrink=0.8)
plt.tight_layout()
plt.savefig(os.path.join(out_dir, 'fig8_heatmap.png'), dpi=200, bbox_inches='tight')
plt.close()
print("Fig 8 done")

print("\nAll charts generated successfully!")
