import matplotlib.pyplot as plt
print('==============1. plot==============')
x_values=[1,2,3,4,5]
y=[x**2 for x in x_values]
print(y)
fig,ax=plt.subplots()
ax.plot(x_values,y,linewidth=3)
plt.savefig('matplotlib_1_plot.png')
plt.show()
print('==============2. scatter==============')
plt.scatter(x_values,y,color='red',s=50)
plt.savefig('matplotlib_2_scatter.png')
plt.show()

plt.style.use('seaborn-v0_8')
plt.figure(figsize=(12,8))
plt.grid(True)
plt.plot(x_values,y,linewidth=3)
plt.scatter(x_values,y,color='red',s=50)
plt.scatter(3,14,s=50,c='green')
plt.scatter(4,19,s=50,c=[(0.8,0,0)])
plt.xlabel('x_values',fontsize=10)
plt.ylabel('y_values',fontsize=10)
plt.title('x-y ',fontsize=20) #标题栏
plt.tick_params(labelsize=14)  #刻度参数
plt.savefig('matplotlib_3_scatter.png')
plt.show()

print('==============3. step==============')
plt.step(x_values,y,linewidth=3)
plt.savefig('matplotlib_4_stepfig.png')
plt.show()

print('==============4. stem==============')
#棉棒图 stem,适合展示离散信号（如采样点），垂直线段从基线连到数据点
import numpy as np

n = np.arange(0, 20)
signal = np.sin(n * 0.5) * np.exp(-n / 10)   # 一个衰减振荡的离散信号

plt.figure(figsize=(10, 4))
markerline, stemlines, baseline = plt.stem(
    n, signal,
    linefmt='b-',        # 垂直线样式
    markerfmt='ro',      # 数据点样式（红色圆点）
    basefmt='k-',        # 基线样式（黑色实线）
    label='signal'
)
plt.xlabel('sample index (n)')
plt.ylabel('amplitude')
plt.title('Stem plot: discrete signal')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('matplotlib_5_stem.png')
plt.show()

print('==============5. fill_between=============')
#填充区域图 fill_between,适合展示预测区间、误差范围，或两条曲线之间的差值
x = np.linspace(0, 10, 100)
y = np.sin(x)
upper = y + 0.3          # 上界
lower = y - 0.3          # 下界

plt.figure(figsize=(10, 4))
plt.plot(x, y, 'b-', label='mean')
plt.fill_between(
    x, lower, upper,
    color='skyblue',
    alpha=0.4,           # 透明度，便于看到下方网格
    label='±0.3 interval'
)
plt.xlabel('x')
plt.ylabel('y')
plt.title('fill_between: confidence band')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('matplotlib_6_fill_between.png')
plt.show()

print('==============6. stackplot=============')
#堆叠面积图 stackplot,适合展示多个系列随时间累积的总量及各系列的贡献占比。
x = np.arange(1, 7)                 # 6 个时间点
series_a = np.array([3, 4, 5, 6, 5, 4])
series_b = np.array([2, 3, 4, 3, 4, 5])
series_c = np.array([1, 2, 2, 3, 3, 4])

plt.figure(figsize=(8, 5))
plt.stackplot(
    x,
    series_a, series_b, series_c,
    labels=['A', 'B', 'C'],
    colors=['#4C72B0', '#55A868', '#C44E52'],
    alpha=0.8
)
plt.xlabel('time')
plt.ylabel('cumulative value')
plt.title('stackplot: cumulative contributions')
plt.legend(loc='upper left')
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('matplotlib_7_stackplot.png')
plt.show()


print('==============7. bar=============')
#垂直柱状图 bar,适合类别数量不多、类别名称较短的情况
categories = ['Action', 'Comedy', 'Drama', 'Horror', 'Sci-Fi']
counts = [320, 280, 410, 150, 230]

plt.figure(figsize=(8, 5))
bars = plt.bar(
    categories, counts,
    color='steelblue',
    edgecolor='black',
    width=0.6            # 柱子宽度，默认 0.8
)
plt.xlabel('genre')
plt.ylabel('number of movies')
plt.title('bar: movie count by genre')
plt.grid(axis='y', linestyle='--', alpha=0.5)

# 在柱子顶部标注数值
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 5,
        f'{height}',
        ha='center', va='bottom', fontsize=9
    )

plt.tight_layout()
plt.savefig('matplotlib_8_bar.png')
plt.show()

print('==============8. barh=============')
#水平条形图 barh,适合类别名称较长（如电影名、国家名）或类别较多的情况，标签不会挤在一起

movies = [
    'The Shawshank Redemption',
    'The Godfather',
    'The Dark Knight',
    'Pulp Fiction',
    'Forrest Gump'
]
ratings = [9.3, 9.2, 9.0, 8.9, 8.8]

plt.figure(figsize=(9, 5))
bars = plt.barh(
    movies, ratings,
    color='coral',
    edgecolor='black',
    height=0.6           # 条带高度，对应 bar 的 width
)
plt.xlabel('rating')
plt.ylabel('movie')
plt.title('barh: top movies by rating')
plt.xlim(8.5, 9.5)       # 不从 0 开始，突出差异
plt.grid(axis='x', linestyle='--', alpha=0.5)

# 在条带末端标注数值
for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 0.02,
        bar.get_y() + bar.get_height() / 2,
        f'{width:.1f}',
        va='center', ha='left', fontsize=9
    )

plt.tight_layout()
plt.savefig('matplotlib_9_barh.png')
plt.show()

print('==============9. hist=============')
#直方图 hist,展示数值数据的频率分布，用分箱统计落入每个区间的数据个数

np.random.seed(42)
data = np.random.normal(loc=6.5, scale=1.2, size=1000)  # 模拟电影评分

plt.figure(figsize=(8, 5))
plt.hist(
    data,
    bins=30,              # 分箱数量
    color='steelblue',
    edgecolor='black',
    alpha=0.8
)
plt.xlabel('vote_average')
plt.ylabel('frequency')
plt.title('hist: distribution of movie ratings')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('matplotlib_10_hist.png')
plt.show()

print('==============10. boxplot=============')
#直方图 hist,展示数值数据的频率分布，用分箱统计落入每个区间的数据个数

np.random.seed(42)
data = [
    np.random.normal(6.5, 0.8, 200),   # 类型 A
    np.random.normal(5.8, 1.0, 200),   # 类型 B
    np.random.normal(7.0, 0.6, 200),   # 类型 C
]

plt.figure(figsize=(8, 5))
bp = plt.boxplot(
    data,
    tick_labels=['Type A', 'Type B', 'Type C'],
    patch_artist=True,              # 填充颜色
    showfliers=True,                # 显示异常值
    widths=0.5
)
colors = ['lightblue', 'lightgreen', 'lightcoral']
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)

plt.ylabel('vote_average')
plt.title('boxplot: rating distribution by type')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('matplotlib_11_boxplot.png')
plt.show()

print('==============10. boxplot(with values)=============')

np.random.seed(42)
data = [
    np.random.normal(6.5, 0.8, 200),  # Type A
    np.random.normal(5.8, 1.0, 200),  # Type B
    np.random.normal(7.0, 0.6, 200),  # Type C
]
labels = ['Type A', 'Type B', 'Type C']
plt.style.use('default')
plt.figure(figsize=(10, 6))  # 稍微加宽一点，给文字留空间

# 1. 绘制箱线图，注意隐藏默认的异常值(showfliers=False)，或者保留也行
bp = plt.boxplot(
    data,
    tick_labels=labels,  # 注意：新版 matplotlib 用 tick_labels
    patch_artist=True,
    showfliers=True,
    widths=0.5
)

# 设置填充色
colors = ['lightblue', 'lightgreen', 'lightcoral']
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)

# 2. 计算统计值并在图上标注
for i, group_data in enumerate(data):
    x_pos = i + 1  # 箱线图的 x 坐标从 1 开始

    # 计算各项统计值
    q1 = np.percentile(group_data, 25)
    median = np.median(group_data)
    q3 = np.percentile(group_data, 75)
    mean = np.mean(group_data)

    # 为了避免文字和线重叠，设置文字稍微偏右一点点
    text_x = x_pos + 0.28

    # 标注最大值(其实是上须线末端) 和 最小值(下须线末端)
    # bp['caps'] 包含了上须线和下须线末端横线的对象
    upper_whisker = bp['caps'][i * 2].get_ydata()[0]
    lower_whisker = bp['caps'][i * 2 + 1].get_ydata()[0]
    # 【核心修改】调整中位数和平均值的对齐方式 (va='bottom' 和 va='top')
    # 如果两者相差很小，就在垂直方向上错开
    if abs(mean - median) < 0.1:
        plt.text(text_x, median, f'50%: {median:.2f}', va='bottom', fontsize=8, color='blue', fontweight='bold')
        plt.text(text_x, mean, f'Avg: {mean:.2f}', va='top', fontsize=8, color='green')
    else:
        plt.text(text_x, median, f'50%: {median:.2f}', va='center', fontsize=8, color='blue', fontweight='bold')
        plt.text(text_x, mean, f'Avg: {mean:.2f}', va='center', fontsize=8, color='green')
    plt.text(text_x, upper_whisker, f'Max: {upper_whisker:.2f}', va='center', fontsize=8, color='black')
    plt.text(text_x, q3, f'75%: {q3:.2f}', va='center', fontsize=8, color='darkred')
    plt.text(text_x, q1, f'25%: {q1:.2f}', va='center', fontsize=8, color='darkred')
    plt.text(text_x, lower_whisker, f'Min: {lower_whisker:.2f}', va='center', fontsize=8, color='black')

    # (可选) 标出平均值，用绿色的三角形画在图上，并附上文字
    plt.scatter(x_pos, mean, marker='^', color='green', zorder=3)

plt.ylabel('vote_average')
plt.title('boxplot: rating distribution with values')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('matplotlib_11_boxplot_with_values.png')
plt.show()

print('==============11. violinplot=============')
#小提琴图 violinplot，在箱线图基础上叠加核密度估计，展示分布形状（如双峰、偏态）。

np.random.seed(42)
data = [
    np.random.normal(6.5, 0.8, 200),
    np.random.normal(5.8, 1.0, 200),
    np.concatenate([np.random.normal(4.5, 0.4, 100),
                    np.random.normal(7.5, 0.4, 100)]),  # 双峰分布
]

plt.figure(figsize=(8, 5))
vp = plt.violinplot(
    data,
    showmeans=True,        # 显示均值
    showmedians=True,      # 显示中位数
    showextrema=True,      # 显示极值
    widths=0.7
)
for body in vp['bodies']:
    body.set_facecolor('mediumpurple')
    body.set_alpha(0.6)

plt.xticks([1, 2, 3], ['Type A', 'Type B', 'Type C']) #替换 X 轴标签它默认的 X 轴刻度永远是数字 1, 2, 3...。因此，必须手动使用 plt.xticks() 将数字替换为你想要的文字标签
plt.ylabel('vote_average')
plt.title('violinplot: distribution shape by type')
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('matplotlib_12_violinplot.png')
plt.show()

print('==============12.errorbar=============')
#误差棒图 errorbar,在数据点上显示误差范围（标准差、置信区间、测量误差等）。

np.random.seed(42)
x = np.arange(1, 7)
y = np.array([5.2, 5.8, 6.1, 6.5, 6.9, 7.2])
yerr = np.array([0.3, 0.4, 0.35, 0.5, 0.45, 0.4])      # 对称误差
yerr_lower = np.array([0.2, 0.3, 0.25, 0.4, 0.3, 0.3])
yerr_upper = np.array([0.4, 0.5, 0.45, 0.6, 0.6, 0.5]) # 非对称误差

plt.figure(figsize=(8, 5))
plt.errorbar(
    x, y,
    yerr=[yerr_lower, yerr_upper],   # 非对称误差写成 [下, 上]
    fmt='o-',                        # 数据点+连线
    color='darkred',
    ecolor='gray',                   # 误差棒颜色
    capsize=5,                       # 误差棒端帽宽度
    capthick=1.5,
    label='mean ± error'
)

plt.xlabel('time')
plt.ylabel('score')
plt.title('errorbar: data points with error range')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('matplotlib_13_errorbar.png')
plt.show()



print('==============13.errorbar(with values)=============')
#误差棒图 errorbar,在数据点上显示误差范围（标准差、置信区间、测量误差等）。


np.random.seed(42)
x = np.arange(1, 7)
y = np.array([5.2, 5.8, 6.1, 6.5, 6.9, 7.2])
yerr = np.array([0.3, 0.4, 0.35, 0.5, 0.45, 0.4])      # 对称误差
yerr_lower = np.array([0.2, 0.3, 0.25, 0.4, 0.3, 0.3])
yerr_upper = np.array([0.4, 0.5, 0.45, 0.6, 0.6, 0.5]) # 非对称误差

plt.figure(figsize=(8, 5))
plt.errorbar(
    x, y,
    yerr=[yerr_lower, yerr_upper],   # 非对称误差写成 [下, 上]
    fmt='o-',                        # 数据点+连线
    color='darkred',
    ecolor='gray',                   # 误差棒颜色
    capsize=5,                       # 误差棒端帽宽度
    capthick=1.5,
    label='mean ± error'
)

# 【核心修改：计算并标注上下误差值】
for i in range(len(x)):
    # 1. 计算上横线和下横线的 Y 坐标
    upper_y = y[i] + yerr_upper[i]
    lower_y = y[i] - yerr_lower[i]

    # 2. 标注上横线的值（向右偏移一点点，垂直居中）
    plt.text(x[i] + 0.1, upper_y, f'+{yerr_upper[i]:.2f}',
             va='center', ha='left', fontsize=9, color='gray')

    # 3. 标注下横线的值（向右偏移一点点，垂直居中）
    plt.text(x[i] + 0.1, lower_y, f'-{yerr_lower[i]:.2f}',
             va='center', ha='left', fontsize=9, color='gray')

    # 4. （可选）把主数据点的值也标出来，避免混淆，放在点左侧
    plt.text(x[i] - 0.1, y[i], f'{y[i]:.1f}',
             va='center', ha='right', fontsize=10, color='darkred', fontweight='bold')

plt.xlabel('time')
plt.ylabel('score')
plt.title('errorbar: data points with error range and values')
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('matplotlib_14_errorbar_with_values.png')
plt.show()