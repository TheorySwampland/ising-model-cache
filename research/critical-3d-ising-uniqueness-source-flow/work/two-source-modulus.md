# 两窗真实格键差的定量非高斯下界

令 $g_y(x)=e^{-|x-y|^2/2}$，$g=g_0$，$F_{\mathbf y}=g_{y_1}+g_{y_2}$。固定 $D>2$，在 $\Omega=B(De,1/4)\times B(2De,1/4)$ 取归一化体积，其中 $e=e_1$。所有观察均来自[真实格键及原参考窗归一化][bond]。记 $Q_R(f,k)=E X_R(f)X_R(k)$、$Q_R(f)=Q_R(f,f)$，及
$$
 d_R(f)=-\kappa_4(X_R(f),X_R(f),X_R(f),X_R(f)),\qquad
 u_R=d_R(g)/Q_R(g)^2 .
$$
原态的 $Q_R(g)$ 有统一正的上下界，$0<u_R\le2$。用两窗格键的原读数 $J_R(hF)=R\log(m_R(e;hF)/m_R(0;hF))$ 定义
$$
 B_R(F)=-8\lim_{h\downarrow0}h^{-2}\big[J_R(hF)-J_R(hF/2)\big],\qquad
 \delta_R=\min\{1,\|B_R(F_{\mathbf y})\|_{L^2(\Omega)}\}.
$$
另一方面，按[单标记磁化的线性上界](site-saturation.md)式 (5) 的证明，对这里紧位置集中的正源和同一个共同导数包络有 $\|B_R\|_2\le C_D u_R$。由该稿式 (4) 的平移比较，$d_R(g)\asymp d_R(\psi)$，窗方差也可统一比较。下文估计反向代价。

存在只依赖测区及既定归一化的 $c,C,R_0>0$，使所有实 $R\ge R_0$、所有 $T\ge2$ 都满足
$$
 u_R\le C/T+e^{CT^2}\delta_R^{\,c/\log(e+T)}. \tag{1}
$$
特别地，同一格距的弱场系数与可观测读数满足
$$
 \begin{split}
 \|B_R(F_{\mathbf y})\|_2&\ge
 c\exp[-C(1+u_R^{-2})\log(e+u_R^{-1})],\\
 h^{-2}\|J_R(hF_{\mathbf y})-J_R(hF_{\mathbf y}/2)\|_2
 &\ge c\exp[-C(1+u_R^{-2})\log(e+u_R^{-1})]-C h^2,
 \qquad 0<h\le h_0 .
 \end{split} \tag{2}
$$
不需输入切线非高斯性。格点恒等式还给 $u_R\ge c R^{-3}$。故每一充分晚实格距的两窗四阶格键响应都严格非零，即使考察的某一趋零格距子列最后有高斯极限。指数模数由将固定测区的数据延拓至相距 $O(1/u_R)$ 的几何产生。

## 原格差作为中心的整函数

令 $N_R=R^3 b_R$，$L(F,x)=N_R E[\sigma_0 X_R(F(x+\cdot))]$，$U(F,x)=-N_R\kappa_4(\sigma_0,X_R(F(x+\cdot)),X_R(F(x+\cdot)),X_R(F(x+\cdot)))$。固定当前 $R$，保留 $R$ 在记号 $B_R$ 上。用标记弱场展开及其共同的一阶位置导数界，
$$
 B_R(F)=R[(U/L)(F,e/R)-(U/L)(F,0)],\qquad
 J_R(hF)-J_R(hF/2)=-h^2 B_R(F)/8+O_D(h^4).
$$
后一误差在整个测区一致。采用这条格键的交叉相乘量
$$
 W_e(\mathbf y)=R[L(F_{\mathbf y},0)U(F_{\mathbf y},e/R)
                 -U(F_{\mathbf y},0)L(F_{\mathbf y},e/R)] .
$$
它是六个中心坐标的整函数，在全部复中心上一致有
$$
 |W_e(\mathbf a+i\mathbf v)|\le C e^{C|\mathbf v|^2},\qquad \mathbf a,\mathbf v\in\mathbb R^6. \tag{3}
$$
实际上复高斯的绝对值是实中心高斯乘 $e^{|\Im y|^2/2}$，一次位置导数可用略宽的同中心高斯控制。未标记腿两两的卷积在任意实中心有共同上盖（Cauchy–Schwarz 与同一高斯方差界）；一条根腿的上盖为 $N_R b_R\chi_R\asymp1$，见[标记磁化稿][bond]。四自旋配对上界也控制四阶累积量的绝对值。将 $W_e$ 写为 $L(0)R[U(e/R)-U(0)]-U(0)R[L(e/R)-L(0)]$，在实际一步内对源位置积分，得到与 $R$ 无关的 (3)。

在 $\Omega$ 上有 $W_e=L(F,0)L(F,e/R)B_R$。现设 $\delta_R<1$。由 (3) 的实一阶导数界，测区中央固定小球上的 $\sup |W_e|\le C\delta_R^{1/4}$：若某点大小为 $M$，则在其周围半径 $c M$ 的六维球上至少为 $M/2$，小球半径必要时取与边界的固定距离。对于任意 $|\mathbf y|\le A T$，固定覆盖下节几何的常数 $A$，沿从测区中心 $\mathbf y_*$ 到 $\mathbf y$ 的实单位方向 $v$ 考察 $w(z)=W_e(\mathbf y_*+zv)$。固定实线段 $[-a,a]$ 上 $w$ 上界为 $C\delta_R^{1/4}$。在 $|z|<4a$ 去掉该线段，使用最大值原理和线段的调和测度，得到某固定 $r_0>0,\theta>0$ 上
$$
 \max_{|z|\le r_0}|w(z)|\le C\delta_R^\theta.
$$
例如取 $r_0=a/2$；内段及内圆上的调和测度有共同正下界，在直线段上直接使用原上界。常数与实方向无关。取 $s\asymp_{A,D}T$ 足以覆盖目标点，外圆半径 $2s$，(3) 给外圆上盖 $e^{C s^2}$。三圆定理中内圆的指数为 $\log 2/\log(2s/r_0)$。于是
$$
 \sup_{|\mathbf y|\le A T}|W_e(\mathbf y)|
 \le e^{C T^2}\delta_R^{\,c/\log(e+T)} . \tag{4}
$$
对另两条正坐标方向，用原格的坐标置换将其化为 $W_e$ 在相同大小球内的值。无需在其它定向格键采样。$\delta_R=0$ 的情形可取极限，$\delta_R=1$ 时 (1) 平凡。

## 移动第二枚原磁源

取 $S=\lceil TR\rceil/R\in[T,T+1/R]$，$F_t=g+g_{te}$，$0\le t\le S$，并记 $k_t=U(F_t,0)/L(F_t,0)$。实轴上的 $U,L$ 处处有共同上盖。$L(F_t,0)\ge c$；在 $|x|\le 4S+4$ 时，保留 $g(x+\cdot)$ 中原点附近的 $R$ 盒亦给 $L(F_t,x)\ge c e^{-C S^2}$。因此 $|k_t|\le C$。在半径 $2S+1$ 内的实际格点 $x$，从 $0$ 沿坐标格边走到 $x$。每步的 $R$ 倍位置比差由 (4) 除以相邻两个 $L$ 控制；共同平移将涉及的中心维持在 $|\mathbf y|\le A T$。取坐标逐一移动路径，沿路全在上述下界区域内，步数至多 $C R S$。得到
$$
 |U(F_t,x)-k_t L(F_t,x)|\le e^{C T^2}\delta_R^{\,c/\log(e+T)} . \tag{5}
$$
在其余格点直接用常数上盖。将 (5) 分别与 $F_t,\dot F_t$ 作 $R^{-3}$ 格和，余下高斯尾至多 $Ce^{-cT^2}$。这些格和由平移逐项恰好等于原态双线性型和四阶混合累积量，故
$$
 |d_R(F_t)-k_t Q_R(F_t)|
 +|d_R(F_t)'/4-k_t Q_R(F_t)'/2|
 \le e^{C T^2}\delta_R^{\,c/\log(e+T)}+Ce^{-cT^2}.
$$
$Q_R(F_t)\ge Q_R(g)\ge c$，$|Q_R(F_t)'|\le C$。消去 $k_t$ 并由 $0$ 积到 $S$，给
$$
 \left|d_R(F_S)/Q_R(F_S)^2-u_R\right|
 \le e^{C T^2}\delta_R^{\,c/\log(e+T)}+Ce^{-c'T^2}. \tag{6}
$$
在原格求和，因而 (6) 无仿射插值或取整余项。

## 原格两窗四阶聚类

写 $A=X_R(g)$、$B=X_R(g_{Se})$，$q=E A^2=E B^2$，$q_\times=E AB$。两单窗律完全相同，因为 $SR$ 为整数。[MMS 壳估计][bond]给 $0\le q_\times\le C/S$。具体地，若两格点距离小于 $SR/2$，至少一个点偏离其中心 $SR/4$，原高斯尾可付 $e^{-cS^2}$ 后由两宽窗统一方差控制。其余点有 $G\le C\chi_{SR}/(SR)^3\le C\chi_R/(SR^3)$，再对两个窗求和即得。

记 $d_{31}=-\kappa_4(A,A,A,B)$，$d_{22}=-\kappa_4(A,A,B,B)$，$d_{13}=-\kappa_4(A,B,B,B)$。Lebowitz 逐元四阶符号及 GKS 给
$$
 0\le d_{31},d_{13}\le 3q q_\times,\qquad
 0\le d_{22}\le 2q_\times^2.
$$
前者只用 $E A^3B,E AB^3\ge0$，后者用 $E A^2B^2\ge E A^2 E B^2$。因此 $d_R(F_S)=2d_R(g)+O(1/T)$，$Q_R(F_S)=2q+O(1/T)$，(6) 中左侧至少为 $u_R/2-C/T$。得 (1)，取 $T=K(1+u_R^{-1})$，固定足够大的 $K$，即得 (2)。

最后在 $d_R(g)$ 的非负格点求和中，只保留第一、二指标重合的四元组。自旋平方为一给精确恒等式
$$
 -\kappa_4(\sigma_i,\sigma_i,\sigma_j,\sigma_k)=2G(i-j)G(i-k).
$$
所以 $d_R(g)\ge 2 b_R^4\sum_i g(i/R)^2[\sum_j g(j/R)G(i-j)]^2\ge c b_R^4 R^3\chi_R^2\ge cR^{-3}$；最后一步在固定中央盒的各个 $i$ 只累加 $i+[-R,R]^3$。这一同点项单独不能给非高斯切线，但在有限尺度上排除了两窗所有弱场键差同时消失。

[bond]: bond-magnetization-response.md
