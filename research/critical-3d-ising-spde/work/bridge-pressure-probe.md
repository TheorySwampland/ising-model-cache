# 用热能重建有限自由盒的温度桥

在 \(L^3\) 的最近邻、零场、自由边界三维盒取公布的数值耦合 \(J=0.221654626\)。设 \(N=L^3,\ m=3L^2(L-1),\ M=\sum_i\sigma_i,\ B=\sum_{ij\in E}\sigma_i\sigma_j\)，写 \(P(\beta)=\log\sum_\sigma e^{\beta B}\)、\(\chi_\beta=E_\beta M^2/N\)。磁源为 \(Y=M/\sqrt{N\chi_J}\)，原 Binder 缺口取 \(d=3-E_JY^4\)。采用 \(1-E M^4/[3(E M^2)^2]\) 的 Binder 规范要把所有 \(d\) 数值除以三。[数值结果](../output/bridge-pressure-probe.md)

## 可在同盒检验的界

热端耦合为 \(J-a\)，冷端为 \(J+b\)，其中 \(a,b>0\)。定义 \(w=b/(a+b)\)、\(v_-=\chi_{J-a}/\chi_J\)、\(v_+=\chi_{J+b}/\chi_J\)。真实温移的费用为

\[
 A=wP(J-a)+(1-w)P(J+b)-P(J).
\]

原热态是两端点的归一加权几何平均。只用热端可取 \(v=v_-/w\)，同时在两端施磁试探可取 \(v=(w/v_-+(1-w)/v_+)^{-1}\)。有限 Lee–Yang 不等式给

\[
 d\ \ge\ \frac{3(1-v)_+^2}{2A},\qquad
 d\ \ge\ \frac{3(v-1-\log v)}A\quad(0<v<1).
\]

对称温移有 \(w=1/2\)。在真实半磁方差温差 \(a=\delta_{1/2}\) 处取 \(b=2a\)，则 \(w=2/3\)，单热端 \(v=3/4\)，二次界和对数界的分子分别固定为 \(0.09375\) 与 \(3[-1/4-\log(3/4)]=0.113046217\ldots\)。端点四矩给予另一个矩阵比较，可单独检查这些分子仅使用两端磁方差时所保留的信息。[中心 Lee–Yang 下包与温度桥](rotor-bridge-pressure.md) · [端点四矩及有限温区界](bridge-pressure-probe-stat.md)

## 两种压力估计

真正的单层 SW 每步先给所有同号边以 \(p=1-e^{-2\beta}\) 独立开边，然后独立公平地重着色每个簇。逐步保存旧自旋的 \((B,M)\)，以及该步刚抽到的 \(K=|\omega|,\ \max_C |C|,\ S_2=\sum_C |C|^2,\ S_4=\sum_C|C|^4\)。条件着色给 \(E(M^2\mid\omega)=S_2\) 与 \(E(M^4\mid\omega)=3S_2^2-2S_4\)。自旋温移的充分统计量为 \(B\)。FK 图温移的充分统计量为 \(K\)，自然参数为 \(\theta(\beta)=\log(e^{2\beta}-1)\)。其归一关系为

\[
 P(\beta)=-m\beta+\log\sum_{\omega\subseteq E}2^{k(\omega)}e^{\theta(\beta)K}.
\]

于是对两项充分统计量分别重建同一个物理 \(P\)。两种读数来自同一批轨迹，检验差值时保留配对。[原 SW 更新](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.58.86) · [本次 C++ 实现](bridge-pressure-probe.cpp)

对自然参数相邻的两项 \(t_0,t_1\)，令 \(H=B\) 或 \(K\)，\(u=(t_1-t_0)H\)，\(S(x)=(1+e^{-x})^{-1}\)。对真实归一差 \(D\)，有 \(d\mu_1/d\mu_0=e^{u-D}\)。因此 \(E_0 S(u-D)=E_1 S(D-u)\)。在每个温点用自身样本均值代入，求唯一单调根，然后跨过相邻温点相加。归一差计算先减去共同热量，避免在大盒上直接相减两份体积级自由能。两边的 Fermi 均值相同，其最大值为 0.5，在两分布重合时达到。[Bennett 的双向归一差估计](https://www.sciencedirect.com/science/article/pii/0021999176900784) · [分层估计与相邻重叠](bridge-pressure-probe-analysis.py)

对夹于两温点的 \(t\)，令 \(c=(t-t_0)/(t_1-t_0)\)。归一差的连续插值使用

\[
 e^{P_t-P_{t_0}}=E_{(\mu_0+\mu_1)/2}
 \frac{2e^{cu}}{1+e^{u-D}}.
\]

式中 \(P\) 是相应自然族的对数配分函数。在网点处，它精确返回样本 Bennett 压力。估计内插的 FK 磁方差时，在热侧固定使用 \((-2.5,-2,-1.55,-1,-.5,0)h_L\) 六温点，在半衰的冷侧固定使用 \((1,1.55,2,2.5,3)h_L\) 五温点，按同样的混合密度除权再平均 \(S_2/N\)。这条光滑曲线给独立热样本的半值与端点磁方差对照。主半值来自另一个已归档的正式热浴实验。其五点夹半值后的线性逆插和半对数逆插均保留。[半方差压力与连续重加权](bridge-pressure-probe-half.py) · [独立的单层热浴记录](../output/activity-bilayer-probe.md)

另直接用物理能量均值 \(e(T)=E_T B\)。有 \(e'=\operatorname{Var}B\ge0\)，而

\[
 A=(1-w)\int_J^{J+b}e(T)\,dT-w\int_{J-a}^Je(T)\,dT .
\]

正项积分取温点右端、负项积分取左端，得到确定性的积分上和 \(A^u\)，反向选端点得到下和 \(A^l\)。对于落在网格内部的区间同样成立。用 \(A^u\) 代入 Binder 公式另给保守数值。这个网格宽度与能量均值的抽样标准误分开报告。[压力矩形夹逼推导](bridge-pressure-probe-stat.md)

## 统计设计

已有活动率实验给出了 \(9,17,25,33,49,65\) 六个盒的独立先导温差尺度 \(h_L=(.018,.0075,.0043,.00265,.00145,.00102)\)，以及从过去耦合精确制备的临界和热端磁化样本。已有正式轨迹只保存了分组磁化矩。本次新采真实能量。初始网格为恰含零点及 \(\pm(.5,1,1.55,2,2.5,3,3.75,4.5)h_L\) 的 17 个温点。每温点 12 条互相独立的 SW 历史，初值依编号在全正与独立公平自旋间轮换。按盒舍弃 \((64,96,128,160,192,224)\) 步，然后每条保留 \((3000,2400,1450,1184,850,720)\) 步。另用 \(3^3\) 做同程序的蒙特卡洛与完全计数校验。SW 平衡准备的系统偏差以初值、前后半链和已有精确起点数据交叉观察。[温点、种子、初值与职责表](../output/bridge-pressure-probe.plan.csv)

选择温腿时，只读 \(L=9,17,25,33\) 各温点编号 0 至 3 的链。在指定候选上最大化这四盒对数下界的几何平均，分别限制对称单热端、任意两腿单热端，以及任意两腿双端方差。生产读数只用编号 4 至 11 的八链。\(49^3,65^3\) 的全部物理数据均未参与温差选择。前三个训练盒的单热端最优推到热侧原网格边缘后，预先决定在资源允许时增加 \((-7,-6,-5.25)h_L\) 三个热温点。原规则与扩大网格的规则分别封存，同一训练和验证编号仍各自独立。[原网格选择](../output/bridge-pressure-probe.choice.json) · [扩温预算与独立种子](bridge-pressure-probe-extend.py)

在两批样本可直接配对到同一温点时，主表的 \(\chi_J,d_J\) 与对应热端磁方差采用原活动率实验的精确起点数据。其余温点使用新独立验证链。完全基于新热链的中心归一也单列。误差按温点分层，每次删除一条完整独立历史并重算受影响的两段压力、归一及最终指标。不同温点和独立旧数据的删一方差相加，自由度取 Welch–Satterthwaite 合成。单侧 95% 和预选规则下六盒 Bonferroni 统计下端均使用这一误差。有限链长的混合误差与删一分布的正态近似仍属数值假设。

半衰温差的保守检查直接比较已有五个热端 \(\chi_j-\chi_J/2\)。各温点和六盒共 30 项给双侧 Bonferroni 统计区间，下端为正的最热温移与上端为负的最冷温移夹住半值。若该上端温移为 \(a_u\)，则单热端半衰公式的压力可用 \(A^u(a_u,2a_u)\) 再上盖。新能量样本独立于选择 \(a_u\) 的磁化样本。两次各用 5% 家族错误预算合并时，全部六盒的联合名义覆盖至少 90%，外加热链未对平衡作认证的误差。表中另列独立各箱点估的一侧近似 95% 区间。[保守半值与压力上盖](bridge-pressure-probe-half.py)

## 连续温差与中心热曲率

在扩大的采样温区内，另以所有温点的平衡直方图求各归一常数。记自旋或 FK 的各自然参数为 \(t_j\)，相应充分统计量为 \(H\)，每个温点的经验概率加起来为 \(c(H)\)。固定中心规范 \(f_0=0\)，求使全部 \(\sum_H c(H)r_j(H)=1\) 的归一量，其中 \(r_j(H)=e^{t_jH-f_j}/\sum_k e^{t_kH-f_k}\)。该有限维凸问题的 Hessian 为 \(\operatorname{diag}(\sum_H c(H)r_j)-\sum_H c(H)r(H)r(H)^{\mathsf T}\)。给任意内插温度的自旋权计算压力，给 FK 权计算条件磁方差。先用四个训练盒在两腿均为 \(0.05h_L\) 间距的固定网格选温，再用八条验证链和旧临界归一评估。误差通过显式 Hessian 对每个温点每条热历史作影响函数线性化，保留同一热历史上自旋与 FK 的共同涨落。这个最优值的范围限于热腿 \([.5,7]h_L\)、冷腿 \([.5,4.5]h_L\)。[多热态归一方程](https://pmc.ncbi.nlm.nih.gov/articles/PMC2671659/) · [连续选温与分层影响估计](bridge-pressure-probe-continuous.py)

在中央温点，\(\partial_\beta\chi=\operatorname{Cov}(B,M^2/N)=(2/p)\operatorname{Cov}_{\mathrm{FK}}(K,S_2/N)\)。用这两种配对的读数测磁化平方的热导数，同时测 \(\delta_{1/2}^2\operatorname{Var}B\) 和相关系数平方 \(\rho^2=\operatorname{Cov}(B,M^2/N)^2/[\operatorname{Var}B\,\operatorname{Var}(M^2/N)]\)。源的四阶矩只出现在这个热曲率分解和直接 Binder 对照中。估协方差时，由不同独立链之间的乘积估两个均值的乘积，消去同链相关带来的有限轨迹偏差。[热曲率与磁响应分解](bridge-pressure-probe-response.py)

## 临界温度向热侧的 Fisher 长度

沿 \(J\) 到 \(J-\delta_{1/2}\) 的温带，令 \(v(T)=\chi_T/\chi_J\)，\(a_1=\delta_{2/3}\)，\(a_2=\delta_{1/2}-\delta_{2/3}\)。\(1/v\) 依次取 \(1,3/2,2\)。在 \(T_1=J-a_1\) 重新归一后，热端 \(T_2=J-a_1-a_2\) 有方差 \(3/4\)，另一端 \(J\) 的方差为 \(3/2\)。热权 \(w=a_1/(a_1+a_2)\)，有效方差为 \([w/(3/4)+(1-w)/(3/2)]^{-1}\)。因此 \(a_1>a_2\) 时，中点有严格正的可检验分子。以相同正磁源的未归一四阶缺口随耦合递增，乘 \((2/3)^2\) 可把中点 Binder 界转回 \(J\)。

完整自旋族在这段上的 Fisher 长度为 \(\ell=\int_{T_2}^{J}\sqrt{\operatorname{Var}_T B}\,dT\)。每个平方根密度在单位球面上的速度为 \(\sqrt{\operatorname{Var}B}/2\)。若 \(\ell<\pi\)，端点普通亲和度至少为 \(\cos(\ell/2)\)。对数亲和度关于权的凸性进一步给实际非对称压力 \(A\le -2\max(w,1-w)\log\cos(\ell/2)\)。另一坐标下，若以 \(Y=M/\sqrt{N\chi_J}\) 为固定读数，有 \(\ell=\int_{1/2}^1dv/[\operatorname{Corr}(B,Y^2)\sqrt{\operatorname{Var}(Y^2)}]\)。

测量用真实自旋能量重加权算 \(\operatorname{Var}_T B\)，每一温腿作 18 点 Gauss–Legendre 积分。磁曲线采用 FK 权，按同一重加权临界值归一。在两段各取四等分的九个节点，簇矩给 \(\operatorname{Corr}(B,Y^2)^2\)，自旋能量与实际磁化平方另给独立表示。表中的最小值限于九个节点。将自旋协方差放入方差坐标分母、FK 磁导数放入分子，另得两种表示的配对差。Fisher 复合量的标准误以八份独立的完整温度梯删一。第二种半衰与三分之二反演直接合用既有独立热浴的五个实测温点和新样本的 \(-.5h_L\) 温点，分别保留线性、半对数逆插及按温点分层的标准误。[热侧间隔与 Fisher 积分](bridge-pressure-probe-fisher.py)

## 固定平均磁化的热费差

对实际温点 \((J-h_L,J,J+2h_L)\)，以 \(Y=M/\sqrt{N\chi_J}\) 为原中心规范。用真实自旋的 \(|M|\) 直方图与零场翻号对称性算 \(K_b(t)=\log E_b\cosh(tY)\)，求唯一正根 \(K_b'(t_b)=m\)，再得 \(I_b(m)=t_bm-K_b(t_b)\)。在三个温点均固定同一 \(m\) 时，中心与约束平均磁化热费的差只含端点和中心磁律。

\[
 A_0-A_m=\tfrac23 I_{J-h_L}(m)+\tfrac13 I_{J+2h_L}(m)-I_J(m).
\]

独立于磁源的旁观系统在右端精确消去。取 \(m=1/2,1\)，报告该差、原 \(A_0\)、保留的 \(A_m\) 及三端热场权重的经验有效观测比例 \((\overline{\cosh(t_bY)})^2/\overline{\cosh^2(t_bY)}\)。压力与磁化来自相同自旋轨迹，逐温点删一时保留其配对，原中心归一的独立误差亦计入。[原自旋 Legendre 校准](bridge-pressure-probe-legendre.py)

要检验中心的非高斯部分，三端在同一原自旋样本中同时估方差 \(v_b\)。报告具有配对误差的

\[
 L_m=\frac{m^2}{2}\left[\frac{w}{v_-}+\frac{1-w}{v_+}-\frac1{v_0}\right]-(A_0-A_m).
\]

它等于中心的 \(I_0-m^2/(2v_0)\) 减两端相同量的加权和。归一与删一均同时作用在磁场和方差两项。另用记录的最大 FK 簇提高精度。对 \(X=M/\sqrt N\)，将最大簇记为 \(c_1=|C_1|/\sqrt N\) 并单独取其精确 \(\log\cosh(tc_1)\)。余簇 \(c=|C|/\sqrt N\) 有已知 \(S=\sum c^2,Q=\sum c^4\)。当 \(S>0\)，写 \(e=\sqrt{Q/S},\ u=\min(c_1,Q^{1/4})\)，有逐图夹逼

\[
 \frac{S^2}{Q}\log\cosh(te)
 \le \sum_{C\ne C_1}\log\cosh(tc)
 \le \left(S-\frac{Q}{u^2}\right)\frac{t^2}2+\frac Q{u^4}\log\cosh(tu).
\]

这是对凸函数 \(g(x)=\log\cosh(t\sqrt{x})/x\) 在权 \(c^2/S\) 下取 Jensen 下界和区间 \([0,u^2]\) 上的割线上界。凸性可从 \(\cosh\) 的零点乘积逐项写为 \(\log(1+ax)/x=\int_0^a(1+sx)^{-1}ds\)。余簇为空时两端皆为零。对图的完整磁矩生成函数先指数、再平均并取对数，然后各自作 Legendre 变换。\(L_m\) 的上、下端按三端系数符号组合，\(v_b\) 则用精确条件二矩。夹逼的几何宽度与热抽样误差分列。对每条历史使用最优实场的包络导数计算影响，计入同图磁场、方差以及独立原中心归一。原始表的 \(S_4\) 有普通双精度舍入。[条件 FK 实场夹逼及配对区间](bridge-pressure-probe-legendre-fk.py)

## 完整计数与复算

\(3^3\) 用三张 \(3\times3\) 平面逐项累加 \(512^3=2^{27}\) 个自旋态的 \((B,M)\) 整数重数。总重数、自由自旋二阶矩、能量二阶矩及全局翻号均做检查。用 160 位 Arb 球运算为每个温区包围精确 \(A,v_\pm,d\) 和所有纯方差下界，输出保守的二进制浮点上下端。给定能量 \(B\) 有 \((B+m)/2\) 条同号边。用二项系数 \(\binom{(B+m)/2}{k}\) 把各能量重数和磁化矩相加，还得到 \(K=k\) 的完整 FK 密度和矩。因此可在完全掌握两种平衡直方图时原样检验生产用的 Bennett 方程。[整数态密度](../output/bridge-pressure-probe.dos3.csv) · [严格球区间](../output/bridge-pressure-probe.exact.csv) · [生产方程的无抽样误差校验](../output/bridge-pressure-probe.validation.csv)

在本单元目录执行以下命令。抽样驱动器只重跑尚未封存的几何盒。六个物理盒的全部新热种子互异。校验盒最热温点的两个种子也出现在 9³ 的最热温点，故小盒抽样与大盒抽样之间没有共同合并的误差估计。精确计数单独使用全部自旋态。各压缩包内按自然温点、独立链编号存放小端二进制记录。每步占 32 字节，由四个 int32 的 \(B,M,K,\max |C|\) 和两个 float64 的 \(S_2,S_4\) 组成。\(S_2\) 在全部盒的整数范围内保持精确，\(S_4\) 用双精度加总。文件名和每份记录的顺序对应正式温点表。

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
c++ -O3 -DNDEBUG -std=c++17 work/bridge-pressure-probe.cpp -o /tmp/bridge-pressure-probe
/tmp/bridge-pressure-probe dos3 > output/bridge-pressure-probe.dos3.csv
uv run work/bridge-pressure-probe-run.py
uv run --script work/bridge-pressure-probe-exact.py
uv run --script work/bridge-pressure-probe-validation.py
uv run --script work/bridge-pressure-probe-analysis.py snapshot
uv run --script work/bridge-pressure-probe-analysis.py choose
uv run --script work/bridge-pressure-probe-analysis.py evaluate
uv run --script work/bridge-pressure-probe-half.py
uv run --script work/bridge-pressure-probe-response.py
uv run --script work/bridge-pressure-probe-fisher.py
uv run --script work/bridge-pressure-probe-legendre.py
uv run --script work/bridge-pressure-probe-legendre-fk.py
uv run work/bridge-pressure-probe-extend.py
uv run --script work/bridge-pressure-probe-analysis.py choose --wide
uv run --script work/bridge-pressure-probe-analysis.py evaluate --wide
uv run --script work/bridge-pressure-probe-continuous.py fit
uv run --script work/bridge-pressure-probe-continuous.py evaluate
uv run --script work/bridge-pressure-probe-figure.py
uv run work/bridge-pressure-probe-report.py
```
