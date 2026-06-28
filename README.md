# 🌾 全球作物产量数据分析报告 (1981–2016)

> Global Crop Yield Analysis Report · 基于 GDHy v1.2/v1.3 格点数据集

---

## 📋 项目概述

本项目对 **GDHy（Global Dataset of Historical Yield）** v1.2 / v1.3 版本的全球作物产量格点数据进行了系统性的统计分析，覆盖 **1981–2016 共 36 年**，涉及 **4 种主要粮食作物**：

| 作物 | 英文 | 子分类 |
|------|------|--------|
| 🌽 玉米 | Maize | 总体 / 主季 / 副季 |
| 🍚 水稻 | Rice | 总体 / 主季 / 副季 |
| 🌾 小麦 | Wheat | 总体 / 春小麦 / 冬小麦 |
| 🫘 大豆 | Soybean | 总体 |

数据分辨率：**0.5° × 0.5°** 全球格点（经度 720 × 纬度 360）

---

## 📁 文件结构

```
├── gdhy_v1.2_v1.3_20190128/           # 原始 NetCDF4 数据（360+ 个 .nc4 文件）
│   ├── maize/                          # 玉米总产量
│   ├── maize_major/                    # 玉米主季
│   ├── maize_second/                   # 玉米副季
│   ├── rice/                           # 水稻总产量
│   ├── rice_major/                     # 水稻主季（早稻）
│   ├── rice_second/                    # 水稻副季（晚稻）
│   ├── wheat/                          # 小麦总产量
│   ├── wheat_spring/                   # 春小麦
│   ├── wheat_winter/                   # 冬小麦
│   └── soybean/                        # 大豆
├── output/                             # 分析输出
│   ├── crop_analysis_report.html       # 📄 HTML 交互式报告
│   ├── fig1_yield_trend.png            # 1981-2016 产量趋势图
│   ├── fig2_yield_distribution.png     # 产量分布箱线图
│   ├── fig3_season_comparison.png      # 主季/副季对比图
│   ├── fig4_latitude_comparison.png    # 纬度带对比图
│   ├── fig5_growth_rate.png            # 年增长率波动图
│   ├── fig6_decade_comparison.png      # 年代际平均产量对比
│   ├── fig7_spatial_map.png            # 2016 年产量空间分布
│   └── fig8_heatmap.png                # 产量时间序列热力图
├── all_yield_stats.csv                 # 📑 统计分析原始数据
├── generate_charts.py                  # 🔧 Python 图表生成脚本
├── .gitignore
└── README.md                           # 📖 本说明文档
```

---

## 🔍 分析内容

本报告按以下 **7 个维度** 展开分析：

### 1. 📋 数据清洗诊断
- 缺失值定位：海洋/非农业区天然 NaN，非数据缺失
- 极端异常值检测：Tukey's IQR × 3 方法，异常率 < **0.5%**
- 数据质量评估：四种作物均为 **优良** 等级

### 2. 📊 维度拆解
- **作物类型对比**：水稻 (4.25 t/ha) > 玉米 (3.71) > 小麦 (3.50) > 大豆 (2.12)
- **主/副季对比**：玉米主副季差异最大（+1.84 t/ha），水稻副季反超主季
- **纬度带对比**：中纬度（30-60°）产量显著高于低纬度，玉米差值高达 **3.74 t/ha**
- **春/冬小麦对比**：春小麦 (3.74) 略高于冬小麦 (3.33)

### 3. 📈 趋势对比
- 四种作物均呈 **极显著上升趋势** (p < 0.001)
- 小麦总增长率最高 **+155.8%**，大豆最低 **+69.1%**
- 玉米呈现 **加速增长** 态势，2010 年代增速仍达 21.2%

### 4. 🔍 归因分析
- 品种改良与绿色革命
- 化肥与农化投入增加
- CO₂ 施肥效应
- 极端气候与 ENSO 影响

### 5. ⚠️ 风险 & 机会
- **高风险**：气候变暖加速、低纬度产量天花板
- **中风险**：大豆增长乏力、副季玉米效益差
- **高机会**：低纬度品种改良、水稻副季优势利用

### 6. 📌 量化结论
36 年关键指标汇总表，四维排名（产量水平 / 增长速率 / 生产稳定性 / 纬度经济性）

### 7. 🎯 行动方案
5 条可直接执行的业务优化建议

---

## 🛠️ 如何复现

### 环境要求
```bash
pip install xarray netCDF4 pandas numpy matplotlib scipy
```

### 重新生成报告

**1. 提取统计数据：**
```python
python -c "
import xarray as xr, numpy as np, pandas as pd, os
# 遍历所有 .nc4 文件，提取逐年产量均值
# 详见 generate_charts.py 中的数据处理逻辑
"
```

**2. 生成图表：**
```bash
python generate_charts.py
```

> 图表输出到 `output/` 目录，数据保存为 `all_yield_stats.csv`

**3. 查看报告：**
直接在浏览器打开 `output/crop_analysis_report.html`

---

## 📚 数据来源

- **数据集**：GDHy (Global Dataset of Historical Yield) v1.2 & v1.3
- **时间范围**：1981–2016
- **空间分辨率**：0.5° × 0.5°
- **覆盖作物**：玉米、水稻、小麦、大豆
- **参考文献**：Iizumi, T., et al. (2014). Historical changes in global yields: major cereal and cereal crops. *Scientific Data*.

---

## 📝 许可

本仓库中的分析报告和代码采用 **MIT License**。原始 GDHy 数据的使用请遵循其原始许可协议。

---

*报告生成日期：2026 年 6 月 28 日*
