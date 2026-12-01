# 单个镜像四点与宏观时间近守恒的钟方向

用[原两副本的字符热桥](clock-orbit-spectrum.md)的 $a,b=Ca,s=a+b,j=a-b$ 和 $T=e^{-H}$。整数热时间的 $a_n,b_n$ 在当前层的字符基逐项非负。固定一个时间 $N$，
$$
 Z=\|s_N\|^2,\qquad \ell=\frac{4\langle a_N,b_N\rangle}{Z},\qquad
       \mathcal M=\frac{2\|s_{\lfloor N/2\rfloor}\|^2}{Z}.
$$
把热时间和真实时间同时写为
$$
 A_k(z)=\frac{(T^{N(1+z)}a)(k)}{\sqrt Z},\qquad
 B_k(z)=\frac{(T^{N(1+z)}b)(k)}{\sqrt Z}.
$$
$k$ 是一个切片上的完整字符记录。对半平面 $\Re z>-1/2$ 中任一固定非空紧集 $K$，存在只依赖 $K$ 的 $C,c,\theta>0$，使
$$
 \sum_k\ \sup_{z\in K}|A_k(z)|\,\sup_{w\in K}|B_k(w)|
        \le C\mathcal M\left[(\ell/\mathcal M)^\theta+e^{-cN}\right]=:\eta .
 \tag{1}
$$
此处两个复时间可完全独立。只用指定 $N$ 的原累积量；其余整数时间只使用正热振幅和转移半群。

## 逐个字符分出一份在整段时间中都小的热振幅

固定 $d=1/64$ 和 $I=[-d,d]$。对所有 $x\in I\cap N^{-1}\mathbb Z$，
$$
           A_k(x)B_k(-x)\ge0,\qquad \sum_k A_k(x)B_k(-x)=\ell/4.
 \tag{2}
$$
第二式来自半群和实对称性，正是同一个 $2N$ 桥。在 $\Re z\ge-1/2$ 两份向量的范数都至多 $\sqrt{\mathcal M}$，因为 $|a_{\lfloor N/2\rfloor}|,|b_{\lfloor N/2\rfloor}|\le s_{\lfloor N/2\rfloor}$。取开矩形 $D_0,D_1$，使 $\{|z|\le1/4\}\cup K\subset D_0\Subset D_1\Subset\{\Re z>-1/2\}$。对 $A_k$ 在 $\partial D_1$ 的 $L^2$ 范数乘固定常数得 $P_k$，同样定义 $Q_k$。Cauchy 公式及 Cauchy–Schwarz 给
$$
 |A_k(z)|\le P_k,\quad |B_k(z)|\le Q_k\quad(z\in D_0),\qquad
        \sum_k P_kQ_k\le C_K\mathcal M .
$$
略去 $P_kQ_k=0$ 的项。令 $\gamma_k$ 为在 $I$ 的所有这些格点上 $A_k(x)B_k(-x)/(P_kQ_k)$ 的平均，故 $\sum P_kQ_k\gamma_k=\ell/4$。至少一半格点乘积不超过 $2\gamma_k$。其中至少四分之一原格点，满足以下两个条件之一且选项相同，即 $|A_k(x)|/P_k\le\sqrt{2\gamma_k}$ 或 $|B_k(-x)|/Q_k\le\sqrt{2\gamma_k}$。由于 $I$ 对称，这给出一个有界全纯函数及其至少 $c_0N$ 个小值格点。

写该函数为 $f$，格点上的小界为 $b$。若 $1\le n\le c_1N$，从这些格点依次每隔相同数目抽取，可以选出 $n+1$ 个 $x_0<\cdots<x_n$，满足 $x_{j+1}-x_j\ge c_2/n$。有界 $N$ 直接调常数。对 $|z|\le2d$ 作 Lagrange 插值，以 $|\zeta|=1/4$ 的 Cauchy 公式写余项。插值基在 $x_i$ 的分母至少 $(c_2/n)^n i!(n-i)!$，所有分子因子至多 $3d$，故
$$
 \sup_{|z|\le2d}|f(z)|\le b e^{C_1 n}
       +C_2\left[\frac{3d}{1/4-d}\right]^{n+1}.
 \tag{3}
$$
取 $n$ 为 $\min(c_1N,c_3\log(1/b))$ 的整数部，$c_3>0$ 足够小；对大的 $b$ 用平凡界。由 (3)，小圆盘上 $\sup|f|\le C(b^{\theta_1}+e^{-c_4N})$。在 $D_0$ 中挖掉更小同心闭圆盘，两常数定理把该小界传至 $K$，因为内圆盘在其余紧区域的谐测度有正下界。在每个 $k$，两个函数中已有一份在整个 $K$ 上小，另一份仍用自己的包络，故
$$
 \sup_K|A_k|\ \sup_K|B_k|
        \le C P_kQ_k(\gamma_k^\theta+e^{-cN}) .
$$
用 $0<\theta<1$ 和加权 Hölder 对 $k$ 求和，得到 (1)。论证允许不同字符选择不同的小振幅，并将每个选择固定于整个 $K$。

## 同一张快照读出近守恒的方向

取 $K$ 包含 $0$ 和 $\{it: |t|\le T_0\}$。在每个二点 $C$ 轨道比较 $p_k=\sup_K|A_k|,\ q_k=\sup_K|B_k|=p_{Ck}$。定义实对角算子 $J$ 为在 $p_k>q_k$ 时取 $+1$、在 $p_k<q_k$ 时取 $-1$；平局在各二点轨道任取相反符号，$C$ 不动点取零。于是 $CJC=-J,\ \|J\|\le1$，且有同一估计
$$
 \sup_{z\in K}\frac1{\sqrt Z}
   \left(\|J s_{N(1+z)}-j_{N(1+z)}\|
        +\|J j_{N(1+z)}-s_{N(1+z)}\|\right)\le 4\sqrt\eta.
 \tag{4}
$$
在非固定轨道的每一坐标，两个误差的绝对值都至多 $2\min(p_k,q_k)\sqrt Z$；不动点上 $A_k=B_k$，也满足此界。用 $\sum\min(p_k,q_k)^2\le\sum p_kq_k$ 即得。随时间演化后再读出同一个 $J$，因酉性有
$$
 \sup_{|t|\le T_0}\frac{\|[e^{-itNH},J]s_N\|+\|[e^{-itNH},J]j_N\|}{\sqrt Z}
                  \le 8\sqrt\eta .
 \tag{5}
$$
$J$ 只依赖当前完整字符记录，一次选取对整段真实时间有效。因而若能证明所有这种对角 $C$ 奇方向在 (4) 的时间零交织误差与 (5) 的真时间交换子中必有一项为常数量级，就能从 (1) 反推一个固定热时的磁非高斯下界。

## 同一热时的完整原能谱

由 (1)，对任意完整字符对角收缩 $D$、$z,w\in K$，
$$
 \frac1Z\left|\langle s_{N(1+z)},D s_{N(1+w)}\rangle
      -\langle j_{N(1+z)},D j_{N(1+w)}\rangle\right|\le4\eta .
 \tag{6}
$$
在稍大紧窗用逐字符的 Cauchy 导数界，同一估计带一个阶数常数也适用于两侧任意固定次 $(NH)$ 插入。特别在 $\mathcal M$ 有界、$N\to\infty$ 时，单个 $\ell\to0$ 强迫 $s_N$ 与 $j_N$ 的全部固定阶缩放能量矩相同至 $o(Z)$。取 $D=1,\ z=0,\ w=it$，得到两份归一化能量测度在每个固定紧时间窗的特征函数一致趋近；热缓冲还给能量的指数紧性。因此两份测度在任意共同收敛的子列有相同的弱极限，对任意固定有界连续能窗都相同。每个两边界在极限测度中无原子的固定区间也适用。

这里 $i j_N=Y\otimes\Omega-\Omega\otimes Y$ 的能谱就是原单副本偶激发 $Y$ 的谱；$s_N=v_f\otimes v_g+v_g\otimes v_f$ 的谱是两枚原奇磁激发的对称张量谱。任一固定光滑宏观能窗上可证的常数质量差，因而直接排除该尺度的单个小镜像累积量。这个结论同时允许以 $D$ 读出整张截面的横场占据记录，或以 (5) 检验能谱差能否藏在一个近守恒的方向中。原三维宏观宽度的谱差额或方向衰减仍有待建立。

## 所有带符号磁探针可共用一份方向

允许正端源依赖标签 $i$，例如每个 $i$ 指定两个真实磁格点。取权 $w_i\ge0$，
$a=\sum_iw_i a_i,\ b_i=Ca_i,\ b=Ca$，仍以这些混合端的 $Z,\ell$ 归一。定义
$$
 \mathcal M_*=\frac{4}{Z}\left(\sum_iw_i\|(a_i)_{\lfloor N/2\rfloor}\|\right)^2.
$$
将 (1) 的右边改成 $\eta_*=C_K\mathcal M_*[(\ell/\mathcal M_*)^\theta+e^{-cN}]$。可取同一个 $J$，使 (4) 的误差对全部这类热源之和都至多为 $4\sqrt{\eta_*}$，
$$
  S=\sum_i c_i(s_i)_{N(1+z_i)},\qquad
  Y'=\sum_i c_i(j_i)_{N(1+z_i)},\qquad
     |c_i|\le w_i,\quad z_i\in K .
$$
确实，对每个 $i,j,k$ 将第一节施于 $(A_{i,k},B_{j,k})$，仍以同一个 $\sqrt Z$ 归一。小值来自此对源在 (2) 的非负乘积。乘 $w_iw_j$ 后，全部格点平均的和恰为 $\ell/4$，全部包络乘积之和至多 $C_K\mathcal M_*$。一次加权 Hölder 给 $\sum_k p_k q_k\le\eta_*$，其中 $p_k=\sum_i w_i\sup_K|A_{i,k}|,\ q_k=p_{Ck}$。按比较 $p_k,q_k$ 选方向后，对任何允许的系数和时间，在其错误方向上的振幅逐点都受 $\min(p_k,q_k)$ 控制。这个界与源标签数目无关。若集合和权在某群横向几何对称下不变，则 $p,q$ 也不变；在全部平局上取 $J=0$，所得读数同时具有这些几何对称及 $C$ 奇性。

例如所有磁格点都在固定 $O(N)$ 横向区域，圆柱在该区的 $N/2,N,2N$ 热二点均与同一 $q(N)$ 可比，则 $\|(a_i)_{\lfloor N/2\rfloor}\|\le Cq(N)$，$\sqrt Z\ge c q(N)\sum_iw_i$。这由对称奇磁张量的两种正配对直接得到，因此 $\mathcal M_*$ 一致有界。一个抹平的镜像磁四点若很小，就须容许相同的真实字符方向控制全部由该正权支配的带符号磁探针，包括磁端依位置而改变真实时间的探针。
