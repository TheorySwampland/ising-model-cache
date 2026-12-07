# 规则子格的抽样噪声及两种磁源的可区分度

在原三维最近邻临界无限自由态记 $X_R(f)=b_R\sum_x f(x/R)\sigma_x$。对整数 $m=m_R\to\infty$ 且 $m/R\to0$，在一张确定的规则子格上测
$$
 L_R^v(f)=b_Rm^3\sum_{x\in v+m\mathbb Z^3}f(x/R)\sigma_x,\qquad
 t_R=b_R^2R^3m^3\asymp m^3/\chi_R,\qquad
 B_R^v=(L_R^v-X_R)/\sqrt{t_R}.
$$
$v$ 是固定的微观平移。沿每条 $X_R\Rightarrow X$ 的原实半径子列，对任意固定有限多个 $v$，
$$
 (X_R,(B_R^v)_v)\ \Longrightarrow\ (X,(W_v)_v),\qquad
 E W_v(f)W_w(g)=G(v-w)\int f g .                                    \tag{1}
$$
右侧是独立于整个 $X$ 的中心联合高斯白噪声族。收敛在强缓增分布空间的有限乘积中成立，保留全部固定混合矩与实源压力。对 $t_R$ 不作上界或下界假设。以一个共同的任意格点平移移动所有取样子格，结论亦一致。相距一条键的两个读数之差由此给出强度 $2[1-G(e)]$ 的白噪声；差中完整消去原场。

已有的[标量消元稿，SD7–SD14](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-scalar-decimation.md)通过胞内电流控制采样误差的次高斯上界。本单元的[随机格线](sparse-line-source.md)在严格异常幂输入下得到了冻结随机格线上的白噪声。这里直接在规则点子格上识别误差的极限、多个平移之间的相关以及在磁源统计实验上留下的精确代价。

## 非零倒格点上的二点和

用归一化 Haar 测度 $dk/(2\pi)^3$ 和连续 Fourier 变换 $\hat f(q)=\int e^{-iqx}f(x)\,dx$。原临界结构因子 $g$ 为积分为 $G(0)=1$ 的非负密度，$g(k)\le C/\operatorname{dist}(k,2\pi\mathbb Z^3)^2$。在开卦限逐坐标单调，故离开原点时有界且几乎处处连续。坐标面对积分无影响。[原格动量与坐标单调性](relative-momentum-profile.md) · [Aizenman–Duminil-Copin，命题 5.4](https://arxiv.org/abs/1912.07973)

记 $\hat f_R(k)=\sum_x f(x/R)e^{-ikx}$，倒格群 $\Gamma_m=(2\pi/m)\mathbb Z^3\bmod 2\pi$。$B_R^v(f)$ 的权的 Fourier 变换精确为
$$
 (R^3m^3)^{-1/2}\sum_{p\in\Gamma_m,\ p\ne0} e^{-ip\cdot v}\hat f_R(k-p).
$$
由此有 $E B_R^v(f)B_R^w(g_1)\to G(v-w)\int f g_1$。给出取双极限时的误差控制。令 $M=R/m$，把环面按各倒格点的中心元胞划分，写 $k=p+q/R$、$|q|_\infty\le\pi M$。Poisson 求和给 $R^{-3}\hat f_R(q/R)=\hat f(q)+O_N(R^{-N})$ 于此胞，其余中心的全部尾和至多 $C_NM^{-N}$，任意固定 $N$ 均可，常数只需有限个 Schwartz 半范数。这些界直接由连续变换的快速下降并求格壳和得到。在 $p\ne0$ 的格胞内 $g(k)\le C|p|^{-2}$，且 $m^{-3}\sum_{p\ne0}|p|^{-2}\le C$，这里 $|p|$ 取环面距离。故各尾项的总二阶贡献为 $O_N(M^{3-2N})$，交叉项用 Cauchy–Schwarz。在 $p=0$ 的胞无主项，贡献至多
$$
 C_Nm^{-3}M^{-2N}\int_{|q|_\infty\le\pi M}R^2|q|^{-2}\,dq
 \le C_N m^{-1}M^{3-2N}.
$$
每个固定 $q$ 上，$m^{-3}\sum_{p\ne0}e^{ip\cdot(v-w)}g(p+q/R)\to G(v-w)$。事实上 $|p|\le\delta$ 部分由红外壳和至多 $C(\delta+1/m)$，其余为有界几乎处处连续函数的移位网格 Riemann 和，固定平移差的指数因子可在 $p+q/R$ 处求值再付 $o(1)$。故主项积分由快速下降及支配收敛给出断言。相同估计把结构因子替换成离散 Laplace 算子逆的符号 $[2\sum(1-\cos k_i)]^{-1}$，也给所有晚尺度一致的二次型上界。它仅依测试的固定 Schwartz 半范数。

最后这个上界和 Fröhlich–Simon–Spencer 的梯度源高斯支配给 $E\exp(s B_R^v(f))\le\exp(C_f s^2)$。具体地，对实际权 $a$ 解离散 Poisson 方程，以梯度流实现 $\operatorname{div}F=a$，最小能量为上述 Laplace 逆二次型。也可先在大周期盒将 $a$ 减去空间平均，按有限体积高斯支配，再取体积极限。对固定有限支撑 $a$，减去的平均自旋项在热力学极限中于 $L^2$ 趋零：可先取亚临界的可和二点，再令温度增加至 $\beta_c$，梯度源界在该段统一。有限周期的非零频率逆 Laplace 和在三维趋于所需积分；温度左极限由有限格点分布收敛。一般权在固定 $R$ 快降，可先作有限支撑逼近，$\ell^1$ 误差控制自旋读数及逆 Laplace 二次型（其格点核一致有界）。[原态梯度源支配](../../critical-3d-ising-conformal-limit-phase-2-session-2/work/conditional-fluctuation.md)

## 将全部抽样噪声定位到互不相交的微观盒

在每个 $mz$ 周围放半径 $\lfloor\sqrt m\rfloor=d$ 的格盒，固定的全部偏移都在相应盒内；共同平移时连盒一起移动。给定所有盒外自旋 $\mathcal H$ 后，各盒独立。盒中心固定有限自旋图样在**任意**边界下的局部律一致趋于原无限临界态：若失败，取反例弱聚点，有限程 DLR 方程使其成为另一临界 Gibbs 态，与三维临界正边界磁化为零所给的唯一性矛盾。特别地，条件均值一致为 $o(1)$，条件二点一致为 $G(v-w)+o(1)$。[Aizenman–Duminil-Copin–Sidoravicius 的临界连续性定理](https://arxiv.org/abs/1311.1937)

写 $T_R^v(f)=[L_R^v(f)-E(L_R^v(f)\mid\mathcal H)]/\sqrt{t_R}$。给定盒外，对任意固定带号线性组合，各盒的独立中心贡献逐项至多 $C_f(m/R)^{3/2}$，条件协方差由上一段和普通 Riemann 和一致趋于 (1) 所列数值。独立有界项的三阶 Taylor 余量至多最大项乘总二阶上界，故条件特征函数一致趋于对应高斯特征函数。对于非紧支测试用其可和的平方包络求和即可。

另一方面，条件独立和每个盒至多 $C d^3$ 枚自旋给
$$
 E\operatorname{Var}(X_R(f)\mid\mathcal H)
       \le C_f b_R^2(R/m)^3 d^6=o(1),\qquad
 t_R^{-1}E\operatorname{Var}(X_R(f)\mid\mathcal H)
       \le C_f(d/m)^6=o(1).
$$
第一式用 $b_R^2R^3\asymp1/\chi_R$。于是 $B_R^v-E(B_R^v\mid\mathcal H)$ 与 $T_R^v$ 在 $L^2$ 趋近。它的方差已经趋于 $\int f^2$，而 Fourier 计算给 $B_R^v$ 本身的方差趋于同一值。由条件方差分解，$E(B_R^v\mid\mathcal H)\to0$ 于 $L^2$。这证明 $B_R^v$ 的全部极限噪声都由上述条件中心项给出，$X_R$ 又可由盒外量在 $L^2$ 逼近，故 (1) 中独立性对任何实际切线成立。统一半范数二矩界经核空间紧性判据给强 $\mathcal S'$ 律紧性；上一节的一致指数矩及原场 Wick 上盖给混合矩、实指数矩收敛。

## 完整源压力及两种磁源实验的精确距离

以下只需一张子格，省略 $v$。令 $P_R(f)=\log E e^{X_R(f)}$。对任一固定紧参数集中的实 $z$ 及固定实 Schwartz 源 $f,g$，在所有实半径上
$$
 \log E\exp\{X_R(g)+z B_R(f)\}-P_R(g)
       =\tfrac12 z^2\|f\|_2^2+o(1).                                  \tag{2}
$$
这由任意违例子列抽取场切线、再用 (1) 与指数矩上盖得到，也对 $z$ 的固定阶导数成立。特别地 $t_R$ 有界时，单测规则子格压力减去 $t_R\|f\|_2^2/2$ 即恢复完整源压力；任意两个晚半径可用各自的子格。沿给定 $t_R\to t<\infty$ 的子列，按 $e^{L_R(f)}$ 倾斜时宏观场极限等于按 $e^{X(f)}$ 倾斜的原切线。

在同一微观自旋空间，分别以 $e^{X_R(f)}$、$e^{L_R(f)}$ 倾斜零场自由态并归一，记两律为 $\mu,\nu$。若 $t_R\to t<\infty$，
$$
 D(\mu\Vert\nu),D(\nu\Vert\mu)\ \longrightarrow\ t\|f\|_2^2/2,\qquad
 d_{\rm TV}(\mu,\nu)\ \longrightarrow\
       2\Phi(\sqrt t\,\|f\|_2/2)-1 .                                   \tag{3}
$$
$\Phi$ 为标准高斯分布函数。事实上 $d\nu/d\mu=e^{\sqrt{t_R}B_R(f)}/E_\mu e^{\sqrt{t_R}B_R(f)}$；(2) 与其导数给两个相对熵，似然比在 $\mu$ 下的极限为均值一的对数正态量，一致可积给全变差公式。若 $t_R\to\infty$ 且 $f\ne0$，则 $d_{\rm TV}(\mu,\nu)\to1$，两个相对熵都发散。对任意有限 $A$，倾斜后 $\nu(B_R(f)\le A)\le e^{-\sqrt{t_R}}/\mu(B_R(f)\ge A+1)\to0$，而 $\mu$ 下 $B_R(f)$ 仍趋于非退化正态；先令 $R\to\infty$ 再送 $A\to\infty$，并对二值事件使用相对熵的数据处理不等式即可。因此取样周期的阈值是实际 $\chi_R^{1/3}$，原场的非高斯性及协方差唯一性均无须预设。
