# 镜像磁四点对真实能量交换子的约束

在[双 Ising 正热桥](clock-orbit-spectrum.md)的记号中，取两个算符范数至多一的 $A,D$，分别支撑于单层的有限点集 $B_A,B_D$。也允许依外部字符作任意对角控制。要求各自保总钟荷，例如
$$
 A_{xy}=\Re(\phi_x\bar\phi_y)
        =\tfrac12(\sigma_x\sigma_y\otimes1+1\otimes\sigma_x\sigma_y).
$$
取 $M\le\lfloor N/2\rfloor$ 的原自由热缓冲，以前文的 $h_{B}$ 和 $d_B=4^{|B|}$ 记 $J_B=\sqrt{d_B}/h_B$。令
$$
 \mathcal M=\frac{2\|s_{\lfloor N/2\rfloor}\|^2}{Z},\qquad
 \delta=\frac{J_{B_A}J_{B_D}\ell}{\mathcal M}+\frac1N,\qquad
 L=\log(2+1/\delta).
 \tag{1}
$$
若 $B_A,B_D$ 分别为一条单位键，$J_B$ 只依赖 $\beta$，两键的间距可任意。在原正腿的热时间 $N/2,N$ 二点可比较时，$\mathcal M$ 有统一上界。特别地，横向探针直径及间距 $O(N)$，对应自由截面两点与全格的 $N$ 尺度二点可比、该二点在固定倍数上加倍时，从原文式 (7) 的两种正配对即得这个结论。

令 $\alpha_t(A)=T^{-it} A T^{it}$。给定 $\Psi\in C_c^\infty(\mathbb R^2)$，两时间可在两个预定独立的宏观紧窗取值。对任意 $m>0$ 有
$$
 \frac1Z\left|\int\Psi(t_1,t_2)
       \left(\langle s_N,[\alpha_{Nt_1}(A),\alpha_{Nt_2}(D)]s_N\rangle
            -\langle j_N,[\alpha_{Nt_1}(A),\alpha_{Nt_2}(D)]j_N\rangle\right)
                                  dt_1dt_2\right|
 \le C_{\Psi,m}\mathcal M L^{-m}.
 \tag{2}
$$
常数使用窗的位置、大小及有限阶导数，与截面、$N$、磁端和两次读数的能谱无关。两个单独的算符次序分别服从同一界。有限 $N$ 即可测量 (2) 左边；频率分辨的读数可把固定宏观频率相位乘入 $\Psi$。

## 正热缓冲逐次消去局部插入

任意整数 $n\ge M$、正字符向量 $w$，缓冲后的 $v=T^nw$ 在每份局部荷纤维内满足 $\min v\ge h_B\max v$。若 $A$ 如上且支撑于 $B$，记 $|A|_{\rm ent}$ 为逐矩阵元取绝对值。每行的绝对值和至多 $\sqrt{d_B}$，且只连通同一纤维，故
$$
                    |A|_{\rm ent}\,v\le J_B v
 \tag{3}
$$
逐项成立。令 $n_0,n_1,n_2$ 为非负整数，和为 $2N$，$n_2\ge M$。在
$\langle a,T^{n_0}A T^{n_1}D T^{n_2}b\rangle$
中从右至左使用两次 (3)；转移矩阵逐项非负，于是该式绝对值至多 $J_{B_A}J_{B_D}\langle a,T^{2N}b\rangle$。交换 $a,b$ 仍成立。两交叉项的两倍就是 $s$ 与 $j$ 热读数之差，因此两次测量只花原来的 $4U$。

## 各自有序的半条带

考虑
$$
 B(u,v)=T^{N(1-u-v/2)} A T^{Nv} D T^{N(1+u-v/2)},\qquad
 F(u,v)=\frac{\langle s,B(u,v)s\rangle-\langle j,B(u,v)j\rangle}{Z}.
$$
变量 $u$ 是两端的中心移动，$v$ 是它们之间的间距。在 $|\Re u|<1/4,\ 0<\Re v<1/3$ 两端热时间大于 $N/2$。用 $\|T^{it}\|=1$ 及 $|j_{\lfloor N/2\rfloor}|\le s_{\lfloor N/2\rfloor}$ 得 $|F|\le\mathcal M$。矩阵在有限截面严格正定，从而时间复幂全纯。

在紧实矩形 $|u|\le1/8,\ 1/8\le v\le1/4$ 内、使上式三个热时间均取整的点，有 $|F|\le J_{B_A}J_{B_D}\ell$。三段整数约束在该二维矩形给网距 $O(1/N)$ 的格子；在略小的矩形上 Cauchy 一阶导数界是 $C\mathcal M$，所以整个略小矩形满足 $|F|\le C\mathcal M\delta$。下文固定任意其中一个内矩形 $I_u\times I_v$。有界 $N$ 或 $\delta$ 大于一个固定正常数的情形直接吸收到 (2) 的常数。

对每个实 $v\in I_v$，在 $u$ 条带沿 $I_u$ 裂开；两常数定理把小界传至 $u=ih$、$|h|\le T_0$，其谐测度在这一紧集有正下界。再固定 $u=ih$，在 $v$ 右半条带沿 $I_v$ 裂开。对于 $|t|\le T_0$、$0<c<c_0<\min I_v$，该段在 $c+it$ 的谐测度至少为 $\kappa_{T_0}c$。为见后式，在 $x=c_0,\ |y|\le T_0+1$ 的谐测度有正常数下界 $b$；在 $0<x<c_0,\ |y|<T_0+1$ 用边界比较函数 $b\sinh(ax)\cos(ay)/\sinh(ac_0)$，其中 $a=\pi/(2(T_0+1))$。于是
$$
             |F(ih,c+it)|\le C\mathcal M\exp(-\kappa_{T_0}cL).
 \tag{4}
$$
两实时间的相对差可以任意一正一负。另一个算符次序须交换 $A,D$ 后按自己的正间距重作上述论证。

## 独立的紧真时间窗

写 $t_1=h+t/2,\ t_2=h-t/2$，令 $\psi(h,t)=\Psi(t_1,t_2)$。固定 $h$ 后，定义 $I_h(c)=\int\psi(h,t)F(ih,c+it)\,dt$。全纯性和分部积分给
$$
 I_h^{(k)}(c)=i^k\int\partial_t^k\psi(h,t)F(ih,c+it)\,dt.
$$
在 $c$ 点 Taylor 展开回 $0$，前 $n$ 项用 (4)，余项用 $|F|\le\mathcal M$，其绝对值以 $\mathcal M c^n\|\partial_t^n\psi(h,\cdot)\|_1/n!$ 控制。取 $c=(n+2)\log(2+L)/(\kappa_{T_0}L)$，对充分大 $L$ 它落在所需区间内。积分 $h$ 后误差至多 $C_{\Psi,n}\mathcal M[\log(2+L)/L]^n$。任选 $n>m$ 即得 (2)。特别地，可以对紧窗内支撑完全分离的两个算符分别平滑，无须为中间能量加截止。

若相对时间方向的导数满足
$\|\partial_t^n\psi\|_1\le K B^n(n!)^\sigma,\ \sigma>1$，
则取 $n$ 为一个充分小的固定数乘 $c^{-1/(\sigma-1)}$ 的整数部。Taylor 多项式各系数的积分总和有界，余项 $O(K\mathcal M\exp[-b c^{-1/(\sigma-1)}])$。平衡 (4) 的指数，得到 $C K\mathcal M\exp(-b' L^{1/\sigma})$。常数可依赖支撑和 Gevrey 指标。

## 原单副本的能量响应

若 $A,D$ 均取上面的键能量平均，则双副本交换子准确为
$$
 \tfrac14(K\otimes1+1\otimes K),\qquad
 K=[\alpha^{(1)}_{Nt_1}(\sigma_x\sigma_y),\alpha^{(1)}_{Nt_2}(\sigma_w\sigma_z)] .
$$
由 $s_N=v_f\otimes v_g+v_g\otimes v_f$ 和 $i j_N=Y\otimes\Omega-\Omega\otimes Y$，式 (2) 括号内的未归一量等于
$$
 \tfrac12\Big[\begin{aligned}
 &\|v_g\|^2\langle v_f,Kv_f\rangle+\|v_f\|^2\langle v_g,Kv_g\rangle
 +\langle v_f,Kv_g\rangle\langle v_g,v_f\rangle
 +\langle v_g,Kv_f\rangle\langle v_f,v_g\rangle\\
 &\hspace{24mm}-\langle Y,KY\rangle-\|Y\|^2\langle\Omega,K\Omega\rangle .
 \end{aligned}\Big]. \tag{5}
$$
$Y\perp\Omega$，所以真空和偶激发间的交叉项消失。由此在 $\mathcal M$ 有界、$N\to\infty$ 的圆柱族上，固定紧真时间窗的单副本能量响应 (5) 除 $Z$ 后若有常数量级的奇偶谱差，则镜像磁累积量 $U/Z$ 有正下界。这是对原正四点的充分判据；三维宏观截面上两个能量响应之间的差额还须建立。

## 全横截面上的横场脉冲

若插入在钟字符基已是对角收缩，(3) 中费用准确可取 $1$，支撑可以铺满整个截面。对单副本，以 $X_x$ 表示翻转第 $x$ 点自旋的酉算子，$n_x=(1-X_x)/2$ 是局部 Walsh 奇模投影。对任意逐点复数 $|z_x|\le1$，取
$$
 W(z)=\prod_{x\in\Gamma}(1-n_x+z_x n_x),\qquad
                         D(z)=W(z)\otimes W(z).
$$
在双副本的第 $x$ 点，$\phi^0$ 是两份 Walsh 零次，$\phi^2=\sigma\tau$ 是两份一次，$\phi,\bar\phi$ 都在恰有一次的局部空间。因此 $D(z)$ 在字符 $k$ 上的本征值为 $\prod_x z_x^{m(k_x)}$，其中 $m(0),m(1),m(2),m(3)=0,1,2,1$。当 $z_x=e^{i\lambda_x}$ 时，$W$ 是横场翻转密度的实际酉脉冲；空间形状和振幅可随 $N$ 任意变化。

在相同时间，$\langle s_N,D(z)s_N\rangle-\langle j_N,D(z)j_N\rangle$ 是所有系数非负的多项式，全部系数和为 $4U$。确实，将非负重量 $4a_N(k)b_N(k)$ 按整张截面的 $m(k_x)$ 记录归类即可。这尤其逐记录控制空间上任意精细的总横场占据计数。任意两个独立紧真时间窗，则由 (2) 的逐次序形式，以 $J_{B_A}=J_{B_D}=1$ 得
$$
 \left|\int\!\Psi(t_1,t_2)\,
     \big[\operatorname{per} V_{L(t_1,t_2)}
             -\det E_{L(t_1,t_2)}\big]\,dt_1dt_2\right|
               \le C_{\Psi,m} Z\mathcal M
                         [\log(2+1/(\ell/\mathcal M+1/N))]^{-m}.
 \tag{6}
$$
这里 $L(t_1,t_2)=\alpha^{(1)}_{Nt_1}(W(z))\,\alpha^{(1)}_{Nt_2}(W(w))$。$V_L$ 的两个指标按 $v_f,v_g$ 取矩阵元 $\langle v_i,Lv_j\rangle$，$E_L$ 按 $Y,\Omega$ 同样定义；$\operatorname{per}V_L=(V_L)_{11}(V_L)_{22}+(V_L)_{12}(V_L)_{21}$。双副本有序乘积为 $L\otimes L$，用对称、反对称张量的范数展开给上述两种矩阵函数及共同因子二。因而即使采用整个截面的宏观横能量统计，(6) 的误差仍只依赖时间窗和原热预算，不含空间体积或脉冲的总强度。
