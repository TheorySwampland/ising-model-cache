# 有限条盒双磁窗传输复算

在 \(W\times W\times4W\) 的零场自由盒取 \(R=W/2\)。基盒内用 \(x_\nu=(i_\nu-(L_\nu-1)/2)/R\)，两磁窗为同一三坐标乘积在 \(z=\pm K/2\) 的平移，\(K=4\)。桥在基盒上为一。带外层的几何把三列源都在外层置零，同时保留全部外层自旋和原最近邻。变窗距的条盒取 \(R=2,\ (L_x,L_y,L_z)=(4,4,2(K+4))\)。单点及整层对照的坐标、边界和对称性逐例列在几何表中。全部物理转移使用 \(\beta=221654626/10^9\)。[几何](../output/ghost-noise-window-probe.geometry.csv) · [逐站三列原始源权](../output/ghost-noise-window-probe.profiles.csv.gz) · [主报告](../output/ghost-noise-window-probe.md)

宽度至四的转移保留每层全部自旋，并在前、后各方向传递 \(A,B,H\) 的至三次多项式。对三种源先以正自旋占位数加权，各中间系数非负，末端用反号对称读出 \(\mathbb E\sigma_i X\) 和 \(\mathbb E\sigma_i X^3\)。全部源组合共享逐根张量。独立地在 \(2\times2\times3\) 的 4096 个完整构形上求和，根一次及三次矩最大绝对差分别约 \(1.6\times10^{-14}\) 和 \(7.1\times10^{-13}\)。在解析 \(\beta=0\) 对照中，\(g_i=w_i,\ c_i=1-w_i^2/\sum_j w_j^2\)。反射交换两窗并统一缩放源强，归一能量的最大差为 \(1.3\times10^{-14}\)。[转移核](ghost-noise-window-probe.cpp) · [逐根张量](../output/ghost-noise-window-probe.tensor.csv.gz) · [256 个源与对照](../output/ghost-noise-window-probe.exact.csv) · [核验](../output/ghost-noise-window-probe.checks.json)

确定性证书另用单源至三次的正系数传输，以硬件向下、向上舍入分别计算。编译禁用乘加收缩，启动时检查舍入模式。\(e^{-2\beta}\) 及实际采样的源权两端扩展 32 个浮点单位，并用 Arb 包含性检查覆盖理想输入。沿两个方向的配分函数和正负根占位和以十六进制浮点传出。Arb 再还原带符号的根、方差及各边的能量区间。证书有 37 行。最大宽度五的计算另以截面二面体群和全局翻号压缩带符号单源转移。其每层覆盖 \(33\,554\,432\) 个状态，在宽度四与前一程序比对，双窗的 \(g_i,h_i\) 最大差为 \(1.8\times10^{-15},5.3\times10^{-12}\)。宽度五数值使用双精度。[向外舍入传输](ghost-noise-window-probe-certified.cpp) · [证书生成](ghost-noise-window-probe-certify.py) · [宽截面传输](ghost-noise-window-probe-wide.cpp) · [宽截面逐根矩](../output/ghost-noise-window-probe.wide-marked.csv.gz)

在单元目录执行下列命令。图使用同时封存的自由立方、周期立方和电阻结果。三者各自的启动参数和分组档案见对应说明。[自由盒复算](../output/ghost-noise-window-probe-free.md) · [周期盒复算](../output/ghost-noise-window-probe-mc.md) · [电阻界复算](ghost-noise-window-probe-flow.md)

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
c++ -O3 -ffp-contract=off -std=c++20 work/ghost-noise-window-probe.cpp -o /tmp/ghost-noise-window-probe
c++ -O3 -ffp-contract=off -std=c++20 work/ghost-noise-window-probe-wide.cpp -o /tmp/ghost-noise-window-probe-wide
c++ -O3 -frounding-math -ffp-contract=off -std=c++20 work/ghost-noise-window-probe-certified.cpp -o /tmp/ghost-noise-window-probe-certified
uv run --script work/ghost-noise-window-probe-run.py
uv run --script work/ghost-noise-window-probe-analysis.py
uv run --script work/ghost-noise-window-probe-wide.py
uv run --script work/ghost-noise-window-probe-wide-summary.py
uv run --script work/ghost-noise-window-probe-certify.py
uv run --script work/ghost-noise-window-probe-seal.py
~~~
