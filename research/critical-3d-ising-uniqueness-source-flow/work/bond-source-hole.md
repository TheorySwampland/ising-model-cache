# 定向格键附近宏观无场区的二点补偿

固定[格键稿][bond]中任一正源 $f$，即固定的有限个平移高斯的和，磁强并入 $f$。记 $X_R(w)=b_R\sum_yw(y/R)\sigma_y$、$N_R=R^3 b_R$、$m_f(v)=E_f\sigma_v$。令 $e=e_1$，取关于格键中点对称的实际整数盒
$$
 H=\{-r+1,\ldots,r\}\times\{-r,\ldots,r\}^2,\quad
 1\le r\le\epsilon_0 R,\quad \epsilon=r/R,\quad x_*=e/(2R).
$$
$m_f^\circ(v)$ 使用同一个带场态的规格，只将 $H$ 中的磁场精确置零。定义原零场二点补偿
$$
 L(v)=b_R\sum_{y\in H} f(y/R)G(y-v),\qquad
 \widetilde m(v)=m_f^\circ(v)+L(v).
$$
存在仅依赖 $f$ 的 $\epsilon_0>0,C<\infty$，对所有充分大实 $R$ 都有
$$
 \left|R\log \frac{m_f(e)}{m_f(0)}
        -R\log\frac{\widetilde m(e)}{\widetilde m(0)}\right|\le C\epsilon^2 .
 \tag{1}
$$
这里可取固定的充分小宏观比例，不要求孔内协方差质量相对于全窗很小。

## 带场二点的局部误差

对非负格场 $a$，$E_a\sigma_i\sigma_j\ge G(i-j)$：将正场指数按自旋积展开，逐项用第二 GKS。[Ding–Song–Sun 推论 1.3][dss] 给另一侧，故
$$
 -m_a(i)m_a(j)\le \operatorname{Cov}_a(\sigma_i,\sigma_j)-G(i-j)\le0 .
 \tag{2}
$$
在固定紧区间内移动整份源 $f_s(x)=f(x+se)$。沿外场由零插值，DSS 和[格键稿的均匀卷积界][bond]给 $\sup_i m_a(i)\le C b_R\chi_R$，只要 $0\le a_y\le b_R f_s(y/R)$。常数在各个孔和各个实插值上相同。

对格点集 $K$，定义
$$
 E_R(s,K)=N_R\left[m_{f_s}(0)-m_{f_s{\bf1}_{K^c}}(0)
             -b_R\sum_{y\in K}f_s(y/R)G(y)\right],
$$
其中指示函数作用于格点指标 $y$。逐点插入 $K$ 中的场，利用 (2) 和 $b_R^2R^3\chi_R\asymp1$ 得
$$
 |E_R(s,K)|\le C |K|/R^3,\qquad
 |E_R(s,K)-E_R(s,K')|\le C |K\mathbin{\triangle}K'|/R^3 .
 \tag{3}
$$
第二式经 $K\cap K'$ 分两次，各次只插入相差的格点，允许任意其余非负背景。

在 $K=H$ 固定时，$E_R(s,H)$ 对实位置 $s$ 的三阶导数统一有界。平移高斯可将 $s$ 延至固定复邻域，绝对值由共同快降正源盖住。乘以胞外指示不改变上界。标记分子按原偶自旋配对，含 $\sigma_0$ 的一腿至多 $C b_R\chi_R$，乘 $N_R$ 后有统一上盖。两套分母在实轴至少为一；共同指数矩及 Cauchy 估计使其在实紧区间附近一个共同窄管内远离零。显式线性磁项同样由一条标记腿控制。由此得所需三阶导数界。用 (3) 的 $O(\epsilon^3)$ 及步长 $\epsilon$ 的中心差分，在 $0\le s\le1/R$ 上得 $|\partial_s E_R(s,H)|\le C\epsilon^2$。

观测点由 $0$ 移至 $e$ 等价于把 $f$ 移至 $f_{1/R}$，同时把孔移至 $H-e$。两孔对称差只有 $C r^2$ 枚格点。先在原孔内移动光滑源，再移动硬孔，由 (3) 得
$$
 \max_{v=0,e}|N_R(m_f(v)-\widetilde m(v))|\le C\epsilon^3,\qquad
 R N_R\left|[m_f(e)-\widetilde m(e)]-[m_f(0)-\widetilde m(0)]\right|
 \le C\epsilon^2 . \tag{4}
$$
[格键稿][bond]已给 $c_f\le N_R m_f(v)\le C_f$ 和 $R N_R|m_f(e)-m_f(0)|\le C_f$。取 $\epsilon_0$ 充分小，这两种界对补偿磁化也成立。对两正数间的对数差积分，使用 (4)，即得 (1)。

## 两个原二点系数

至 (1) 的精度，补偿中关于源的依赖只需 $f(x_*)$ 与 $\partial_1 f(x_*)$。记
$$
 S_r=\sum_{y\in H}G(y),\qquad
 A_r=S_r-2r\sum_{|y_\perp|_\infty\le r}G(r,y_\perp).
$$
在实际格距上有
$$
 R\log \frac{m_f(e)}{m_f(0)}
 =
 \frac{R N_R[m_f^\circ(e)-m_f^\circ(0)]
           +N_R b_R A_r\,\partial_1 f(x_*)}
      {N_R[m_f^\circ(e)+m_f^\circ(0)]/2+N_R b_R S_r f(x_*)}
  +O_f(\epsilon^2+R^{-2}). \tag{5}
$$
平均核 $(G(y)+G(y-e))/2$ 关于中点及横向坐标对称，消去一阶 Taylor 项，且在 $H$ 中的总质量为 $S_r$。差核 $G(y-e)-G(y)$ 关于纵向中点为奇、横向为偶，故常数项、横向一次项及全部二次项为零。逐条纵线求和给
$$
 \sum_{y\in H}(y_1-\tfrac12)[G(y-e)-G(y)]=A_r .
$$
对三阶 Taylor 余量，用离散分部求和把纵向差分移到余量上。其内点差至多 $C\epsilon^2/R$，面上原余量至多 $C\epsilon^3$；两面 $O(r^2)$ 枚格点各有 $G\le C\chi_{3r}/r^3$，由 MMS 和盒质量比较可得。因此乘 $R N_R b_R$ 后的总代价至多 $C_f\epsilon^2\chi_{3r}/\chi_R\le C_f\epsilon^2$。这也覆盖 $r=1$。最后 $R\log(a/b)=R(a-b)/[(a+b)/2]+O(R^{-2})$ 由本处的相对 $O(1/R)$ 格差成立。

## 完全移除局部外场

由 $|A_r|+S_r\le C\chi_{3r}$，只要 $\chi_{3r}/\chi_R$ 足够小，完全无补偿的硬孔读数满足
$$
 \left|R\log\frac{m_f(e)}{m_f(0)}
       -R\log\frac{m_f^\circ(e)}{m_f^\circ(0)}\right|
 \le C_f\big(\chi_{3r}/\chi_R+\epsilon^2\big). \tag{6}
$$
这里也可直接对 (4) 的真实线性磁项求差，分部求和给 $RN_R|L(e)-L(0)|\le C_f\chi_{3r}/\chi_R$。由[已证 $\chi_R\gtrsim R^{4/3}$][lower] 和 $\chi_{3r}\lesssim r^2$，所有晚尺度可取任意 $r=o(R^{2/3})$。若 $r=\lfloor R^\delta\rfloor,\ 0<\delta<2/3$，误差为 $O_f(R^{2\delta-4/3}+R^{2\delta-2})$。此前逐端估计只允许 $\delta<1/6$。若具有[固定倍率严格增长][growth]，迭代给某个 $p>3/2$ 使 $\chi_s/\chi_R\le C(s/R)^p$ 对所有 $1\le s\le R$ 成立。此时在所有晚尺度挖去固定宏观比例的磁场而不补偿，代价至多 $C_f(\epsilon^p+\epsilon^2)$。

还有无条件的记录尺度版本。任取 $1<p<3/2$，已知的临界泡发散和 MMS 给 $\chi_R/R^p$ 在无界半径上无界，否则 $G(x)\le C|x|^{p-3}$ 将使泡收敛。选取整数前缀记录 $R_n$，便有 $\chi_s/\chi_{R_n}\le(s/R_n)^p$ 对每个整数 $s\le R_n$ 成立。在这批真实尺度 (6) 同样给出宏观孔界 $C_f(\epsilon^p+\epsilon^2)$。统一二点补偿 (1)、(5) 则覆盖任意两个晚尺度。余项涉及宏观空孔中十个邻点的带场边缘律及原局部二点系数；这些读数的全尺度收敛仍待证明。

## 两枚分离弱源保留真正的非高斯键差信号

固定原判据的任意间隔 $D>2$、同一条 $e_1$ 格键，任意选定整数 $n\ge2$（可只用两枚，也可恰好用四枚），令 $F_{\mathbf y}=\sum_{j=1}^n g_{y_j}$，每个 $y_j$ 在 $jDe_1$ 附近半径 $1/4$ 的球内。给这些位置取固定的归一化体积平均 $d\mathbf y$。若全部实际场切线均非高斯，存在 $h_0,c>0$ 和 $R_0$，使
$$
 \int\big|J_R(h F_{\mathbf y})-J_R(\tfrac h2 F_{\mathbf y})\big|^2
 d\mathbf y\ \ge\ c h^4,\qquad 0<h\le h_0,\ R\ge R_0 . \tag{7}
$$
[严格增长的全尺度四阶下界][growth]提供这一前提的仓内充分条件，依赖该稿说明的四点输入。式 (7) 扣去同一固定格键的线性响应，针对弱场中首个非高斯变化。

对正源 $F$，记 $L_R(F,x)=N_R E_0[\sigma_0 X_R(F(x+\cdot))]$，$T_R(F,x)=-N_R\kappa_4(\sigma_0,X_R(F(x+\cdot)),X_R(F(x+\cdot)),X_R(F(x+\cdot)))$。配对上界给这些量以及任意固定阶位置导数的共同上盖；在源几何紧集上 $L_R$ 有正下界。对于 $N_Rm_{hF}$ 的连续位置插值，标记生成函数在小复强度盘上无分母零点，故统一展开为 $hL_R-h^3 T_R/6+O(h^5)$，其位置一阶导数也有同阶余量。正实 $L_R$ 在紧集附近的较窄复管远离零。于是
$$
 J_R(hF)-J_R(hF/2)=-\tfrac18 h^2 B_R(F)+O(h^4),\qquad
 B_R(F)=R\left[(T_R/L_R)(F,e/R)-(T_R/L_R)(F,0)\right]. \tag{8}
$$
此处在原格上先减去两个强度的同一二点项，再用余量的位置导数上盖付清前方 $R$；不产生独立于 $h$ 的误差。

沿场律切线 $\mu$，有 $B_R(F)\to\partial_1(T_\mu/L_\mu)(F,0)$，在上述位置积的闭包上一致。事实上，将 $L_R,T_R$ 对实际平移观测点作带测试的格和，所得正是二点及四阶混合累积量，和[格键稿公式 (2)][bond]同理；正规族和已有的共同矩收敛识别其连续代表及位置导数。令 $Q_\mu(F)=E_\mu X(F)^2$，$d_\mu(F)=-\kappa_4(X(F)^4)$。对任意高斯平移 $g$，
$$
 \int g(x)L_\mu(F,x)\,dx=Q_\mu(F,g),\qquad
 \int g(x)T_\mu(F,x)\,dx=-\kappa_{4,\mu}(X(g),X(F),X(F),X(F)).
$$
非紧支源的尾由共同标记腿上盖截去。

若该切线上所取 $n$ 窗极限导数的位置平方平均为零，由实解析性，在任意 $n$ 枚高斯的中心都满足
$$
 L_\mu(F,0)\partial_1 T_\mu(F,0)-T_\mu(F,0)\partial_1 L_\mu(F,0)=0 .
$$
这允许中心重合。共同平移给任意观察点，坐标置换及反射由原格对称性给全部三个导数。因此 $T_\mu(F,x)/L_\mu(F,x)$ 不依赖 $x$。对 $F$ 积分确定该比为 $d_\mu(F)/Q_\mu(F)$。

现在只移动一枚源。令 $g=g_0$，$F_t=(n-1)g+g_{te}$。逐点比例关系对每个这样的 $F_t$ 成立。对 $\dot F_t$ 积分得到
$$
 \frac{d}{dt}d_\mu(F_t)=4\,\frac{d_\mu(F_t)}{Q_\mu(F_t)}Q_\mu(F_t,\dot F_t),
 \qquad \frac{d}{dt} Q_\mu(F_t)=2 Q_\mu(F_t,\dot F_t).
$$
带号的 Schwartz 导数可由共同矩界在原混合积分中直接采用。可见 $d_\mu(F_t)/Q_\mu(F_t)^2$ 沿整个路径为常数。在 $t=0$ 处其值为 $d_\mu(g)/Q_\mu(g)^2$。据[共同多项式聚类][base]，$t\to\infty$ 时得到这个值乘以
$$
 \frac{(n-1)^4+1}{((n-1)^2+1)^2}<1 .
$$
当 $n=2$，系数恰为 $1/2$。故 $d_\mu(g)=0$。原态的负四阶累积量是正测度，此性质沿切线保留。每枚正紧支测试 $\phi$ 均有 $\phi\le C_\phi g$，故 $d_\mu(\phi)=0$。正源 Lee–Yang 分解中四阶缺口为零即该标量为高斯，正源混合矩极化及紧性得到整场高斯。

反过来，每个高斯切线的 $T_\mu$ 为零。以上给出无条件的识别：沿任一收敛子列，所取 $n$ 窗的 $B_R$ 的位置平方平均趋零当且仅当该切线高斯。当全部切线都非高斯，紧性及共同收敛使原格的 $\|B_R\|_{L^2(d\mathbf y)}$ 在所有充分晚尺度有正下界。式 (8) 给 (7)。[两窗的有限尺度模数](two-source-modulus.md)另从同一格距的归一四阶缺口给出实测系数的显式下界。不同非高斯切线可以都通过该下界；它尚未选出唯一律。

[base]: ../input/foundation.md
[bond]: bond-magnetization-response.md
[dss]: https://arxiv.org/html/2107.09243v3#S1
[lower]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md
[growth]: uniform-fourth-deficit.md
