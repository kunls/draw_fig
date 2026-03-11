import matplotlib
matplotlib.use('Agg')  # 使用非交互式后端
import matplotlib.pyplot as plt
import numpy as np

# Use default font settings for English
pass

# 数据
data = {
    'USA': [371.1, 364.3, 347.8, 352.1, 382.9, 348.8],
    'China': [259.1, 257.3, 260.8, 265.8, 272.6, 277.2],
    'Brazil': [82.0, 101.0, 101.0, 108.4, 116, 133],
    'EU': [62.0, 64.2, 65.0, 67.2, 71.4, 52.9],
    'The world': [1080.3, 1122.2, 1111.5, 1145.4, 1218.7, 1150.7]
}

# 年份标签
years = ['2017/2018', '2018/2019', '2019/2020', '2020/2021', '2021/2022', '2022/2023']
x_positions = np.arange(len(years))

# 创建图表
plt.figure(figsize=(6, 6))

# 为每个地区绘制折线
colors = plt.cm.tab10(np.linspace(0, 1, len(data)))
for i, (region, values) in enumerate(data.items()):
    plt.plot(x_positions, values, marker='o', linewidth=2, markersize=6, 
             label=region, color=colors[i])

# Set chart properties
plt.xlabel('Year', fontsize=16, fontweight='bold')
plt.ylabel('Yield (tons/hectare)', fontsize=16, fontweight='bold')
plt.title('Grain Yield Trends by Country', fontsize=18, fontweight='bold', pad=20)
plt.xticks(x_positions, years, rotation=45, ha='right')
plt.grid(True, alpha=0.3, linestyle='--')
plt.legend(loc='best', fontsize=13, framealpha=0.9)

# 调整布局
plt.tight_layout()

# Save the figure
import os
output_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grain_yield_chart.png')
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"Chart saved as '{output_file}'")

# Close the figure to free memory
plt.close()

