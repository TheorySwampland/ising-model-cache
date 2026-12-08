# 由一个暖格点的实线场磁化反演固定振幅

在原零场无限自由态取 $S_R=\sum_{j=1}^R(j/R)\sigma_{je_1}$。只给这条线段加真实非负场 $hj/R$，在原点读 $m_{\beta,R}(h)=\langle\sigma_0\rangle_{\beta,hS_R}$。记 $B=m_{\beta,R}(h)/h$、$F=\langle\sigma_0 S_R\rangle_{\beta,0}$。对所有 $R,\beta,h>0$ 有同一个常数 $C$，使
$$
 \frac{F}{1+Ch^2(1+RF)}\le B\le F,\qquad
 F\le\frac{(1+Ch^2)B}{1-CRh^2B}\quad (CRh^2B<1).                    \tag{1}
$$
误差只用当前剂量和同一格点的实际读数就能控制。

## 单个实剂量与固定振幅

令 $\beta_R<\beta_c$ 是实际易感率 $\chi(\beta_R)=R^7$ 的温度。任取候选 $1\le p\le3/2$，任取正数 $t_R\to0$，例如 $t_R=[\log\log(3+R)]^{-1/2}$，设 $h_R=t_R R^{-1+p/2}$。对于每个 $0<L<\infty$ 都有
$$
 R^{p-1}\frac{m_{\beta_R,R}(h_R)}{h_R}\longrightarrow L
 \quad\Longleftrightarrow\quad
 G_{\beta_c}(0,re_1)\sim (2-p)L\,r^{-p}.                             \tag{2}
$$
不需要预知 $p_*$ 或假设慢变因子存在。若 $p>1$、$t_R$ 采用上述对数选择，在 (2) 的任一侧成立时 $\langle S_R^2\rangle_{\beta_R,0}\asymp R$，因而真实剂量超过轴向涨落单位的倍数为 $\asymp t_R R^{(p-1)/2}$。原有的正则轴向二点旋转极限与格点梯度反演使 (2) 给出欧氏各方向一致的同一振幅。[轴向正则变化与角向极限](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

为证，当 (2) 左式成立时，$Rh_R^2 B\to0$，故由 (1) 得 $F_{\beta_R,R}/B\to1$。反向若已知 $F_{\beta_R,R}\sim LR^{1-p}$，则 (1) 首式也给同一结论。全格真温差界 $\sup_x|G_{\beta_c}(0,x)-G_{\beta_R}(0,x)|\le CR^{-7/4}$ 给 $0\le F_{\beta_c,R}-F_{\beta_R,R}\le C R^{-3/4}=o(R^{1-p})$。最后 $R F_{\beta_c,R}=\sum_{j\le R}j q(j)$，其中 $q(j)=G_{\beta_c}(0,je_1)$ 轴向单调。对 $q(j)\sim A j^{-p}$ 求和得 $L=A/(2-p)$。反向在 $[R,uR]$ 和 $[R/u,R]$ 分别作差，用端点处的 $q$ 夹住加权和，再让固定 $u\downarrow1$ 即得 $(2-p)L$。原模型能否在某个固定 $p$ 上产生左侧的正有限极限，仍待证明。[全格温差 (2) 与温钟逆](thermal-secant.md)

## 同温的顺序配对与正谱

先证一般局部响应。对任意有限支撑 $S=\sum_x f_x\sigma_x$、$f_x\ge0$ 和任一根 $o$，设 $m(h)=\langle\sigma_o\rangle_{hS}$。取 $V=\langle S^2\rangle$。非零源有正测度 $\mu$ 及 $d\ge0$，使
$$
 L_S(t)=m(\sqrt t)/\sqrt t
       =d+\int_{[2/V,\infty)}\frac{d\mu(u)}{u+t},\qquad
 L_S(0)=F,\quad -6L_S'(0)=-\kappa_4(\sigma_o,S,S,S)=D .             \tag{3}
$$
有限自由图中在射线 $zf$ 另给根独立场 $w$，将配分函数写成 $e^w A(z)+e^{-w}B_0(z)$。当 $\Re z>0$，多变量 Lee–Yang 排除 $\Re w>0$ 内的零点，从而 $|B_0(z)|\le|A(z)|$。对 $f_x=0$ 的站可先加趋零的正实背景；沿射线配分函数在 $\Re z>0$ 无零点由 Hurwitz 和实轴正性得到。故 $m(z)=(A-B_0)/(A+B_0)$ 在右半平面有非负实部。无限自由耗尽时分子、分母都只含有限支撑自旋的矩，性质保留。[Borcea–Brändén，多变量 Ising Lee–Yang 定理 8.1(a)](https://arxiv.org/pdf/0809.3087#page=22)

对 $i m(-iz)$ 用上半平面的 Herglotz 表示。实系数和自旋翻转对称使测度关于原点反射不变；配对 $\pm y$ 后的核为 $h/(y^2+h^2)$，以 $u=y^2$ 推前即得 (3)。该函数在配分函数无零点的虚场开区间上解析，且对应的 Herglotz 函数在实区间取实值，故该区间没有表示测度。$\langle\cos(yS)\rangle\ge1-y^2V/2$ 给出所写支撑下界；在零点展开给出导数。把 $u^{-1}d\mu/F$ 归一（常数项放在 $1/u=0$），Jensen、$1/(1+x)\ge1-x$ 和 $L_S$ 单调给
$$
    \frac{F}{1+h^2D/(6F)}\le \frac{m(h)}h\le F,
    \qquad 0\le F-m(h)/h\le h^2D/6.                                \tag{4}
$$
$F=0$ 则根响应为零。

现回到原轴向线段。把三个标签排成 $1\le i\le j\le k\le R$。真实两源电流换源允许任意指定一组配对，因而
$$
 0\le-U_4(0,ie_1,je_1,ke_1)\le2 q_\beta(j) q_\beta(k-i).
$$
该式包括重合标签，亦可用 $\sigma^2=1$ 直接验证。固定 $j$ 和 $a=k-i$ 时，跨越 $j$ 的 $(i,k)$ 至多 $a+1$ 对。保留中点权重 $j/R$，其余两个场权至多为一。求和并计至多六种排列，得到同一原温度的
$$
 D\le12 F\sum_{a=0}^R(a+1)q_\beta(a)
   \le12F(1+2R F).                                                    \tag{5}
$$
这只涉及距离至多 $R$ 的线段二点，无需控制横向或更远的磁腿。(4) 与 (5) 即证 (1)，例如可统一取 $C=4$。[原电流四点恒等式 (3.11)](https://arxiv.org/html/1912.07973v4#S3)

## 两倍剂量的严格空间幂检验

若 $p_*=3/2$，则在 $\beta_R$ 与 $\beta_c$ 均有 $F=R^{-1/2+o(1)}$。对 $h_R=R^{-1/4-\epsilon}$、任意固定 $\epsilon>0$，(1) 给出
$$
 0\le 1-\frac{m(2h_R)}{2m(h_R)}\le R^{-2\epsilon+o(1)} .             \tag{6}
$$
更一般地令 $h_R=R^{-s}$，$0<s\le1/2$，并允许任意 $\beta_R\le\beta_c$。若沿无穷多半径有 $m(2h_R)/(2m(h_R))\le1-\delta$、固定 $\delta>0$，则 (1) 迫使 $F\ge c_\delta R^{2s-1}$。另一方面，MMS 与临界定义给每个 $b<p_*$ 的 $F\le C_b R^{1-b}$，所以
$$
                         p_*\le2-2s .                                \tag{7}
$$
例如 $s=1/3$ 时只需双剂量间有固定比例的非线性亏损，就得到 $p_*\le4/3$。若只测绝对差 $m(h_R)/h_R-m(2h_R)/(2h_R)\ge cR^{-z}$，(4)–(5) 给 $p_*\le(3+z-2s)/2$，当右侧至少为一时成立。这里用了 $RF\le C_b R^{2-b}$ 及 $b<3/2$。端点分支在 (6) 中给出亏损的衰减率。(7) 所需的正亏损见证仍待证明。[端点的全尺度两点](../../critical-3d-ising-lorentzian/work/critical-field-alternative.md)

## 保持临界剂量常数的有限读数

若要在 $H=R^{-1+p/2}$ 的固定倍数区间测量，取 $[H^2,4H^2]$ 上 $n\ge2$ 个 Chebyshev 极值节点 $t_i$（含两端）。设 $\ell_i$ 为 Lagrange 基，$E=\sum_i\ell_i(0)m(\sqrt{t_i})/\sqrt{t_i}$。谱点 $u$ 上的零点外插误差恰为 $u^{-1}\prod_i t_i/(u+t_i)$。写 $T=4H^2$，由 $(1+u/T)^n\ge1+nu/T$，再用 (3)–(5) 的 Jensen 得
$$
   \frac{F}{1+C(T/n)(1+RF)}\le E\le F,\qquad
   F\le\frac{(1+CT/n)E}{1-CRT E/n}\quad(CRT E<n).                   \tag{8}
$$
因此任何 $n(R)\to\infty$，如 $2+\lfloor\log\log(3+R)\rfloor$，都给 $R^{p-1}E\to L$ 与 (2) 同一固定振幅的双向结论。这一段的全部实剂量都在 $[H,2H]$。若各 $m(\sqrt{t_i})/\sqrt{t_i}$ 有绝对误差 $\eta_R$，则 $E$ 的误差至多 $3^{n-1}\eta_R$：外插点仿射对应 $-5/3$，基系数的符号交错，绝对和等于 $|T_{n-1}(-5/3)|\le3^{n-1}$。也可直接以测得的 $V$ 用谱隙下盖，取得 $0\le F-E\le[T/(2/V+T)]^n F$。前一个证书在 $H^2V$ 增大时仍可借线段配对与实际读数控制误差。

## 未给定指数时的振幅与严格界

可以在每个长度使用同一个剂量规则 $h_n=[n\log(2+n)]^{-1/2}$，温度仍用 $\chi(\beta_n)=n^7$。记 $B_n=m_{\beta_n,n}(h_n)/h_n$、$u_n=n B_n$。红外界给 $F_{\beta_n,n}\le C$；(1) 给 $B_n/F_{\beta_n,n}=1+O(1/\log n)$。由[原格增长与点态下盖](signed-plane-capacity.md)，$\sum_{j\le n} j q(j)\asymp n^2q(n)$ 且 $q(n)\gtrsim n^{-3/2}$。于是计入温差后，
$$
 \left|u_n-\sum_{j\le n}j q(j)\right|\le C n^2q(n)/\log n .
$$
这已足够用于严格指数。因为 $B_n\asymp n q(n)$，三距离量 $(B_n^5/[B_{n^2}B_{n^3}])^{1/3}$ 与原轴的 $(q(n)^5/[q(n^2)q(n^3)])^{1/3}$ 两侧可比，倍率中的 $n$ 幂恰好抵消。由[三距离定理](three-radius-amplitude.md)，前者只要在所有大 $n$ 有统一上界，就有 $p_*<3/2$。

若要保留绝对振幅，令 $k_n=\lceil n/\sqrt{\log(2+n)}\rceil$，取邻近两次实场的磁化差
$$
 Q_n=\frac{u_{n+k_n}-u_n}{\sum_{n<j\le n+k_n}j}
       = q(n)\,[1+O((\log n)^{-1/2})].                               \tag{9}
$$
确实，分子的两项测量与零场部分和各相差至多 $C n^2q(n)/\log n$。而该段的零场加权平均介于 $q(n+k_n)$ 与 $q(n)$ 之间。轴向正谱及固定倍径比较给 $|q(j+1)-q(j)|\le C q(j)/j$，因此两端相对差至多 $Ck_n/n$。这就证明 (9)，并保证 $Q_n$ 最终为正。若实测 $B_j$ 有相对误差至多 $\eta$，(9) 再付 $O(\eta\sqrt{\log n})$ 的相对误差。

特别地，六次有限支撑的实场观测组成的 $(Q_n^5/[Q_{n^2}Q_{n^3}])^{1/3}$ 趋于 $A\in(0,\infty)$，当且仅当原二点有方向一致的固定振幅 $G(x)\sim A|x|^{-p_*}$。这里可直接应用三距离定理的原轴形式，因为 (9) 在三个尺度的相对误差同时趋零。该数值保留绝对振幅，未预设候选指数；其真实收敛仍是研究目标。
