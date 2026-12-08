# 通过双层 Ising 模型控制流簇体积尾

在 $\beta<\beta_c$ 的无限三维最近邻零场模型中，按 $G(0,b)/\chi$ 抽取端点，再按源 $\{0\}\triangle\{b\},\varnothing$ 抽取两份流。令 $N$ 为两流之和的原点分量顶点数，记此律为 $\mathbb E_*$。定义同温三角图
$$
 T=(G*G*G)(0)=\sum_{i,j}G(0,i)G(i,j)G(j,0),\qquad W=\chi+T.
$$
对所有近临界高温态有一致的 $c,C>0$ 使
$$
 \mathbb E_*[e^{cN/W}-1]\le C\chi/W,\qquad
 \mathbb E_*N^k\le k! C^k\chi W^{k-1}\quad(k\ge1).                 \tag{1}
$$
在正则对数分支 $G_c(0,ne_1)\asymp n^{-3/2}(\log n)^a$、$a\ge0$，有 $W\lesssim_a\chi(1+\log\chi)^{2a}$。凡实际三角图满足 $T=O(\chi)$ 的温度列，$N/\chi$ 都有一致的正指数矩。此前已有 $\mathbb E_*N=\chi$、$\mathbb E_*N^2\le2\chi^2$、$\mathbb E_*N^3\le10\chi^3$；(1) 用于控制任意高阶和分布尾部。[二、三标记占据律](thermal-deletion.md)

## 跨层键的精确公式

先取有限自由图 $J$，其两份副本有相同的面内耦合，并将两个副本的同一格点以强度 $v$ 的物理键相连。记双层零场二点为 $G^{11}_v(a,b),G^{12}_v(a,b)$，以及跨层键的归一化配分函数
$$
 M_J(v)=\left\langle e^{v\sum_{i\in J}\sigma_i^1\sigma_i^2}
                                    \right\rangle_{J,0}^{\otimes 2}.
$$
原始源对为 $a,b$，令 $C$ 为单层两流并图中带标号 $a$ 的分量。对 $v\ge0$ 同时有
$$
 G^{11}_v(a,b)\pm G^{12}_v(a,b)
   =G_J(a,b)\mathbb E_{ab,0}\left[
      e^{\pm v|C|}\frac{M_{J\setminus C}(v)}{M_J(v)}\right].          \tag{2}
$$
$G_J(a,b)=0$ 的分量间两点直接取零。$a=b$ 时仍标记 $a$ 的分量。

给每个单层站点独立的公平标号 $\eta_i=\pm1$，先在[单层分量分解 (3)](current-deletion.md)取 $\tanh h_i=t\eta_i$，$0\le t<1$。该式清分母后可逐变量延拓到任意实场。乘去整图单层矩母函数的平方，截断二点的分子用两份独立自旋写成 $\sigma_a^1(\sigma_b^1-\sigma_b^2)$ 加权的指数和。对 $\eta$ 平均，每个站点因子成为 $(1+t^2\sigma_i^1\sigma_i^2)/(1-t^2)$。删后图只积 $J\setminus C$ 中的站点。清去共同常数后得到关于 $q=t^2$ 的多项式恒等式；右边保留 $(1-q)^{|C|}$。因而同一等式也可取 $-1<q<0$。置 $q=\tanh v$ 并使用 $1+qX=e^{vX}/\cosh v$（$X=\pm1$），删去一个站点留下的因子为 $(1-q)\cosh v=e^{-v}$。这先给 (2) 的减号式，允许 $v$ 有任一符号；再翻转第二层全部自旋，利用 $M_J(-v)=M_J(v)$ 得到加号式。

## 三角图对恢复物理键的估计

在任一子图或物理耦合逐项减弱的图上记单层零场二点矩阵为 $G_J$。对 $v\chi<1$，正跨层键插值和 Lebowitz 不等式给如下逐项上界
$$
 0\le G^{11}_v-G_J\le\sum_{m\ge1}v^{2m}G_J^{2m+1},
 \qquad
 0\le G^{12}_v\le\sum_{m\ge0}v^{2m+1}G_J^{2m+2}.                    \tag{3}
$$
右边为矩阵乘积。具体地，令 $\mathcal G_v$ 为整个双层二点矩阵，$K$ 交换两个副本。对每个跨层键作热微分，用两种交叉配对上盖其协方差，有 $0\le \partial_v\mathcal G_v\le \mathcal G_v K\mathcal G_v$ 逐项成立。右边的矩阵常微分方程取等号、初值 $\mathcal G_0=\mathrm{diag}(G_J,G_J)$ 的解是 $\sum_{n\ge0}v^n\mathcal G_0(K\mathcal G_0)^n$。此解的非负项级数在 $v\chi<1$ 收敛，因 $G_J$ 的行和至多 $\chi$。有限维非负矩阵上的右端逐项保序，可在任意紧子区间用微分比较（或积分不等式与 Grönwall）上盖原解，得到 (3)。

由 GKS，$G_J$ 可逐项用全格 $G$ 上盖。$G$ 正定且可和，所以 $(G^{*3})(x)\le T$（傅里叶变换非负）；再多两次卷积的上确界至多多乘 $\chi^2$。因此任意物理键 $ij$ 有
$$
 G^{11}_v(i,j)-G_J(i,j)\le \frac{v^2T}{1-v^2\chi^2}.
$$
给定 $C$，先将 $C$ 内的站点作为孤立物理自旋补回 $J\setminus C$。双层的归一化配分函数此时为 $M_{J\setminus C}(v)(\cosh v)^{|C|}$。再在两个副本中同时恢复所有与 $C$ 关联的面内键。每条键恢复时 $\partial_{J_{ij}}\log M_J(v)=2[G^{11}_v(i,j)-G_J(i,j)]$，上界对整个插值有效。键数至多 $6|C|$，每键的改变量至多 $\beta$，故
$$
  0\le\log\frac{M_J(v)}{M_{J\setminus C}(v)}
    \le |C|\left[\log\cosh v+\frac{12\beta v^2T}{1-v^2\chi^2}\right].   \tag{4}
$$
取 $v=c_0/(\chi+T)$，固定 $c_0>0$ 充分小，即有 $v\chi\le1/2$ 且中括号至多 $v/2$。将 (4) 代入 (2) 加号式，再对 $b$ 求和，(3) 给
$$
 \sum_bG_J(0,b)\mathbb E_{0b,0}e^{v|C|/2}
 \le \sum_b[G^{11}_v(0,b)+G^{12}_v(0,b)]\le \frac{\chi}{1-v\chi}.
$$
固定高温取自由盒耗尽：固定 $b$ 的源簇已由单点换源控制直径尾；也可只先计算有界的体积截断，再用 Fatou 和非负求和。此时 $\sum_bG(0,b)=\chi$，因此 $\mathbb E_*[e^{vN/2}-1]\le v\chi/(1-v\chi)$，证明 (1)。原端点若只知 $G_c(x)=(1+|x|)^{-3/2+o(1)}$，则用 $T\le\chi\sum_xG(0,x)^2$ 得 $W=\chi r^{o(1)}$。

## 正则对数分支

取 $\rho\ge2$ 使 $\rho^{3/2}(1+\log\rho)^a\asymp\chi$。$|x|=|x|_\infty$，在 $|x|\le\rho$ 用临界上盖 $C(1+|x|)^{-3/2}(1+\log\rho)^a$。在 $|x|>\rho$ 由 MMS 和内球计数用 $C\chi/|x|^3$。分壳相加得
$$
 \sum_x G(0,x)^{3/2}\le C\chi^{3/2}\rho^{-3/2},
 \qquad T\le\|G\|_{3/2}^3\le C\chi^3/\rho^3
          \le C\chi(1+\log\chi)^{2a}.
$$
中间使用 Young 卷积不等式和 Hölder。这保留热态的真实磁化率，未要求 $\chi/u_r$ 有常数下界。若 $a>0$，三角图上盖仍允许指数矩所需的体积单位大于 $\chi$；通过 (2) 在 $v\asymp 1/\chi$ 控制删簇的实际跨层配分损失，是进一步压缩该单位的具体条件。
