# 由真实硬自旋驱动的近似保方差消元

取边长 \(L\) 的零场、自由边界最近邻三维立方盒，物理耦合 \(J=0.221654626\)。令 \(N=L^3,\ M=\sum_xq_x,\ \chi_0=E M^2/N\)。以 \(M/\sqrt{N\chi_0}\) 为统一磁源。主试验从一角出发，沿全部原站生成 Hamilton 链。每份前景先取一张完整平衡自旋现场，报告在此现场上操作。[实测结果](../output/forest-policy-probe.md)

## 保铁磁的两键报告

在中心 \(i\) 取两条正边 \(ij,ik\)，记 \(X=q_iq_j,Z=q_iq_k\)。用只依赖已见历史的 \(c,c'>0,\ c+c'=1\) 构造 \(S=cX-c'Z\)。保留 \(ij\)、消去 \(ik\) 的支可用以下三个正数表示。

\[
 D=\tfrac12\operatorname{asinh}\!\left(\frac{c}{c'}\sinh(2J_{ik})\right),\qquad
 \gamma=\operatorname{arctanh}(\tanh D\,\tanh J_{ik}),\qquad
 t_+=\tanh(D+J_{ik}).
\]

幸存边加 \(D\)，去掉中心至 \(k\) 的边，在 \(jk\) 加 \(\gamma\)。另一支互换 \(j,k\) 与 \(c,c'\)，所得 \(t\) 的绝对值记为 \(u=-t_->0\)。给真实硬自旋，正支概率为 \(u(1+t_+S)/(t_++u)\)，负支概率为 \(t_+(1-uS)/(t_++u)\)。两支之和逐自旋为一。确实，将改动的 Boltzmann 因子写为 \(e^{DX-J_{ik}Z+\gamma XZ}\)，三双曲正切满足上述串联关系，\(XZ\) 系数为零，\(X,Z\) 系数的绝对比为 \(\sinh(2D)/\sinh(2J_{ik})=c/c'\)。故正支似然严格正比于 \(1+t_+S\)。逐次 Bayes 后，给全记录的原联合律就是末链律，适用于每个预定局域近似。[报告、后验与链构造](rotor-forest-step.md) · [串联恒等式](rotor-forest-geometry.md)

当前中心每次比较其正入边中强度最小的两条，按对数强度、再按格点编号打破平手。只余一邻后冻结该边并从其余活动域移去当前点，再以该邻为中心。若旧头的折叠源为 \(b\)，新头恰取 \(1+\tanh(J_{\rm frozen})b\)，其余活动点源仍为一。已冻结链在给新头后的条件磁方差是常数，故该折叠对后续活动边的二阶磁响应准确。折叠只用于选择报告系数，终端磁矩按全部原站及其原权计算。每条结构正边都保留至代数更新将其消去，即使其浮点传递率极小。运行逐份检查余图能冻结成经过全部 \(N\) 点的链。[稀疏活动图及对数边实现](forest-policy-probe.cpp)

## 四种局域选择

等分规则取 \(c=c'=1/2\)。其余规则估计每条候选边 \(e=ij\) 的正热响应

\[
 \widehat T_{ij}=(1-\theta_{ij}^2)F_{i\mid j}F_{j\mid i},\qquad \theta_{ij}=\tanh J_{ij}.
\]

取 \(c/c'=\widehat T_{ik}/\widehat T_{ij}\)，按事先约定将赔率夹在 \([1/31,31]\)。在真树上，去掉待测边后两侧到各自端点的全源传递和给同一乘积，略去的公共因子为二。对一般活动图，本次只作有限邻域的估计。

* 一步规则取删除另一端点后的当前邻边传递和，加上本点折叠磁权。
* 两步规则另加所有长二的自避路径，仍不得经过被排除的另一端点。两端的路径和、当前边强度和折叠磁权在每份报告后刷新。
* 四步补充在每次抵达新头时，为仍与头相邻的各点计算删头图的四步自避路径和 \(H_j\)。只在这个响应估计中略过累计传递低于 0.002 的路径。活动图的全部正边继续参加原报告。一次报告对同头的幸存外点使用 \(H'_j=\min\{n_{\rm remaining},H_j+(\theta'_{jk}-\theta_{jk})H_k\}\)，对头使用 \(F_{i\mid j}=b_i+\sum_{k\ne j}\theta_{ik}H_k\)。换头时重建全部四步和。为减少配对误差，四步规则在主试验预定子样本的相同现场和报告币上评估。先按主试验的实测耗时锁定 5³ 至 21³ 的补充样本，再按 21³ 补充步耗及两只最大盒的实际主样本步耗决定 25³ 的额外数目。[补充几何与盲耗时设计](forest-policy-probe-deep.py)

正关系 \(J_{ik}>0\) 和报告结构都由对数强度单独存储。微小填边用 \(\log\tanh D+\log\tanh J_{ik}\) 表示其传递，较强边用 \(\tfrac12[\log\cosh(D+J_{ik})-\log\cosh(D-J_{ik})]\) 避免反双曲正切在一处失精。极小的报告概率在对数域从两支分别算，在均匀随机字全零时继续读取下一字。64 位伪随机数及浮点运算给实际数值精度。强度对数达到 −10000、小概率接近零和强钉住情形均另以高精度检查。[局部数值核验](../output/forest-policy-probe.kernel-check.csv)

## 如何测原 Binder 与磁跨越

给一份已终止的链，写 \(v_L=E_LM^2/N,\ q_L=E_LM^4/N^2,\ D_L=3v_L^2-q_L\)。沿链递推带符号的一、三阶前缀矩，以及偶的二、四阶前缀矩。若下一站权为 \(a\)，前边传递为 \(r\)，前缀量 \(m_1,m_2,m_3,m_4\) 依次变为

\[
 a+rm_1,\quad a^2+2ar m_1+m_2,\quad
 a^3+3a^2r m_1+3am_2+rm_3,\quad
 a^4+4a^3r m_1+6a^2m_2+4ar m_3+m_4.
\]

主源全为一。真实后验恒等式为

\[
 E v_L=\chi_0,\qquad
 d_\mu=3-\frac{E M^4}{N^2\chi_0^2}
 =\frac{E D_L-3 E(v_L-\chi_0)^2}{\chi_0^2}.
\]

这份方差还直接测量局域策略的累积响应误差。令 \(T_{e,t}=\operatorname{Cov}_{\mu_t}(M^2/N,X_e)\)，\(v_t=E[M^2/N\mid\mathcal F_t]\)。本步令 \(\lambda_t=E[(t_z/(1+t_z\mu_t S))^2\mid\mathcal F_t]\)。真实报告给 \(v_{t+1}-v_t=\frac{t_z}{1+t_z\mu_t S}\,(cT_{e,t}-c'T_{f,t})\)。于是 \(\operatorname{Var}v_L=E\sum_t\lambda_t(cT_{e,t}-c'T_{f,t})^2\)。终端分支对该正和提供观测，计算本身无须恢复各步真热导。[真实报告的一步响应](rotor-forest-response.md)

实测分别保留独立 \(\chi_0\) 周围的均方偏差，以及叶均值周围的无偏样本方差。后者乘三可检查在每条链自行除以其方差时损失了多少信息。独立参考归一用于三种主规则。另给一份共同的高精度经验归一，以匹配现场的两步叶方差均值估 \(\chi_0\)，其与各个叶矩的协方差通过配对删一贯穿计算。这个额外归一的两步叶均值由定义为一。[方差修正与独立参考误差](forest-policy-probe-summary.py)

沿原 \(z\) 轴取两侧各四分之一的体积为磁窗。在截到体素的面按实际体积分数给最后一层赋权 \(u_i=\min(1,(L/4-z_i)_+)\)，另端取镜像 \(w_i\)。两窗的总权各为 \(N/4\)，所有盒沿用同一比例。在链中用 \(g_{ij}=\prod_{i\to j}\theta_e\) 算 \(C_L=u^{\mathsf T}G_Lw/N\)，并算只保留热距 \(-\log g_{ij}\le1\) 的部分。删去中性站后，每次异色改变计一。其两端传递平方之和 \(K_{\rm tr}=\sum g_j^2\) 是在两张独立的链 FK 图上同时开通这些改变段的条件期望。此计数按正支撑定义，具有格层舍入效应。补充样本把两侧独立地在整层及下一层间按体积分数混合，另给平滑计数。滑动热长一窗口记最大磁质量，遇到大间隙从新段起算以免大热时坐标相消。[宏观磁窗的链内传递](rotor-forest-geometry.md)

补充在每条链直接算热跨度至多 \(s=.5,1,2,4\) 的原标签四阶积分 \(D_L(s)\)。四标号排序后核为 \(2e^{-(t_4-t_1)-(t_3-t_2)}\)，重根按原有序四次和的多项系数计。因此

\[
 d_\mu\ \ge\ [E D_L(s)-3\operatorname{Var}(v_L)]/\chi_0^2 .
\]

每一 \(s\) 是事先指定的试探。另以 \(u,w,u+w,u-w\) 的四次缺口极化得交叉缺口 \(D_L(u,u,w,w)\)，同时单列 \(A,B,A,B\) 及反序两种空间交替的部分。其原态修正准确为 \(\operatorname{Cov}(v_L(u),v_L(w))+2\operatorname{Var}C_L\)，可以保留符号。每一前景再从原自旋独立抽四张真正的原 FK 图，用两窗簇质量的条件四矩给同一项直接校准。[逐组热跨度与交叉缺口](forest-policy-probe-detail.py) · [固定链穷举全部标号四元组](../output/forest-policy-probe.quartet-check.csv)

## 真实平衡和独立层级

所有前景来自原临界自由盒的单点红黑热浴，从两极共用以前的随机映射不断向过去加倍，直到在当前时刻合并。每份前景有自己的块随机数，权及自旋阈值沿用已核验的原活动率代码。主规则共享同一份完整硬自旋场和一条报告随机流，不同编号使用域分隔的哈希种子和两字 xoroshiro128++ 状态。估误差时按整份前景删一，政策之间的差也在同一编号配对。参考量另取一批独立 CFTP 起点，在每条轨迹保留一段平衡 SW 序列，以整条轨迹为统计单位。实际生成的负时间块与报告流的种子、及前八个字移位另做审计。补充重复首次使用的前景和报告流不会增加独立样本数。[单点 CFTP 与热阈值](activity-bilayer-probe.cpp) · [Propp–Wilson 的从过去耦合](https://www.math.cmu.edu/~af1p/Teaching/MCC17/Papers/propp_wilson.pdf) · [SW 的原论文](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.58.86)

在 \(2^3\) 小盒的 24 份实际报告中，独立枚举全部 256 张原自旋构形，对每一选定分支逐构形更新似然。比较得到的终态后验与链上的 \(\exp\sum J_{ij}q_iq_j\) 权、全源二四矩和远窗协方差。此核验只追踪已见报告路径。随后在相同链上枚举 \(8^4\) 个有标签四元组，核对受限热跨度与交替标号的几何读数。[完整小盒后验](../output/forest-policy-probe.small-check.csv) · [小盒原报告](../output/forest-policy-probe.small-trace.csv.gz)

在本研究单元目录可运行下列命令。原始逐前景表按边长压缩，给出报告数、正填边下溢数、末链传递数值为零的数目和最大归一误差。若只需查看编号 \(r\) 的原自旋或具体消元，可用程序的 \(\texttt{spin}\) 或 \(\texttt{leaf}\) 模式并设置 \(\texttt{FOREST_POLICY_TRACE}\)。补充的每种盒还存前 32 个编号的原自旋及四张完整叶链。二进制文件以 ASCII 的 FPATH01 和换行开头，随后每份记录为小端 int32 的边长、编号、政策索引、站数，接原自旋位串（低位先行，1 为正）、整条链的 int32 格点编号及各边 float64 的自然对数耦合。例如在下列编译后，命令 `/tmp/forest-policy-probe spin 4 0 1 12814759961865915237 012` 恢复 9³ 的第零份原自旋。输入种子、编号和起点层级均可重放。[生产样本与种子](../output/forest-policy-probe.plan.csv)

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
c++ -O3 -DNDEBUG -std=c++20 work/forest-policy-probe.cpp -o /tmp/forest-policy-probe
c++ -O3 -DNDEBUG -std=c++20 work/forest-policy-probe.cpp -o /tmp/forest-policy-probe-audit
c++ -O3 -DNDEBUG -std=c++20 work/forest-policy-probe.cpp -o /tmp/forest-policy-probe-deep
uv run work/forest-policy-probe-run.py
uv run --script work/forest-policy-probe-check.py
uv run work/forest-policy-probe-geometry-check.py
uv run work/forest-policy-probe-deep.py
uv run work/forest-policy-probe-deep.py --largest
uv run --script work/forest-policy-probe-summary.py --deep
uv run --script work/forest-policy-probe-detail.py
uv run --script work/forest-policy-probe-rng.py
uv run --script work/forest-policy-probe-archive.py
uv run --script work/forest-policy-probe-figure.py
uv run work/forest-policy-probe-report.py
```
