# 用真实必经桥下盖局部热算符的正能谱

在三维最近邻临界零场无限自由态中，设 $q(R)=G(0,Re_3)=R^{-p}\ell(R)$，$1\le p<3/2$、$\ell$ 正慢变。记一个完整近邻星上的中心化热密度及其轴向协方差为
$$
  E_x=\sum_{|e|_1=1}\big(\sigma_x\sigma_{x+e}-G(0,e)\big),
       \qquad H_{\rm th}(n)=\langle E_0 E_{ne_3}\rangle .
$$
这是固定七个格点上的原偶可观测量。对所有充分大的整数 $n$，
$$
             \frac{c}{n^6q(n)^2}\ \le H_{\rm th}(n)
                                      \le C q(n)^2 .                 \tag{1}
$$
若某列方差归一磁化场趋于高斯，则沿同一列有
$$
        n^6q(n)^2 H_{\rm th}(n)\longrightarrow\infty,\qquad
            H_{\rm th}(n)/q(n)^2\longrightarrow0.                  \tag{2}
$$
$p=1$ 时涉及近根融合的结论使用本单元的伸缩红外上界。若热协方差本身有幂指数 $2\Delta_E$，(1) 要求 $p\le\Delta_E\le3-p$。这里没有假定温度指数存在、超标度关系或标度态的共形性。下面直接在正时间转移谱上给出 (1) 对应的真实低能读数。

## 将磁腿费用反射到两个互不相邻的热窗

取两枚预定小正磁窗 $A,B$，全在负时间，彼此和零面均有固定宏观间距。归一化为 $M_A,M_B$ 使 $\langle M_A M_B\rangle\asymp1$，其各固定阶矩有一致上界。可用固定非负光滑体源或锐时间盘。记 $Y=M_A M_B-\langle M_A M_B\rangle$。取固定小立方 $O$，其时间坐标在 $[1,2]$ 内，所有端点几何预留余量。令 $T_R=\sum_{x\in RO}E_x$，边界格点的选择可固定。格反射 $\vartheta$ 取过零层的时间反射。

以两点乘源权抽 $a,b$ 后给原磁腿加一份独立真空。给定真实桥（删除就切断两源的几何边），一边的热协方差等于其出现率乘 $\langle M_A M_B\rangle/(\sinh\beta_c\cosh\beta_c)$。$T_R$ 包含略小内窗的全部原键，每次重复计数都带正号。用原两端确在全格、热插入限于预定开窗的下界，得
$$
             \langle T_R Y\rangle\ge c\, j_R/q(R),\qquad j_R\ge1.   \tag{3}
$$
若该列磁化场高斯，$j_R$ 可取为趋于无穷的数列。具体在略小内窗铺 $\asymp\delta^{-3}$ 枚尺度 $\delta R$ 的不交小热盒，先固定 $\delta$。四分离源的真实分离率趋一，每盒提供至少 $c q(R)/q(\delta R)^2$ 枚桥的期望。乘 $q(R)$ 后各盒累计的下极限至少 $c\delta^{2p-3}$，再让 $\delta$ 趋零。这一推导只按平均磁源取样，不依赖任何逐点的四点高斯化。[真实几何桥的热响应](magnetic-current-bridge.md) · [每个外端分离窗中的桥，式 (15)、(19)](local-thermal-bridge.md#每个固定开窗都含有必经桥的期望质量)

反射 Cauchy–Schwarz 给
$$
       |\langle T_RY\rangle|^2
          \le\langle(\vartheta T_R)T_R\rangle
                   \langle(\vartheta Y)Y\rangle ,
       \qquad \langle(\vartheta Y)Y\rangle\le C .                   \tag{4}
$$
后一式用原四磁化矩和归一化。因此 $\langle(\vartheta T_R)T_R\rangle\ge c j_R^2/q(R)^2$。此处的两张热窗始终在相反半空间且相距至少 $R$；微观能量在同一格点的方差不能支付这项下界。

把 $E_{e_3}$ 作为时间反射正半空间的向量 $v$。它仅涉及时间层 $0,1,2$，反射后的星为 $E_{-e_3}$。在真空转移生成元 $H$ 的正谱上置 $\rho_{\rm th}(d\omega)=\langle v,{\bf1}_{d\omega}(H)v\rangle$，于是
$$
          H_{\rm th}(n)=\int e^{-(n-2)\omega}\,d\rho_{\rm th}(\omega)
                                 \quad(n\ge2).                      \tag{5}
$$
对任意横向格位移 $w$，相应核是 $\langle v,U_w e^{-(n-2)H}v\rangle$，绝对值至多 $H_{\rm th}(n)$，因为横移酉算子与 $H$ 对易。该式也给 $H_{\rm th}(n)$ 递减。对 (4) 左右两热窗中的 $O(R^6)$ 对格点分别使用此界及时间距离至少 $R$，证明 (1) 的下界及 (2) 的第一项。还得到供任意固定小 $O$ 使用的热协方差壳和下界 $\sum_{cR\le|z|\le CR}\langle E_0E_z\rangle\ge c j_R^2/[R^3q(R)^2]$，因各固定差向量在 (4) 的和中最多出现 $C R^3$ 次，所有协方差由 GKS 非负。

对相距 $n$ 的两枚热星，Lebowitz 使每对边的协方差至多为两种长磁腿的乘积之和。有限个单位位移均可由 $Cq(n)$ 控制，得 (1) 的上界。两种长腿配对的精确式还各乘相应两源电流分离的概率。在高斯反设下两端各为一格内的近根，此概率趋零，得到 (2) 的第二项。[两端同时融合的原分离概率](two-ended-thermal-fusion.md)

## 一枚固定宏观能窗中的热强度

令 $s_*=\liminf[-\log H_{\rm th}(n)]/\log n$，由 (1) 有 $2p\le s_*\le6-2p$。固定 $0<u<s_*<v_0$。先取 $(1+n)^{v_0}H_{\rm th}(n)$ 的无界前缀最大点，再从该处向未来最大化 $(1+n)^u H_{\rm th}(n)$。新点 $n$ 保有前缀上盖，并有未来上盖。这两次选点与磁化场是否高斯无关。改选 $H_{\rm th}(n+2)$ 作同一操作，可把 (5) 的时间指数准确写成 $n$；以下用该写法。

设 $g_n=H_{\rm th}(n+2)$。取小常数 $a>0$，在所选尺度上
$$
 \rho_{\rm th}([0,a/n])\le C H_{\rm th}(\lfloor n/a\rfloor+2)
                        \le C' a^u g_n .
$$
取大常数 $b>1$，有 $\int_{\omega>b/n}e^{-n\omega}d\rho_{\rm th}\le e^{-b/2}H_{\rm th}(\lfloor n/2\rfloor+2)\le C'e^{-b/2}g_n$。因此可一次固定 $a,b$，使整列满足
$$
       c g_n\le\rho_{\rm th}\{a\le nH\le b\}\le C g_n,\qquad
                g_n\ge c/[n^6q(n)^2].                              \tag{6}
$$
集合记号中的 $H$ 表示谱参数。上界用 (5) 在此带上权至少为 $e^{-b}$ 即得。在全部整数上也能直接从 (5) 得到一个较宽的热谱带：令 $\epsilon>0$，$K$ 取足够大并固定，则
$$
 \rho_{\rm th}\left\{ n^{-(3-p)/p-\epsilon}\le H\le K\log n/n\right\}
                       \ge c/[n^6q(n)^2].                           \tag{7}
$$
低端用 (1) 的上界及 $\rho_{\rm th}([0,1/L])\le C H_{\rm th}(\lfloor L\rfloor+2)$，高端用总谱质量有限；慢变项可吸收到严格幂余量。

这个带内测量可由一枚固定的时间分辨率读取。选 $0\le m\in C_c^\infty((0,\infty))$，在 $[a,b]$ 取一，并把 $m$ 奇延拓到负半轴。其逆正弦核在正半轴快速衰减，于是 $\int m(n\omega)d\rho_{\rm th}$ 是 $-\operatorname{Im}\langle v,e^{-itnH}v\rangle$ 的固定正时间加权积分，且由 (6) 下盖 $c g_n$。$v$ 是由三层物理自旋星制备的偶转移态。这一读数约束磁非高斯性所牵涉的热激发；它自己有正谱，两磁化的 Gaussian 复合量也可有正热谱。
