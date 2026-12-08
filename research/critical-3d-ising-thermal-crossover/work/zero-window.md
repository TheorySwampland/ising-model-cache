# 正比例临界场尺度上的定宽零点窗

设临界轴二点满足 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$。写 $f_c(h)=m_c(h)/h$、$L_h=1+\log(1/h)$。对每个 $0<\rho<2/3$ 都可固定 $0<\eta<1$ 和一组场强 $\mathcal H\subset(0,1)$，使每个 $h\in\mathcal H$ 上都有
$$
 \mathfrak n_\beta((\eta h,h])\asymp h m_c(h)
                   \gtrsim h^{4/3}L_h^{2a/3},
 \qquad 0\le (\beta_c-\beta)f_c(h)\le 1/72.                         \tag{1}
$$
这里 $\mathfrak n_\beta$ 是热力学极限中每站正虚场零点测度，含重数和周期重复。式 (1) 包括精确临界温度。与已知全尺度累计下盖 $h^{4/3}L_h^{(2a-2)/3}$ 比，这些场强将对数幂提高了 $2/3$，零点还落在同一个固定倍数区间。场强集合有以下局部密度：若 $Y>X$ 充分大且 $Y-X\ge C_\rho\log(2+Y)$，则
$$
 \big|\{x\in[X,Y]:e^{-x}\in\mathcal H\}\big|\ge\rho(Y-X).            \tag{2}
$$
竖线表示对数场轴上的 Lebesgue 长度。$\eta,C_\rho$ 可依赖 $\rho$ 和分支常数，与温度及所测区间无关。[所有尺度的临界累计密度与磁化界](critical-zero-density.md)

## 磁化率在多少场尺度上增长

令 $q(x)=\log f_c(e^{-x})$。Stieltjes 正测度表示保证 $f_c$ 随场减小，磁化的场导数非负又使
$$
                 0\le q(x+s)-q(x)\le s\qquad(s>0).
$$
临界的盒方差磁化下界与正场上界给 $c h^{1/3}L_h^{2a/3}\le m_c(h)\le C h^{1/3}L_h^{2a+1}$，故 $q(x)=2x/3+O(\log(2+x))$。对固定 $s>\log 4$，挑选满足 $q(x+s)-q(x)\ge\log 4$ 的 $x$，以相应 $e^{-x}$ 定义 $\mathcal H$。在长区间上积分增量，得
$$
 \int_X^Y [q(x+s)-q(x)]\,dx
   =\int_Y^{Y+s}q(x)dx-\int_X^{X+s}q(x)dx
   \ge s\big[\tfrac23(Y-X)-C\log(2+Y)-s\big].
$$
被选点的增量至多为 $s$，其余至多为 $\log4$。因此被选比例至少为
$$
 \frac{2/3-(\log4)/s-C\log(2+Y)/(Y-X)-s/(Y-X)}
      {1-(\log4)/s}.
$$
先使固定 $s$ 足够大，再取 (2) 中的 $C_\rho$ 足够大，即得所要求的任意 $\rho<2/3$。若仅有平方边际幂次，则 $q(x)=2x/3+o(x)$，同一论证仍给所选对数场的下渐近密度至少 $\rho$，也适用于 $Y-X\ge cY$ 的滑动长区间。

## 在同一场窗传到真实高温态

取 $h\in\mathcal H$、$v=e^{-s}h$，所以 $f_c(v)\ge4f_c(h)$。固定 $v$ 时，GHS 和热 GHS 不等式给 $0\le\partial_\gamma m_\gamma(v)\le6m_\gamma(v)^2/v$。积分至临界再取极限，
$$
  \frac1{f_\beta(v)}\le \frac1{f_c(v)}+6(\beta_c-\beta).
$$
故在 (1) 的温区内，$f_\beta(v)\ge3f_c(h)$，而 GKS 给 $f_\beta(h)\le f_c(h)$。[正场的温度比较](critical-zero-density.md)

在 Stieltjes 积分 $f_\beta(v)=2\int(v^2+y^2)^{-1}\,d\mathfrak n_\beta(y)$ 中，$y>h$ 的贡献不超过 $2f_\beta(h)$。于是
$$
 \mathfrak n_\beta((0,h])\ge
 \tfrac12 v^2[f_\beta(v)-2f_\beta(h)]\ge\tfrac12 e^{-2s}h^2 f_c(h).
$$
小端 $y\le\eta h$ 的质量至多 $\eta h\,m_\beta(\eta h)\le\eta h\,m_c(h)$。取 $\eta=e^{-2s}/4$，扣去小端即得 (1) 的下界。上界由 $\mathfrak n_\beta((0,h])\le h\,m_\beta(h)\le h\,m_c(h)$ 得到。只有平方边际幂次时，定宽窗的双边量级仍是 $h m_c(h)=h^{4/3+o(1)}$。这里使用的每个场窗都能在同一温区的实际体相测度中读取；结论尚未把匹配场 $h_0(\beta)$ 放进所选集合及温区。

## 接近全对数密度的高温温差

令 $t=\beta_c-\beta>0$，由 $f_c(b(t))=(72t)^{-1}$ 定义临界实场读数 $b(t)$。在 $t$ 充分小时它唯一存在，因为 $f_c$ 的 Stieltjes 测度非零，且 $f_c(h)\to\infty$ 于 $h\downarrow0$。对任意 $0<\varepsilon<1$，存在一组真实高温温差，其在 $\log(1/t)$ 轴上的下渐近密度至少 $1-\varepsilon$。对集合中的每个充分小的 $t$ 都有某个 $w$ 满足
$$
 c_\varepsilon b(t)\le w\le C_\varepsilon b(t),\qquad
 D_{f_\beta}(w)-D_{f_\beta}(2w)\ge c_\varepsilon/t,\qquad
 H_1(\beta)\le w,\qquad D_f(w)=f(w)-f(2w).                           \tag{3}
$$
只有平方边际幂次时 (3) 已成立。正则对数分支上
$b(t)\le C t^{3/2}(1+\log(1/t))^{3a+3/2}$，由 $f_c$ 的上盖及 $\log(1/b(t))\asymp\log(1/t)$ 得到。因此在该组温差上同式给 $H_1$ 上界。这是按实际温差及临界实场读数给出的估计；已有按本温度 $\chi$ 给出的全温度上界也可同时使用。[全温度首次转折界](first-turn.md)

取整数 $N$ 使 $s=N\log2$ 足够大，将 $x=\log(1/h)$ 轴从固定起点起分为宽 $s$ 的相邻段。若一段的 $q$ 增量至少 $\log4$，记该段场区间为 $[v,h]$，有 $v=2^{-N}h$。对所有 $t f_c(h)\le1/72$，上述温度比较给 $F=f_\beta(v)\ge3 f_c(h)$ 及 $f_\beta(h)\le F/3$。从 $v$ 到 $h$ 的 $N$ 个二幂步中有一个差分 $d_i=D_{f_\beta}(2^i v)\ge2F/(3N)$。接下来的 $4N$ 个差分中必有某个 $d_j\le d_i/2$，否则它们的和大于 $4F/3$，超过 $v$ 以后的剩余总预算 $F$。从 $i$ 到 $j$ 望远镜求和，某个 $i\le k<j$ 满足 $d_k-d_{k+1}\ge d_i/(8N)\ge F/(12N^2)$。取 $w=2^k v$ 即得一次有定量余量的下降，并且 $v\le w\le 2^{4N}h$。

每个选中段覆盖的温差取为满足 $b(t)\in[v,h]$ 的全部 $t$。这时 $t f_c(h)\le1/72$，又因 $f_c(v)\le 2^N f_c(h)$，故 $f_c(h)\ge (72\,2^N t)^{-1}$。于是 $w$ 与 $b(t)$ 相差至多依赖 $N$ 的固定倍数，且上段的差分余量至少为 $c_N/t$，得到 (3)。

在 $\log(1/t)=\log72+q(x)$ 坐标，每个未选段的长度小于 $\log4$。截至 $x=X$ 所损失的总长度至多为 $(X/s+O(1))\log4+O(s)$，最后一项覆盖截断的末段；坐标总长度为 $2X/3+o(X)$。故所损失的上渐近比例至多 $3\log4/(2s)=3/N$。取 $N\ge3/\varepsilon$ 即得声称的下渐近密度。此处选择了温度集合，并未假设 $H_1$ 随温度单调。

## 固定二幂网格上的三场下降

还可将见证场预先固定为 $h_j=2^{-j}$，在该点直接比较 $h_j,2h_j,4h_j$。令 $F_j=f_c(h_j)$，$d_j=F_j-F_{j-1}$，固定小数 $e>0$。这里 $F_j\le2F_{j-1}$，$d_j\le4d_{j-1}$，后式由逐频率的 Lee–Yang 差分核比得到。置 $w_j=d_j+eF_j$，有 $w_j\le4w_{j-1}$。若 $d_j-d_{j-1}<e^2 F_j$，则 $w_j-w_{j-1}<e^2 F_j+e d_j=e w_j$。用 $\log_2 w_J=2J/3+o(J)$ 累加其对数增量，即得
$$
 \liminf_{J\to\infty}\frac1J\#\{j\le J:d_j-d_{j-1}\ge e^2F_j\}
 \ge \frac{2/3-b}{2-b},\qquad b=-\log_2(1-e).
$$
右端可随 $e\downarrow0$ 接近 $1/3$。对每个选中的 $j$，取 $t\in[\eta/F_j,\eta/F_{j-1}]$、$\eta=e^2/200$。由 $f_c(y)-f_\beta(y)\le6t f_c(y)^2$，在三个场上各自与临界读数之差至多 $12\eta F_j$。故在整个温差区间，
$$
 D_{f_\beta}(h_j)-D_{f_\beta}(2h_j)\ge(e^2-48\eta)F_j .
$$
这些温差区间内部不交；每个的对数长度至少为 $-\log(1-e^2)$，总温差轴长度到第 $J$ 点为 $(2J/3)\log2+o(J)$，因此覆盖正下密度的温差。每个此类 $t$ 还有 $\mathfrak n_\beta([c_e h_j,2h_j])\ge c_e h_jm_c(h_j)$：在上述三场差的 Stieltjes 表示中，仅 $y<2h_j$ 给正贡献，其单频率贡献至多 $2/h_j^2$，低端 $y\le c_e h_j$ 可以前述 $c_e h_jm_c(h_j)$ 的小端估计扣除。
