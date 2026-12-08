# 在超过热关联长度的大窗中读出非线性磁化率

取三维最近邻、零场无限自由态，$\beta_c/2\le\beta<\beta_c$，$\chi=\sum_xG_\beta(x)$，$\ell=\chi/J_\infty$ 为本单元的二点半质量长度。有界格距处可将 $\ell$ 与 $1+\ell$ 等价使用。写 $U_{n,\beta}$ 为 $n$ 枚自旋的联合累积量，允许站点重复。在原温度和原单位耦合上定义
$$
 g_{2k}(\beta)=\frac{(-1)^{k-1}}{\chi^k\ell^{3(k-1)}}
            \sum_{x_2,\ldots,x_{2k}}U_{2k,\beta}(0,x_2,\ldots,x_{2k}),
 \qquad g_2=1.
$$
$g_4$ 是用 $\ell$ 定长的无量纲四阶重整化耦合。每个固定阶的 $g_{2k}$ 有与温度无关的上界。在任意 $R/\ell\to\infty$ 的联合极限上，通常的归一磁化趋于白噪声。对同一构形的一个增长磁剂量读压力，可以保留 $g_4$，且有如下统一精度。写 $f\ge0$ 为固定非零光滑紧支窗，
$$
 Y_R=(R^3\chi)^{-1/2}\sum_x f(x/R)\sigma_x,\qquad n=(R/\ell)^3 .
$$
对于有界实 $t$，当 $n\ge1$ 时
$$
 \left|\log E_\beta e^{t n^{1/4}Y_R}
       -\tfrac12 t^2 n^{1/2}\operatorname{Var}_\beta(Y_R)
       +\frac{t^4}{24}g_4(\beta)\int f^4\right|
       \le C_{f,t}\big(\ell/R+n^{-1/2}\big).                         \tag{1}
$$
二次项用这枚有限窗的真实方差。下文同样在一份压力上读出任一固定阶的 $g_{2k}$，并将四阶的读数传回对应宽度的精确临界态。[全格二点的热尾界 (9)](near-critical-pointwise-correlation.md)

## 有长磁腿的累积量

对 $D=\max_{i,j}|x_i-x_j|_\infty$，每个 $k\ge1$ 存在 $a_k>0$、$C_k<\infty$，使
$$
 \sum_{x_2,\ldots,x_{2k}} e^{a_k D/\ell}|U_{2k,\beta}(0,x_2,\ldots,x_{2k})|
     \le C_k\chi^k\ell^{3(k-1)}.                                    \tag{2}
$$
先在有限自由图证明点态不等式。将 $2k$ 个标签分成非空的 $A,B$ 两组，两组的所有跨距至少为 $D/(2k)$。当 $D>0$ 时，把距离严格小于该数的标签连边，图不连通，否则直径至多 $(2k-1)D/(2k)$。当 $D=0$ 时直接用 Wick 配对上盖。在任意标签子集 $H$ 中令 $H_A=H\cap A,H_B=H\cap B$，$m_H=E\prod_{i\in H}\sigma_{x_i}$。对偶数 $|H|$，开关原理给
$$
 0\le m_H-m_{H_A}m_{H_B}
 \le\sum_{i\in H_A,\,j\in H_B} G_\beta(x_i-x_j)
      \sum_{\pi\,\text{配对 } H\setminus\{i,j\}}\ 
                  \prod_{uv\in\pi}G_\beta(x_u-x_v).                  \tag{3}
$$
确实，在源为 $H$ 和无源的两份电流并图中，乘积项保留每个分量含偶数个 $H_A$ 标记的事件。其补集的一个分量必同时含奇数个 $H_A,H_B$ 标记。对其中的一对 $i,j$ 作并合上盖，再将 $i,j$ 的源从第一份流换到第二份，含原权的连通概率恰为 $G_{ij}m_{H\setminus\{i,j\}}$。余下偶矩用 Wick 上盖。有限图中的 $G$ 取该图二点，最终从上用无限 $G_\beta$ 支配。奇数 $|H|$ 的两个原项均为零。同站多标签先按奇偶消去；偶数次的多余标签可就地配对，权 $G(0)=1$。两组有正间距时，同站标签必属于一组。[随机电流开关与四端联系](https://arxiv.org/html/2404.05700v2#S2.SS1)

在联合累积量的分拆公式中把每个 $m_H$ 替成 $m_{H_A}m_{H_B}$。替换完的表达式是两组独立时的混合累积量，等于零。对每个乘积逐项作差，使用 (3)，其余的原矩与替换矩皆以 Wick 展开上盖。故 $|U_{2k}|$ 由所有完整配对中**含一条长度至少 $D/(2k)$ 的腿**的乘积和乘 $C_k$ 上盖。固定第一个标签在零。若 $m\ell\le D<(m+1)\ell$，对每个配对另取 $k-1$ 枚自由起点，它们均在原点的 $(m+1)\ell$ 盒内，共花 $C_k[(m+1)\ell]^{3(k-1)}$。每条腿的终点相对该起点独立求和至多 $\chi$。指定的长腿只付 $C\chi e^{-c m/(2k)}$，这是原二点尾和 (9)。对可能的长腿求和并取足够小 $a_k$ 后，(2) 的指数加权壳和收敛。

## 从一份真实压力读单个系数

由平移不变性，将所有格点的一起平移提出来。格上 $R^{-3}\sum_z\prod_{j=1}^{2k}f((z+x_j)/R)$（$x_1=0$）与 $\int f^{2k}$ 的差至多 $C_{f,k}(1+D)/R$。这是由有界一阶导数、第一枚窗的紧支撑及 Riemann 求和得到的上盖。用 (2) 支付位移一阶矩，得对任意固定阶
$$
 n^{k-1}\kappa_{2k}(Y_R)
    =(-1)^{k-1}g_{2k}(\beta)\int f^{2k}+O_{f,k}(\ell/R).           \tag{4}
$$
均匀界也给 $\operatorname{Var}_\beta Y_R=\int f^2+O_f(\ell/R)$ 及
$|\kappa_{2k}(Y_R)|\le C_{f,k}n^{1-k}$。混合窗可极化，Wick 界给矩确定的白噪声极限；分布紧性也可由 $\operatorname{Var} Y_R(f)\le R^{-3}\sum_x |f(x/R)|^2$ 和标准 Schwartz 空间特征泛函判据得到。

固定 $k\ge2$。以 $h=t n^{(k-1)/(2k)}$ 作用于 $Y_R$，在 $\log E e^{hY_R}$ 中减去 $j=1,\dots,k-1$ 的真实有限窗项 $h^{2j}\kappa_{2j}(Y_R)/(2j)!$。余下量为
$$
 \frac{(-1)^{k-1}t^{2k}}{(2k)!}\,g_{2k}(\beta)\int f^{2k}
       +O_{f,k,t}\big(\ell/R+n^{-1/k}\big).                         \tag{5}
$$
正窗的 Lee–Yang 乘积把对数写为一项二次式加 $\sum_j\log(1+s_j h^2)$，$s_j\ge0$。对 $u\ge0$，$\log(1+u)$ 截到 $u^k$ 的绝对余项至多 $u^{k+1}/(k+1)$，可从余项导数积分。故这里的余项至多 $|h|^{2k+2}|\kappa_{2k+2}(Y_R)|/(2k+2)!$，由 (2) 为 $O(n^{-1/k})$。代入 (4) 即得 (5) 及 (1)，并容许任意固定阶的热非线性耦合仍随 $\beta$ 漂移。[原正源 Lee–Yang 表示](../input/README.md#本路线原稿)

## 将远大于热长度的压力取回临界格宽

取本题的光滑正参考窗 $\psi$，在 $r=\ell$ 用各自温度的方差归一。记 $d_{\beta,r}=-\kappa_{4,\beta}(\sum\psi(x/r)\sigma_x)/\operatorname{Var}_\beta(\sum\psi(x/r)\sigma_x)^2$，$u_r=\chi_r(\beta_c)$，$v=\chi(\beta)/u_\ell$。统一有
$$
 c\,d_{\beta,\ell}\le g_4(\beta)\le
 C\,d_{\beta,\ell}[1+\log^+(1/d_{\beta,\ell})]^9,qquad
 d_{\beta_c,\ell}\ge c\,v^2 d_{\beta,\ell}.                          \tag{6}
$$
第一式左侧以四点的逐点同号为据，对有界紧窗只留一个自由平移，窗的未归一缺口至多 $C\ell^3$ 乘 $-\sum U_4(0,x_2,x_3,x_4)$。原同温方差与 $\ell^3\chi$ 可比，由半质量半径定理及定倍比较。反向为估计热耦合，先把固定在零的第一端扩大为边长约 $\ell$ 的原点盒内的均匀第一端，按平移不变性付 $C\ell^{-3}$。直径 $D\le K\ell$ 的其余三端可分别放入各 $C(1+K)^3$ 个尺度 $\ell$ 的盒。每个盒指示可由参考窗的合适格平移乘常数支配，亦可先选小一点的共同盒宽以保证正平台。四槽 Cauchy–Schwarz 给这四盒的未归一缺口至多 $C d_{\beta,\ell}(\ell^3\chi)^2$。所以短距部分对 $g_4$ 的贡献至多 $C(1+K)^9 d_{\beta,\ell}$，长距由 (2) 至多 $C e^{-a_2K}$。取 $K\asymp1+\log^+(1/d_{\beta,\ell})$ 即得。[四槽不等式及平移窗](scale-averaged-fourth-response.md#四源的尺度求和) · [半质量半径](near-critical-susceptibility-radius.md)

Camia–Jiang–Newman 的逐边单调性给 $-U_{4,\beta}\le -U_{4,\beta_c}$，包括重复标签；可先在有限自由盒作比较，再取盒极限。于是真实临界窗的未归一缺口至少为冷窗的值。临界方差与 $\ell^3u_\ell$ 可比，给 (6) 后式。该单调性定理的证明应连同作者的勘误采用。[原定理](https://arxiv.org/abs/2207.12247) · [修正证明](https://arxiv.org/abs/2611.09151)

例如沿任一 $\beta_j\uparrow\beta_c$，若用 (1) 读出的 $g_4(\beta_j)$ 与磁化率比 $v_j$ 均有正常数下界，则题面的真实临界场在 $R_j=\ell_{\beta_j}$ 的每枚聚点都是非高斯场。反之，若临界场沿这些宽度趋于高斯且 $v_j$ 有正下界，则 (1) 的四次压力修正必须趋零。用热窗自身规范，$g_4(\beta_j)\to0$ 等价于每枚 $\ell_{\beta_j}$ 尺度的聚点都是高斯：紧性来自同温方差及 Wick 上盖，(6) 与参考窗平移、四槽界、Lee–Yang 公式将固定窗零缺口传到一切源。是否在真实温度列上同时满足上述两个正常数下界，以及相应临界非高斯律是否唯一，是仍须支付的原模型估计。
