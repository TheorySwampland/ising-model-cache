# 随机抽取有臂格点时的磁场、白噪声与有限点过程

在原三维零场临界自由 FK 配置及其 Edwards–Sokal 着色上，记 $I_x=\mathbf1_{\{x\leftrightarrow x+\partial\Lambda_m\}}$，$\pi_m=\mathbb E I_x$。取原规范 $X_R(f)=b_R\sum_x\sigma_x f(x/R)$，$b_R\asymp(R^3\chi_R)^{-1/2}$。所有源可取实光滑紧支函数；涉及点过程时可取连续紧支测试。允许 $m=m_R$，只要求 $e_R=\chi_{2m}/\chi_R\to0$。在每个原格点独立以概率 $p=p_R>0$ 取样，取样与完整原配置独立，记指示为 $J_x$。实际读数为
\[
 Y_R(f)=\frac{b_R}{p}\sum_x J_x I_x\sigma_x f(x/R),\qquad
 d_R=b_R^2 R^3\pi_m(1-p)/p,\qquad \theta_R=pR^3\pi_m .
\]
$d_R$ 是单位体积的抽样噪声方差，$\theta_R$ 是同一体积保留下来的平均点数。

**有限噪声。** 沿 $d_R\to d<\infty$ 的任何磁场切线 $X_R\Rightarrow X$，有限源族上有
\[
                 (X_R,Y_R)\Rightarrow(X,X+\sqrt d\,W),                 \tag{1}
\]
$W$ 是单位空间白噪声。给定全部原键与颜色，$Y_R-X_R$ 的条件特征函数依原配置概率趋于同一确定高斯特征函数；因此 (1) 还可联合任意有同时极限的原配置记录。在 $d$ 已知时除去非零的高斯特征因子，便由稀疏读数选择原磁切线。所有连续性均在有限源族上即可判别。对于 $d=0$，同样本误差直接趋零于均方。

**有限点数。** 若 $\theta_R\to\theta<\infty$，把保留的正负自旋分别记成两个无权点测度。给定全部原键与颜色，其联合条件律依概率趋于两份相互独立、各具强度 $(\theta/2)\,du$ 的 Poisson 点过程。任何固定紧窗内出现来自同一完整原簇的两个保留点的概率趋零。这给出有限点数抽样的原分划和颜色极限。

## 有臂点的密度与符号

写 $g_R=(b_RR^3)^{-1}\asymp\sqrt{\chi_R/R^3}$。有一个不需预设单臂指数的间隙
\[
                        g_R/\pi_m\le C e_R^{1/4}.                        \tag{2}
\]
确实，取 $r=\lceil A R\sqrt{e_R}\rceil$，其中 $A$ 是足够大的固定数。由[滑动红外比较](fk-response-law.md) $\chi_R/\chi_r\le C(R/r)^2$，得 $\chi_{2m}/\chi_r\le C/A^2$；同一比较保证 $r\ge 2m$，充分大的 $R$ 有 $r\le R$。在 $r$ 使用[有限窗单臂下界 (1)](one-arm.md)，有 $\pi_m\ge c\sqrt{\chi_r/r^3}\ge c g_R(R/r)^{1/2}$，得到 (2)。取整仅改变常数。

对每个连续紧支 $h$，原点集和原符号有下列均方控制，记 $h_x=h(x/R)$：
\[
 \left\|\sum_xh_x(I_x-\pi_m)\right\|_2+
 \left\|\sum_xh_x I_x\sigma_x\right\|_2\le C_h\sqrt{R^3\chi_R}.           \tag{3}
\]
第一项用 $0\le\operatorname{Cov}(I_x,I_y)\le G(y-x)$。左侧是 FKG；对右侧揭示 $C(x)$，若 $y\notin C(x)$，余图的自由 FK 律由原自由律随机支配，故 $y$ 有臂的条件概率至多 $\pi_m$。若 $y\in C(x)$，成本至多 $\Pr(x\leftrightarrow y)$。这里 $I_x$ 由完整 $C(x)$ 确定。第二项按原簇着色，不同簇的交叉项为零，同簇项也由 $G(y-x)$ 上盖。两者在支撑窗内求和，即得 (3)。于是 $\sum h_x I_x/(R^3\pi_m)\to\int h$，正负两组分别趋 $\frac12\int h$，随机误差为 $O_h(g_R/\pi_m)$ 于均方。

设 $A_R(f)=b_R\sum_x I_x\sigma_x f_x$。有臂筛选的代价为
\[
                 \mathbb E|X_R(f)-A_R(f)|^2\le C_f e_R.                  \tag{4}
\]
删去部分的同簇点对必相距至多 $m$，对位移求和即证。此处每一根独立检验其自身的臂，允许同一原簇的不同顶点得到不同检验结果。

## 给定原配置的误差律

给定原配置 $\mathcal F$，$N_R=Y_R-A_R$ 为独立中心化和，条件方差为
\[
             V_R(f)=d_R\frac{\sum_x I_x f_x^2}{R^3\pi_m}.
\]
均方误差有精确分解 $\mathbb E|Y_R-X_R|^2=d_RR^{-3}\sum f_x^2+\mathbb E|A_R-X_R|^2$，因为 $\mathbb E[N_R\mid\mathcal F]=0$。若 $d_R\le D<\infty$，单项跳幅至多 $\|f\|_\infty(b_R+d_Rg_R/\pi_m)$，这里用的是 $b_R/p=b_R+d_R g_R/\pi_m$ 的恒等式。由 (2) 跳幅趋零。逐项特征函数作二阶展开后与同方差高斯乘积比较，误差的 $L^1$ 上界为常数乘最大跳幅及 $\mathbb E V_R(f)$ 的乘积；这是因为每个三阶绝对矩由跳幅乘其方差上盖，高斯比较项也有同一个界。由 (3)–(4)，对每个固定 $t$ 更具体有
\[
 \mathbb E\left|\mathbb E(e^{it(Y_R(f)-X_R(f))}\mid\mathcal F)
             -\exp[-t^2 d_R\textstyle\int f^2/2]\right|
 \le C_{f,t,D}\bigl(e_R^{1/4}+b_R+R^{-1}\bigr).                          \tag{5}
\]
最后的 $R^{-1}$ 是光滑测试的求和误差。对有限个测试作实线性组合即证 (1)。例如指定任意固定 $d>0$，可直接选 $p=b_R^2R^3\pi_m/(d+b_R^2R^3\pi_m)$，使各半径上的卷积因子准确相同。此时稀疏读数的全列收敛与原磁场全列收敛等价，由 (5)、紧性和高斯因子处处非零即得。

若 $d_R\to\infty$ 而 $\theta_R\to\infty$，同一证明对 $N_R/\sqrt{d_R}$ 给单位白噪声：$p\to0$，单跳上界现在是 $\|f\|_\infty/\sqrt{(1-p)\theta_R}$，(3) 保证条件方差收敛。(4) 及原磁场二阶界使 $Y_R/\sqrt{d_R}$ 有同一极限。

若 $\theta_R$ 有界，则 $R^3\pi_m\to\infty$ 由 (2) 及 $b_R\to0$ 得到，故 $p\to0$。给定原配置，对非负连续紧支测试 $h_+,h_-$ 的点过程 Laplace 泛函取对数，得到
\[
  -p\sum_x I_x(1-e^{-h_{\sigma_x}(x/R)})+
         O\!\left(p^2\sum_{x/R\in D} I_x\right)
\]
其中 $D$ 是固定有界共同支撑盒。余项期望为 $O_D(p\theta_R)$。由 (3)，主项依概率趋于 $-\frac\theta2\int(2-e^{-h_+}-e^{-h_-})$，证得 Poisson 极限。紧窗中同一原簇的不同取样点对期望至多 $C_Dp^2R^3\chi_R\le C_D\theta_R^2(g_R/\pi_m)^2$，由 (2) 消失；这一步甚至可以在检查两点有臂前进行。

## 每个格胞恰取一个实际格点

把原格分割为边长 $\ell$ 的格胞，在每胞独立均匀抽取一个格点 $U_B$，仍检验从该点出发的半径 $m$ 单臂。令 $Y_R^{\rm cell}(f)=b_R\ell^3\sum_B I_{U_B}\sigma_{U_B} f_{U_B}$。若 $\chi_{2\ell}/\chi_R\to0$ 且 $d_R^{\rm cell}=b_R^2R^3\ell^3\pi_m\to d<\infty$，则 (1) 的联合极限与给定原配置的结论原样成立，允许 $m=\ell$。事实上，条件均值仍是 $A_R(f)$，条件方差准确为
\[
  d_R^{\rm cell}\frac{\sum_x I_x f_x^2}{R^3\pi_m}
      -b_R^2\sum_B\left(\sum_{x\in B} I_x\sigma_x f_x\right)^2 .
\]
第二项非负，由同胞点对的原着色估计，其均值至多 $C_f\chi_{2\ell}/\chi_R$。中心化单胞跳幅至多 $2\|f\|_\infty b_R\ell^3=2\|f\|_\infty d_R^{\rm cell}g_R/\pi_m$，后续高斯比较与 (5) 相同。[固定偏移格网的二阶门槛](sparse-grid-threshold.md)涉及每胞同一个确定偏移；上述全律使用独立的胞内偏移，且单臂半径从抽中的点起算。

## 先固定取样位置再观察原系综

上述白噪声结论还允许把同一张取样图反复用于许多独立磁性样本。设 $L_R(J)=\mathbb E_{\mathcal F}e^{itY_R(f)}$ 为固定点位后的退火磁读数，$L_R^0=\mathbb E e^{itX_R(f)}$。若 $d_R\le D$，则
\[
 \mathbb E_J\left|L_R(J)-e^{-t^2d_R\int f^2/2}L_R^0\right|^2
       \le C_{f,t,D}(e_R^{1/4}+b_R+R^{-1}).                                    \tag{6}
\]
这里左侧只在取样图之间取期望，预测量用同一格距的原磁场。因此大多数固定点位给出能够反卷积的磁读数。举例取 $R=2^j$、$m=\lfloor R^a\rfloor$、$0<a<2/3$。由[磁化率下界及红外上界](one-arm.md)，$e_R\le C R^{2a-4/3}$。在整张格子各点只放一次独立均匀变量 $U_x$，每个尺度用 $J_x=\mathbf1_{U_x\le p_R}$，(6) 可求和。故几乎每一张这样固定的图在全部充分大二进半径上，其特征函数与上述原场预测之差趋零，对任何预定可数源和参数族同时成立。

证明取两份独立的完整原配置，用同一份 $J$ 计算其读数 $Y_R^1,Y_R^2$。给定两份配置，抽样噪声的交叉条件协方差为
\[
  \frac{d_R}{R^3\pi_m}\sum_x f_x^2 I_x^1 I_x^2\sigma_x^1\sigma_x^2 .
\]
上式均值为零，$L^2$ 范数至多 $C_{f,D}g_R/\pi_m$。确实，两份独立原着色的二点期望之积由 $G(x-y)^2\le G(x-y)$ 上盖。对 $Y_R^1-Y_R^2$ 逐项作 (5) 的比较，最大跳幅至多加倍，对角方差及筛选误差由原式控制，交叉方差使用刚得的界。于是 $\mathbb E_J|L_R(J)|^2=\mathbb E e^{it(Y_R^1-Y_R^2)}$ 与 $e^{-t^2d_R\int f^2}|L_R^0|^2$ 的差是 (6) 右端的阶。再用 (5) 控制 $\mathbb E_J L_R(J)$，展开平方即证。
