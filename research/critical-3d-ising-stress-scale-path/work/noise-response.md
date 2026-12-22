# 加独立高斯噪声后的两磁源响应

取原临界自由态的自旋，令 $G_{xy}=\langle\sigma_x\sigma_y\rangle$，$A_R^2=R^3\chi_R$。在一层中将可见变量实际改成
$$
Y_x=\sigma_x+\sqrt t\,\eta_x,\qquad \eta_x\stackrel{\rm iid}{\sim}N(0,1).
$$
下文的几何方向和两磁源都用原模型的归一化。可在有限自由盒证明各式，再取无限体积极限。

## 同时携带原几何源与磁源

设原几何形变的权重为 $e^{\lambda S}$，磁场为 $h_x/A_R$。积分掉独立噪声得
$$
\log Z_Y(\lambda,h)=\log Z_\sigma(\lambda,h)
             +\frac{t}{2A_R^2}\sum_x h_x^2 .
$$
含一次 $\lambda$ 导数的所有连通磁响应精确继承，包括重叠磁源。此处所传的是原几何方向。只观察 $Y$ 时，零磁源下的实际得分是 $\mathbb E[S-\mathbb ES\mid Y]$，其局部性另需证明。每个固定光滑紧支源（含接触中的方向导数）有
$$
 \|X_Y(f)-X_\sigma(f)\|_p\le C_{p,f}\sqrt{t/\chi_R}.
$$
对任意非零实 $f$，新增方差渐近为 $(t/\chi_R)\int f^2$。故保留原磁场二阶矩的条件恰是 $t=o(\chi_R)$，这也足以保留全部固定阶矩。

## 一块能调到多接近独立高斯

设 $B$ 为边长 $b$ 的格点块，$G_B=(G_{xy})_{x,y\in B}$，$H_B^2=\operatorname{tr}(G_B^2)$。记 $P_{B,t}$ 为 $Y_B$ 的边缘，$\gamma_t=N(0,tI_B)$。高斯平移密度的内积给出精确公式
$$
1+\chi^2(P_{B,t}\Vert\gamma_t)
  =\mathbb E_{\sigma,\sigma'} e^{O/t},\qquad O=\sum_{x\in B}\sigma_x\sigma'_x ,
$$
两副本独立。$O$ 对称且 $\mathbb EO^2=H_B^2$。展开偶阶矩，每项是非负自旋矩的平方。铁磁 Ising 的 Wick 上界将其逐项控制于两独立 $N(0,G_B)$ 向量的对应矩。因此
$$
 \frac{H_B^2}{2t^2}\le\chi^2(P_{B,t}\Vert\gamma_t),\qquad
 1+\chi^2(P_{B,t}\Vert\gamma_t)
 \le\det(I-G_B^2/t^2)^{-1/2}
 \quad(t>\|G_B\|_{\rm op}).
$$
右侧对数至多 $H_B^2/[2(t^2-\|G_B\|_{\rm op}^2)]$。故这种 $L^2(\gamma_t)$ 密度逼近成立当且仅当 $H_B/t\to0$。

三维红外上界给 $H_B\lesssim b^2$，原临界下界给 $\chi_R\gtrsim R^{4/3}$。取 $b=\lfloor R^\alpha\rfloor$，$t=R^\tau$，$0<2\alpha<\tau<4/3$，即可在同一磁场子列上把每个这样的中观块调到接近产品高斯。此估计针对每块边缘。相反，固定 $b/R\to c>0$ 时，
$$
 H_B\ge |B|^{-1}\operatorname{Var}\!\big(\textstyle\sum_B\sigma_x\big)
       \gtrsim_c \chi_R .
$$
第二步用有界多个等大的小块覆盖大盒、方差的三角不等式和铁磁正性。采用行和定义的 $\chi_R$ 时用边长 $O(R)$ 的大盒，盒内平均行和覆盖相应中心行和的固定比例。故这族调节在固定宏观块上要求 $t/\chi_R\to\infty$ 才可能趋于产品高斯，与原非零磁探针的二阶矩要求冲突。

## 将两外磁源看到的局部读数降到二次

令实磁源 $f,g$ 均支撑于 $B$ 外，$F=X_\sigma(f)X_\sigma(g)-\mathbb E[X_\sigma(f)X_\sigma(g)]$，并置
$$
 a_i=A_R^{-1}\sum_u |f(u/R)|G_{iu},\quad
 b_i=A_R^{-1}\sum_v |g(v/R)|G_{iv},\quad
 D_B=\|a\|_{\ell^2(B)}\|b\|_{\ell^2(B)}.
$$
原两点行和给 $D_B\le C_{f,g}|B|\chi_R/R^3$。令 $r_B=H_B/t\le1/4$。对任意局部读数 $Q(Y_B)\in L^2(\gamma_t)$，及其在 $\gamma_t$ 下的至多二阶 Hermite 投影 $Q_{\le2}$，有
$$
\begin{aligned}
 |\mathbb E[Q(Y_B) F]|&\le C (D_B/t)\|Q\|_{2,\gamma_t},\\
 |\mathbb E[(Q-Q_{\le2})(Y_B) F]|
   &\le C r_B(D_B/t)\|Q\|_{2,\gamma_t}.
\end{aligned}                                                        \tag{1}
$$
两个外源也可取带噪版本，因源噪声独立于块噪声和原自旋，其可能出现的互协方差在中心化时消去。

**原律的切换界。** 取块内偶基数的不同格点集 $A$，取块外不同格点 $u,v$。两电流切换把 $\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)$ 写成源为 $A\cup\{u,v\},\varnothing$ 的双电流权重，限制于联合图中 $u\not\leftrightarrow v$，并除以 $Z_\varnothing^2$。在 $u,v$ 所在的不同分量中，分别选 $i,j\in A$。每个分量都含偶数个联合源，所以两者均存在。对选点作并集上界。在该连通事件内切换集合 $\{u,i,v,j\}$，使两电流源变为 $A\setminus\{i,j\}$ 与 $\{u,i,v,j\}$。切换可行，因为每个联合分量含偶数个被切换的点。在第二条电流自身中必有 $u\leftrightarrow i$：它在 $u$ 的联合分量内仅有 $u,i$ 两个源。保留这个条件并放开第一条电流。给第二条电流添一条独立无源电流，原连接蕴含新联合图中的 $u\leftrightarrow i$。再次切换 $\{u,i\}$ 得两点函数的乘积。因此
$$
 0\le\operatorname{Cov}(\sigma_A,\sigma_u\sigma_v)
 \le \sum_{i\ne j\in A} G_{ui}G_{vj}\langle\sigma_{A\setminus\{i,j\}}\rangle.
                                                                    \tag{2}
$$
$u=v$ 时左侧为零。多重指标先消去各点的偶数次重复，随后按原列表的所有有序位置扩充右侧正和。

**Hermite 估计。** 写 $M_k=(\langle\sigma_{i_1}\cdots\sigma_{i_k}\rangle)_{i_l\in B}$，$C_n=(\langle F\sigma_{i_1}\cdots\sigma_{i_n}\rangle)_{i_l\in B}$。均用数组的欧氏范数。由式 (2) 和三角不等式，对 $n\ge2$ 偶数，
$$
 \|C_n\|\le n(n-1)D_B\|M_{n-2}\|.
$$
有符号密度 $L_F(y)=\mathbb E[F\,d\gamma_t(y-\sigma_B)/d\gamma_t(y)]$ 的 $n$ 阶 Hermite 投影的模方恰为 $\|C_n\|^2/(n!t^n)$，可由高斯平移的指数生成函数展开得到。中心化及全局翻转使零阶和奇数阶消失。全阶模方于是至多
$$
 \frac{D_B^2}{t^2}\sum_{k\ge0}
 (k+1)(k+2)\frac{\|M_k\|^2}{k!t^k}.
$$
该和有统一上界，从 $k=2$ 开始的尾和为 $O(r_B^2)$：在参数 $1/(2H_B)$ 处，上一节行列式界给 $\sum_k\|M_k\|^2/[k!(2H_B)^k]\le C$，而 $2H_B/t\le1/2$ 吸收多项式因子。奇数阶为零。对 $Q$ 作 Cauchy–Schwarz 得式 (1)。

若一批局部几何读数满足
$$
 \sup_B r_B\to0,\qquad
 \sum_B (D_B/t)\|Q_B\|_{2,\gamma_t}=O(1),
$$
则对这对外磁源，所有超过二次的读数合计贡献 $o(1)$。对噪声积分后，保留的二阶 Hermite 多项式变成显式原格双线性项（及常数、对偶探针无贡献的线性项），可直接用原两点和四点函数计算。本归约需要实际几何方向具备上述分解与范数预算。原几何得分的精确输运公式不提供这两个条件。真实原态的平移通量及其连续局部插入仍须建立。

Wick 与三维红外界的固定输入见[逐层输运](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/iterated-metric-source-transport.md)，磁源方差与临界下界见[原生接触](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md)。
