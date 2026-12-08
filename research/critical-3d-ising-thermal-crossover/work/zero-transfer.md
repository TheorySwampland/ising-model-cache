# 用整盒四阶矩传递低零点的计数

在三维最近邻高温原模型中取 $\mathcal B=1+\sum_x G_\beta(x)^2$。每个充分近临界的温度都有
$$
  r^3\mathfrak n_\beta\!\left(\left[
      c(r^3D)^{-1/4},\ C\frac{\sqrt{\mathcal B}}{\chi^{3/2}}
     \right]\right)\ge c'.                                             \tag{1}
$$
$\mathfrak n_\beta$ 是按站数归一的正虚场零点计数，含重数与周期重复。与[此前热迹传递 (9)](free-cube-turn.md) 相比，上端消去了 $\sqrt{1+\log_+(\mathcal B r^3/\chi^2)}$。在正则对数分支 $G_c(ne_1)\asymp n^{-3/2}(\log n)^a$、$a\ge0$，每相关体积的正常数计数已落在上端至多为 $C h_0(\log r)^{3a+1/2}$ 的区间内。

## 四阶矩要求多少有限盒零点

考虑任意有限自由立方体 $\Lambda$ 的均匀场，记 $N=|\Lambda|$、$S=\sum_{x\in\Lambda}\sigma_x$、$V=\kappa_2(S)$、$U=-\kappa_4(S)$。若某个场强单位 $a>0$ 满足
$$
 V\le N\chi,\qquad a^2 U\ge c_1 N\chi,                                \tag{2}
$$
则全格 $N\mathfrak n_\beta((0,Ca])\ge c$，常数仅需依赖 $c_1$。其中 $\chi$ 是同温全格零场磁化率，首项由 GKS 自动成立。例如对满足 $V\ge c N\chi$ 的盒子，$a=\sqrt{6V/U}$ 已给出这种单位。

令 $y_j$ 是盒中各正虚零点的纵坐标，置 $t_j=a^2/y_j^2$、$W=N\chi a^2$。有限盒的二、四阶 Lee–Yang 公式给
$$
 \sum_j t_j=a^2 V/2\le W/2,\qquad
 \sum_j t_j^2=a^4 U/12\ge c_2 W .
$$
由 $(\sum t_j)^2\ge\sum t_j^2$ 得 $W\ge4c_2$。取固定 $d>0$ 充分小，使 $t_j<d$ 的各项对平方和至多贡献 $d\sum t_j\le c_2W/2$。令 $\tau=t_0\log(2+W)$ 且 $0<t_0\le d/2$ 固定。则有温度、体积一致的下界
$$
                 \sum_j e^{-\tau/t_j}\ge c_3>0.                        \tag{3}
$$
若存在 $t_j\ge\tau$，该项至少为 $e^{-1}$。余下情形下，$d\le t_j<\tau$ 的零点至少有 $c_2W/(2\tau^2)$ 个，各贡献不小于 $e^{-\tau/d}\ge(2+W)^{-1/2}$。这给 $c_2 W/[2\tau^2\sqrt{2+W}]$；在 $W\ge4c_2$ 上该函数有正常数下界，因为它连续为正且随 $W\to\infty$ 趋于无穷。这一步使用由整盒四阶矩保留下来的全部平方和。

## 传到体相

在热时间 $s=\tau/a^2$ 应用[自由盒与体相的热迹顺序 (8)](free-cube-turn.md)，从 (3) 得
$$
 \int e^{-\tau(y/a)^2}\,d\mathfrak n_\beta(y)\ge c_3/N .
$$
对固定充分大的 $T$，大于 $T a$ 的部分预算为
$$
 \int_{y>Ta} e^{-\tau(y/a)^2}\,d\mathfrak n_\beta(y)
 \le \frac{\chi a^2}{2}\sup_{v\ge T} v^2 e^{-\tau v^2}
 \le C\chi a^2 e^{-\tau T^2/2}.
$$
最后一步的常数只需依赖 $c_1$，因为 $\tau\ge t_0\log 2$，$\chi/2=\int y^{-2}d\mathfrak n_\beta(y)$。$N\chi a^2=W$，故可将 $T$ 固定到使 $C W(2+W)^{-t_0 T^2/2}\le c_3/2$ 对所有 $W$ 成立。扣去此尾即得 (2) 所称的计数。较早的单零点估计使用 $s=a^{-2}$；在此随 $W$ 增大的热时间，(3) 说明原盒仍供应固定的未归一热迹。

最后选边长为充分大固定倍数 $r$ 的自由立方体。有限图首碰估计给 $U\ge cN\chi^4/\mathcal B$，故 $a=\sqrt{\mathcal B}/\chi^{3/2}$ 满足 (2)。在零点密度的低端，$\mathfrak n_\beta((0,v])\le D v^4/12$。取 $v=c(r^3D)^{-1/4}$，$c$ 足够小，使所去密度至多占刚证下界的一半，即得 (1)。在正则对数分支用 $a/h_0\lesssim(\log r)^{3a+1/2}$ 得开头所述上端。[同温有限自由盒的四点反泡下界](finite-volume-zero.md) · [磁化率比及场强单位](first-turn.md)

式 (1) 下端除以 $h_0$ 为 $c/(Az^2)^{1/4}$。已知真实首降处和 (1) 各自有低零点计数；上述传递尚未将这两处合并到 $h_0$ 的固定倍数。

## 首降推迟时有限盒的首零必须提前

记上述固定宽度比自由立方体的首零为 $\alpha$，$a_*=\sqrt{\mathcal B}/\chi^{3/2}$。对所有充分近临界温度，
$$
           H_1\le 2^{1+C(a_*/\alpha)^2}\alpha.                         \tag{4}
$$
在 $h=\alpha$，所有盒内零点的 $t=h^2/y_j^2$ 均在 $[0,1]$，差分核 $3t/[(1+t)(1+4t)]\ge3t/10$。于是
$$
 D_{f_\Lambda}(\alpha)\ge c\frac{\alpha^2 U}{N}
                         \ge c\chi(\alpha/a_*)^2 .
$$
第一步由每个零点的线性权 $2y_j^{-2}/N$ 和 $U=12\sum y_j^{-4}$；第二步用同温有限图反泡估计。由[实场差分的增键单调性 (1)](free-cube-turn.md)，$D_f(\alpha)$ 不小于这个下界。若 $H_1>\alpha$，从 $\alpha$ 开始的先前二幂步都有 $Q>1$，每步至少耗费该差分，而望远镜总和至多为 $\chi$。这给出 (4)，$H_1\le\alpha$ 的情形也已包括。

该固定盒原本已有 $\alpha\le C_0 a_*$。若沿一列还能测出 $\alpha\ge c_0 a_*$，则真实首降满足 $H_1\le C a_*$，在正则对数分支上给 $H_1/h_0\lesssim (\log r)^{3a+1/2}$。若 $H_1/a_*\to\infty$，(4) 反而要求该盒中的零点进一步提前到 $\alpha/a_*\le C/\sqrt{\log(H_1/a_*)}$。这里 $\alpha$ 来自固定尺寸比的有限样本，$H_1$ 来自全格同温实场。
