# 三维自由软网的共同读数与复算

物理硬自旋和辅助高斯各占同一边长 \(L=R\) 的立方，所有面自由，原自旋边取 \(\beta_*=0.221654626\)。在 \(u=(i+\tfrac12)/L\) 上用 \(w_i=b(8u_x-1)b(5(u_y-\tfrac12))b(5(u_z-\tfrac12))\)，其中 \(b(t)=\exp(1-1/(1-t^2))\) 于 \(|t|<1\)，其余为零。在每盒自己的原零场测度中校准 \(V=E(w\cdot\sigma)^2,\ a=w/\sqrt V,\ X_i=a_i\sigma_i,\ Y=\sum_i X_i,\ \pi_i=w_iE[\sigma_i(w\cdot\sigma)]/V\)。两种裸质量都是预置量。每种分别从真实局域联合平衡中测同一 \(\Pr(S_{\rm flat}\le1)\)，将条件高斯读数积分以减少抽样误差。[刚度与平质量](tilted-local-stiffness.md) · [磁腿质量](tilted-local-mass-match.md) · [主报告](../output/tilted-cube-probe.md)

设 \(\mathcal L\) 为原无权自由近邻 Laplace 矩阵，\(K=k/L\)，\(B_q=K\mathcal L+\operatorname{diag}q\)，\(q=\mathbf1/N\) 或 \(\pi\)。共同的普通中心化向量是 \(X_f=X-(Y/N)\mathbf1\)。写 \(d_f=X_f^TB_f^{-1}X_f=X^TC_fX\)，其中 \(C_f=B_f^{-1}-\mathbf1\mathbf1^T\)。两台对同一构形都使用
\[
 S_{\rm flat}=\frac{X_f^TH}{\sqrt{d_f}}.
\]
在实际装置 \(q\) 中，给原自旋后的全场为 \(N(B_q^{-1}X,B_q^{-1})\)，原自旋边际相对于零场的权重为 \(\exp(X^TB_q^{-1}X/2)\)。平质量的条件均值和方差为 \(\sqrt{d_f},1\)。磁腿质量的相应值为 \(X_f^TB_\pi^{-1}X/\sqrt{d_f}\)、\(X_f^TB_\pi^{-1}X_f/d_f\)。二者均用各自的真实、已归一原自旋边际平均。[计算程序](tilted-cube-probe.py)

只需在支持集上存矩阵。令 \(G\) 为 \((K\mathcal L)^+\) 在源支撑的限制，\(E=\operatorname{diag}\pi-\pi\pi^T\)，\(A=(I+GE)^{-1}G\)。在加倍的周期盒上对 Green 核做八个格心反射并移去常数模式得到 \(G,C_f\)。磁腿质量时令 \(r=X-\pi Y\)，则 \(2D_\pi=r^TAr,\ \mathbb E(S_{\rm flat}\mid X)=X^TAr/\sqrt{d_f},\ \operatorname{Var}(S_{\rm flat}\mid X)=X^TAX/d_f\)。两台各记录 \(\log(Z_q/Z_\nu)\)，\(Z_\nu=E_\mu e^{Y^2/2}\)，所有配分量均相对各自的裸高斯配分因子。每盒与每刚度的核文件保存支持坐标、\(w,a,\pi,V,C_f,A\)，其中 \(A\) 的数组名为 \(\texttt{H}\)。在 \(4^3\) 与完整致密逆矩阵检查，公共条件均值和方差的最大绝对差约 \(1.2\times10^{-14}\)。[独立验算](tilted-cube-probe-check.py) · [数值误差](../output/tilted-cube-probe.check.json)

32 个独立 CFTP 起点校准原磁腿、方差与 Binder。另 64 个独立起点采评估自旋，每四次 Swendsen–Wang 留一帧，并将六个侧窗方向放在同一组。按所有评估帧自归一重权，整组删一给评估误差。校准部分同时传播 \(V,\pi\) 的删组变化，用 \(\delta B_\pi^{-1}=-B_\pi^{-1}(\operatorname{diag}\delta\pi)B_\pi^{-1}\) 和归一化磁源的导数计算主概率的一阶灵敏度。两类独立误差平方相加。配对差在两台使用相同评估和校准删组，保留相关误差。子样本另作三种校准二等分以核对曲率。次要读数的 \(\texttt{eval_se}\) 栏只含评估误差。[自旋数据字典](tilted-cube-probe-spin.md) · [归一化与评估统计](../output/tilted-cube-probe.summary.csv) · [实际校准非线性](../output/tilted-cube-probe.calibration-check.csv)

在单元根目录，已有自旋归档时用下列命令复算。运行采样程序和确定性小立方枚举的说明分别随其原始文件给出。[原始平衡采样](tilted-cube-probe-spin.md) · [小立方区间计算](tilted-cube-probe-exact.md)

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
uv run --script work/tilted-cube-probe.py
uv run --script work/tilted-cube-probe-check.py
uv run --script work/tilted-cube-probe-cross.py
uv run --script work/tilted-cube-probe-direct.py report
~~~

独立目标抽样将积分场后的额外铁磁边用 Poisson 叠加加入原边，从单调 CFTP 两极的合流构形运行 Swendsen–Wang。每条完整链的组记录、初态合流深度、种子与冻结核指纹均在归档中。[实际目标采样器](tilted-cube-probe-direct.cpp) · [定向报告驱动](tilted-cube-probe-direct.py) · [逐链数据](../output/tilted-cube-probe-direct.chains.csv)
