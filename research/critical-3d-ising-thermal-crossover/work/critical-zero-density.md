# 临界温度与高温侧的 Lee–Yang 零点密度

假设临界轴二点满足 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$。用 $k$ 表示所测空间尺度，$\ell=1+\log k$，$\mathfrak n_\beta$ 为每站正虚零点计数，含重数和周期重复。令
$$
 b_k=k^{-9/4}\ell^{-3(2a+1)/4},\qquad
 s_k=k^{-9/4}\ell^{(1-a)/2}.
$$
存在仅依赖该分支常数的 $c,C>0$，使得对每个充分大的 $k$，
$$
             k^3\mathfrak n_\beta([c b_k,C s_k])\ge c.                 \tag{1}
$$
(1) 同时适用于 $\beta=\beta_c$，以及温差 $t=\beta_c-\beta>0$ 满足
$$
 t[1+\log(1/t)]^{2a+1}\le c k^{-3/2}\ell^a                          \tag{2}
$$
的所有充分近临界高温态。尤其 $k\le c' t^{-2/3}(1+\log(1/t))^{-2(a+1)/3}$ 的各个大尺度都可用。在这些尺度上，计数下界为 $c/k^3$。[相关长度处的高温零点计数](zero-transfer.md)仍适用于 (2) 以外的热态尺度。

在精确临界点对 (1) 的上端反解，并用下文的磁化上界，得到积分零点密度的双边估计。记 $L_h=1+\log(1/h)$。对一切充分小的 $h>0$，
$$
 c h^{4/3} L_h^{(2a-2)/3}
 \le \mathfrak n_c((0,h])
 \le C h^{4/3} L_h^{2a+1}.                                           \tag{3}
$$
特别地 $\log\mathfrak n_c((0,h])/\log h\to4/3$。这里取无限体积极限后才令 $h$ 下降。

## 正实场控制零点谱尾

临界计数可由自由盒耗尽定义。每站在长度 $\pi$ 的一个虚场周期内的总质量为一，故这些测度在半轴局部有界；在 $h>0$，配分函数乘积给
$$
 f_\beta(h)=m_\beta(h)/h=2\int (h^2+y^2)^{-1}d\mathfrak n_\beta(y).
$$
正场中的热力学极限与 Stieltjes 变换的唯一性确定零点测度，周期质量界同时控制无穷远尾。根的增键完全单调性给出的每站热迹比较对所有温度都成立：用不交的全等自由盒平铺，恢复盒间铁磁键，再对整图取热力学极限。每个正热时间的核在半轴连续且快速衰减。[增键与零点热迹 (7)–(8)](free-cube-turn.md)

先获得温度一致的正场上盖。高温时 $B_\beta=1+\sum G_\beta^2\lesssim(1+\log(1/t))^{2a+1}$。这来自正则对数上盖、指数尾及端点长度律 $r=t^{-2/3+o(1)}$。Aizenman–Fernández 界给 $m_\beta(h)\le C B_\beta h^{1/3}$。选参考温度 $\beta'=\beta_c-h$，在其上用此界。GHS 给 $\partial_\gamma m_\gamma(h)\le6m_\gamma(h)m'_\gamma(h)\le6m_\gamma(h)^2/h$。从 $\beta'$ 积到 $\beta_c$，得
$$
 1/m_c(h)\ge 1/m_{\beta'}(h)-6 .
$$
因 $m_{\beta'}(h)\to0$，温度单调性遂给 $m_\beta(h)\le m_c(h)\le C h^{1/3} L_h^{2a+1}$，对所有 $\beta\le\beta_c$ 同时成立。特别是 $\mathfrak n_\beta((0,h])\le h m_c(h)$，且零点测度在原点无原子。[高温场界及其来源](first-turn.md) · [热微分不等式](thermal-width-turn.md) · [泡图的对数阶](length-comparison.md)

## 每个空间尺度的自由盒输入

写 $u_k=\sum_{Q_k}G_c(0,x)\asymp k^{3/2}\ell^a$。Lebowitz 热导界给
$0\le G_c(x)-G_\beta(x)\le6\int_\beta^{\beta_c}B_\gamma d\gamma\le C t(1+\log(1/t))^{2a+1}$，与 $x$ 无关。由 MMS 轴比较，$Q_k$ 中任两点间的临界二点至少为 $c k^{-3/2}\ell^a$。于是在 (2) 下，高温二点仍保有此下界的固定比例。将 $I=Q_k$ 放入 $\Lambda=Q_{\lceil Mk\rceil}$，其中 $M$ 为固定大常数。六面镜像比较的误差由六个相距至少 $cMk$的无限格二点控制，每项至多 $C(Mk)^{-3/2}(1+\log(Mk))^a$。先选 $M$，再取大 $k$，即得
$$
 c u_k\le\sum_{y\in I}G_\Lambda(x,y)\le C u_k\qquad(x\in I).
$$
这些估计对精确临界的自由盒也成立。由盒内临界二点上盖，平方和的每根费用至多 $C\ell^{2a+1}$。

令 $N=|\Lambda|\asymp k^3$，$V,U$ 是盒内总磁化的方差和负四阶累积量。[有限图首碰估计的两次矩计算](finite-volume-zero.md)只用上述行和与盒内泡图：端窗取 $I$，相遇站取其固定比例内盒。于是
$$
        V\le C N u_k,\qquad U\ge c N u_k^4/\ell^{2a+1}.
$$
所以 $s_k^2 U\ge c N u_k$。令 $W=N u_k s_k^2\asymp\ell$。如[整盒四阶矩的热迹估计 (3)](zero-transfer.md)，盒中全部正零点 $y_j$ 满足
$$
 \sum_j e^{-\tau(y_j/s_k)^2}\ge c,
 \qquad \tau=c_0\log(2+W).
$$
这里 $c_0>0$ 取充分小的固定值。该有限盒步骤的输入仅为 $V\le CN u_k$ 和 $s_k^2 U\ge cN u_k$。恢复盒间物理键后，体相热迹至少为 $c/N$。

## 体相中截取谱窗

固定足够大的 $T$。对 $v=y/s_k>T$，$(1+v^2)e^{-\tau v^2}\le C e^{-\tau T^2/2}$。利用正场 Stieltjes 公式，体相热迹在此段至多为
$$
 C s_k^2 f_\beta(s_k) e^{-\tau T^2/2}.
$$
乘以 $N$ 后，除指数项外的因子至多为 $C N s_k^{4/3}\ell^{2a+1}\le C\ell^{(5+4a)/3}$。因为 $W\asymp\ell$，选固定 $T$ 已可将这一段压到 $c/(2N)$ 以下。这一步以场 $s_k$ 的有限磁化响应处理精确临界处发散的零场磁化率。

低端 $y\le d b_k$ 的每站质量至多 $C(d b_k)^{4/3}(1+\log(1/(d b_k)))^{2a+1}$。先固定小 $d$，再取大 $k$，即至多 $C' d^{4/3}/k^3$。从剩余热迹扣去这段并用核至多为一，得到 (1)。(3) 的下界来自 $C s_k\le h$ 的最小大整数 $k$，因相邻尺度之比趋一且 $\ell\asymp L_h$。在 (1) 中上下端仍相差对数幂，入口要求的热侧 $H_1/h_0$ 有界子列仍待证明。

## 只有端点幂次时

若只用平方边际分支的 $u_k=k^{3/2+o(1)}$、$B_{\beta_c-t}=t^{-o(1)}$，仍有
$$
 m_c(h)=h^{1/3+o(1)},\qquad \mathfrak n_c((0,h])=h^{4/3+o(1)}.        \tag{4}
$$
正场上界沿用 $\beta'=\beta_c-h$ 的比较。下界直接取临界无限格中的盒磁化 $S=\sum_{Q_k}\sigma$，其方差 $V\asymp k^3u_k$（内半盒下界及固定倍数 MMS 比较）。只在盒内施场时，全盒平均磁化为 $E[S\sinh(hS)]/(|Q_k|E\cosh(hS))$。分子至少为 $hV$，GHS 积分给分母中的 $E\cosh(hS)\le e^{h^2V/2}$。将盒外场从零增至 $h$ 只会增大各站磁化。故当 $h^2 k^3u_k\asymp1$ 时，$m_c(h)\gtrsim h u_k$。随 $h$ 下降总能选这样的整数 $k$，因为 $k^3u_k$ 增长且相邻项之比有统一上界。此时 $k=h^{-4/9+o(1)}$，给出第一式。在正则对数分支上同一计算给 $m_c(h)\gtrsim h^{1/3}L_h^{2a/3}$。

要从磁化的幂次读出原始计数，在 Stieltjes 积分中使用任意 $0<v<h$。对 $y>h$ 有 $(v^2+y^2)^{-1}\le2(h^2+y^2)^{-1}$，从而
$$
 \tfrac12 v^2 [f_c(v)-2f_c(h)]\le \mathfrak n_c((0,h])\le h^2 f_c(h).
$$
取 $v=h^{1+\epsilon}$，则 $f_c(v)/f_c(h)\to\infty$。对每个固定 $\epsilon>0$ 得到下界 $h^{(1+\epsilon)(4/3+o(1))}$，再令 $\epsilon$ 下降即得 (4)。在正则对数分支，(1)–(3) 还限定零点所在的区间及每空间体积的计数。
