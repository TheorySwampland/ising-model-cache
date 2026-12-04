# 易感率倍增期间原磁谱必须保留的质量宽度

取三维最近邻、零场无限体积自由态，$v=\chi(\beta)$ 是严格亚临界的真实热钟。零横动量的单自旋 Stieltjes 质量记为 $\tau=2(\cosh E-1)$，用易感率权归一为概率谱 $\Pi_v$。在轴向动量 $k$、$\lambda=2(1-\cos k)$ 下写
$$
   H_v(\lambda)=\widehat G_{\beta(v)}(k e_1)/v
      =\int\frac{\tau}{\tau+\lambda}\,\Pi_v(d\tau),\qquad
                        H_v(n(v)^{-2})=\tfrac12.                     \tag{1}
$$
对大 $v$，$H_v(0)=1$、$H_v(4)=O(1/v)$，在归一频率范围内严格递减，故 $n(v)$ 唯一且连续。极大能量若以接触项实现，核按 $\tau=\infty$ 的极限取值。$n(v)$ 的格单位来自实际磁谱，它可以小于由谱底定义的指数长度。

设 $q_c(r)\asymp r^{-3/2}(\log r)^a$，$a>0$。固定 $1/2<\theta<2/3$、$\kappa>0$，取 $K>\kappa+a/(2/3-\theta)$。在**每个**充分晚的 $[w,w(\log w)^K]$ 中可取一整段真实易感率 $[v_*,2v_*]$，并固定 $n_*=n(v_*)$，使对这段中的**每个** $v$ 和所有 $1\le y\le(\log w)^{2\theta\kappa}$ 有
$$
 H_v(y/n_*^2)\ge c\, y^{-1/(2\theta)},\qquad
 \Pi_v\{n_*^2\tau\le 6\}\ge c .                                    \tag{2}
$$
特别地，存在常数 $c_\theta>0$，使在同一真实温段
$$
 \Pi_v\{n_*^2\tau>M\}\ \ge\ c_\theta M^{-1/(2\theta-1)}
       \quad\left(1\le M\le c_\theta(\log w)^{(2\theta-1)\kappa}\right).
                                                                         \tag{3}
$$
取任意预定的大倍率，低侧及高侧分别保留真实总易感率的正常数份额。各阈值共用同一批温度和同一能量单位。因而若在一列这样的完整温窗，归一易感率除 $o(1)$ 外始终由一枚质量、或由任一个固定倍率宽的移动质量带支付，则该联合两点与温度历程已被排除。即使带外未归一易感率本身发散，仍适用。这一结论不要求场切向高斯，亦不以当前宏观四点的小量给谱份额定价。

## 用较早温度的真实磁盒检验较晚的谱

记 $u_{\beta,r}=\sum_{Q_r}G_\beta$。对 $\beta$ 在临界左邻域，原轴动量与盒质量有统一的两侧比较
$$
      c u_{\beta,r}\le \widehat G_\beta(k_re_1)
                    \le C u_{\beta,r}+C,\qquad
                 2(1-\cos k_r)=r^{-2}.
$$
实空间取正高斯窗，动量空间的坐标单调性和轴 Poisson 核的比值给第一边；只留 $\|p\|_1\le k_r$ 的频率球，再用原轴动量比较给另一边。实数 $r$ 的取整只改常数。[真正亚临界的双向比较 (11)](finite-cost-clock.md) · [原转移谱的归一](../../critical-3d-ising-free-tangent/work/massive-momentum-window.md)

若 $v_2\ge v_1\gg1$、$n_1=n(v_1)$，在较早温度有 $u_{\beta(v_1),n_1}\ge c v_1$。对每一实格二点用 GKS 升温，随后在较晚温度再用同一比较，得
$$
                     H_{v_2}(n_1^{-2})\ge c\,v_1/v_2 .              \tag{4}
$$
只在同一温度作频率与空间平均的比较，升温时传递的是正的实空间盒质量。另有 $|\widehat G_{\beta(v_2)}(k)-\widehat G_{\beta(v_1)}(k)|\le v_2-v_1$，因为 $G_{\beta(v_2)}-G_{\beta(v_1)}$ 逐点非负且总质量恰为 $v_2-v_1$。

取 $R(v)$ 为 $u_{c,R(v)}\asymp v$ 的自然半径。两侧对数幂包络与 MMS 给 $R(v)\asymp v^{2/3}(\log v)^{-2a/3}$。由 $u_{\beta(v),n(v)}\ge c v$ 和 $u_{\beta(v),n(v)}\le u_{c,n(v)}$，有 $n(v)\ge cR(v)$。转移谱质量下缘满足 $\tau\ge\xi_\beta^{-2}$（$\xi_\beta$ 为轴向指数长度），故 $n(v)\le \xi_\beta$；同温 DCP 锐长度内的点态下盖在 $R(v)$ 给 $\xi_\beta\le C R(v)(\log v)^a$。最后的长度比较只需 $H_{R(v)}$, $R(v)^{-1/2}\sum_{l\le R(v)}(l+2)q_c(l)$ 都为 $O((\log v)^a)$。[原同温长度界 (1)、(3)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

在 $[w,w(\log w)^K/2]$ 取 $n(v)/v^\theta$ 的最大点 $v_*$。上面两侧的半径界及 $K$ 的选择使右端的值大于 $[w,w(\log w)^\kappa]$ 中的上确界。确实取对数后有漂移 $(2/3-\theta)\log v$，在此窗内对数幂项允许的总摆幅至多 $a\log\log w+O(1)+o(1)$。因而对 $1\le D\le(\log w)^\kappa$，
$$
                  n(v_*/D)\le n_*D^{-\theta} .
$$
给定 $v\in[v_*,2v_*]$，在 (4) 取 $v_1=v_*/D$，再用 $H_v$ 对其频率参数递减，得到 $H_v(D^{2\theta}/n_*^2)\ge c/D$。在本窗的这些频率均为真实格轴动量，因为 $n_*$ 以 $w$ 的正幂增长。又由频率增量的绝对值上盖，有 $H_v(n_*^{-2})\le(v_*/2+v-v_*)/v\le3/4$。在 $n_*^2\tau>6$ 上该频率的核大于 $6/7$，故低侧至少占 $1/8$。最后在频率 $D^{2\theta}/n_*^2$，$n_*^2\tau\le M$ 的整份贡献至多为 $M D^{-2\theta}$；取 $D=(C'M)^{1/(2\theta-1)}$，使它小于 $c/(2D)$，即得 (3)。

这也覆盖允许不规则磁峰的整个剩余边际。只须全尾 $q_c(r)=r^{-3/2+o(1)}$，便有 $n(v)=v^{2/3+o(1)}$，由上述同温量在 $R(v)$ 均至多为 $R(v)^{o(1)}$。在任何固定 $\eta>0$ 的 $[w,w^{1+\eta}]$ 中同样取一倍增段，$1\le D\le w^{\eta/2}$ 均可使用，因 $v^{2/3-\theta+o(1)}$ 的终值大于前半窗上确界。因此 (2) 的 $y$ 可直至 $w^{\eta\theta}$，(3) 的 $M$ 可直至 $c_\theta w^{\eta(2\theta-1)/2}$。若 $\eta$ 很大，应用时先缩到一个小的固定 $\eta'>0$，或直接注意 $D^{2\theta}/n_*^2\le n(v_*/D)^{-2}$，故该频率仍在格范围内。$[v_*,2v_*]$ 在真实 $\beta$ 时钟中有正长度，绝对长度至少 $1/(12v_*)$，因为原最近邻真热微分 $dv/d\beta=6v^2\Pr(S)\le6v^2$。[两根实际分离的热钟 (1)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

## 同一温段的有限极点与接触质量

若沿一列入选温段的 $n_*/R(v_*)$ 有界，可直接消去逃向高质量的份额。对任一固定 $y\ge1$，整段内
$$
 \limsup H_v(y/n_*^2)\le C y^{-3/4}.
$$
由轴–盒比较的上侧和临界包络，$u_{c,n_*/\sqrt y}/v\le C y^{-3/4}$ 在先固定 $y$ 后的上极限一致成立。这里也用 $v\asymp v_*$ 和 $n_*\asymp R(v_*)$。归一 $\Pi_v$ 在 $n_*^2\tau\ge y$ 的质量至多为 $2H_v(y/n_*^2)$，所以各弱极限在高质量方向均紧。由 (3)，每个弱极限又有无界支撑。结果是，对每个固定 $m<\infty$，在这列倍增段的所有温度，即使事后挑选 $m$ 个任意真实极点，余下易感率仍至少为 $c_m v$。若无此常数，就可抽出几乎全部质量由 $m$ 个移动原子承担的子列。紧性使其极限至多有 $m$ 个原子，与无界支撑矛盾。同一反证也适用于 $m$ 个各自宽至固定能量倍率的区间捕捉 $1-o(1)$ 份额：正极限中心的这些区间只覆盖有界质量，逃至无穷的区间因紧性至多带走 $o(1)$，趋零中心的区间只能在极限抵达零。

故在一般正对数幂历程，即使允许任意固定多个移动谱带，若它们在全部晚温度占去易感率的 $1-o(1)$，则**每一列**上述最大点都必须有 $n_*/R(v_*)\to\infty$。而只许一个固定倍率带时，(2)、(3) 直接冲突，无需这个附加的磁半径配准。这里所证的谱宽容许无限离散谱，不能据此宣称具有绝对连续部分。

## 不能由相邻根的分离偏置独自支付的热流

记 $Y_\lambda=\tau/(\tau+\lambda)$、$W(v)=\int_0^4\operatorname{Var}_{\Pi_v}(Y_\lambda)\,d\lambda/\lambda$。这份总谱宽同时容许正常数份额相距很远的两带和较密的多带。对每个固定 $K>6a$，$w_2=w(\log w)^K$、$T=\log(w_2/w)$，有模型常数 $c_{a,K}>0$ 使
$$
              \liminf_{w\to\infty}\frac1T
                     \int_w^{w_2}W(v)\,d\log v\ge c_{a,K}.          \tag{5}
$$
只设平方边际的 $r^{-3/2+o(1)}$ 时，在任意固定 $w_2=w^{1+\eta}$ 中亦成立。这项平均由谱宽本身支付，允许个别温度的 $W$ 很大。前节的倍增子段则保证至少一处无需积分高、低能间距就已有正常数相对份额。

为证，$\partial_{\log\lambda}H=-E[Y_\lambda(1-Y_\lambda)]$ 给
$$
 -\partial_{\log\lambda}\log\frac{H}{1-H}
       =1-\frac{\operatorname{Var}(Y_\lambda)}{H(1-H)} .
$$
固定充分大的 $D$，$\lambda_-=n(v)^{-2}$、$\lambda_+=n(v/D)^{-2}$。若 $\lambda_+>\lambda_-$，在两者间 $c/D\le H_v\le1/2$，由 (4)。积分得到
$$
       2\log[n(v)/n(v/D)]\le \log(CD)+CD\,W(v).                     \tag{6}
$$
当左侧非正亦成立。用 $X(x)=\log n(e^x)$ 对 (6) 在 $w\le v\le w_2$ 积分。在单位 $d\log v$ 下，$X(\log v)-X(\log v-\log D)$ 的积分只余两端各宽 $\log D$ 的积分。前述 $cR(v)\le n(v)\le C R(v)(\log v)^a$ 使 (6) 左侧的积分除以 $T$ 至少为 $(4/3-2a/K-o(1))\log D$。取 $D$ 固定到使其与 $\log(CD)$ 有严格正的余量，得 (5)。一般平方边际的固定幂温窗用 $X(x)=2x/3+o(x)$，相应系数为 $4/3-o(1)$。

这份收支可与原最近邻的分离试验合并。在实际温度取两枚普通磁腿和一枚有向最近邻键，$Z$ 是合并后的外端位移，$S$ 为两枚有源根在整图分离。置
$$
 b_v(k)=E[\cos(k Z_1)\mid S]-(1-\lambda/6)H_v(\lambda)^2,\quad
 \mathcal D(v)=E[L(Z_1)\mid S]-E L(Z_1),\quad
 L(j)=\int_0^\pi(1-\cos(kj))\cot(k/2)\,dk .
$$
$E$ 未加条件时即两条普通磁腿加一次真实格步。由热微分 $\partial_v(vH_v)=E[\cos(kZ_1)\mid S]$ 及上面的 Stieltjes 恒等式，直接有
$$
 \begin{split}
 \mathcal S(v)&=\int_0^4(1-H_v(\lambda))\,d\lambda/\lambda
                 =E_{\Pi_v}\log(1+4/\tau),\\
       \partial_{\log v}\mathcal S(v)
       &=1+W(v)+\mathcal D(v)-H_v(4)+\tfrac16\int_0^4H_v(\lambda)^2d\lambda .
                                                                    \tag{7}
 \end{split}
$$
亚临界的二阶矩允许在每个紧温段换序；$d\lambda/\lambda=\cot(k/2)\,dk$。由原红外界 $H_v(\lambda)\le\min(1,C/(v\lambda))$，最后两项都是 $O(1/v)$。[同一对真实磁腿的易感率时钟 (1)–(4)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

有 $2\log R(v)-C\le\mathcal S(v)\le2\log R(v)+2a\log\log v+C$。上盖由质量下缘和 $\xi_\beta$ 比较。下盖可直接用正空间层和。实际磁端第一坐标的每站边际概率至多为其零层值，后者 $\le C/R(v)$。在零层的 $R(v)$ 以内用临界包络求和；外部每枚边长 $l$ 的二幂环至多 $C l^2q_\beta(l)$，由同温三维固定内倍径壳的磁质量除以 $l$ 支付。求和再除以 $v$ 得界。故 $E\log(1+|X_1|)\ge\log R(v)-C$。又有 $L(j)=2\log(1+|j|)+O(1)$，从 $\cot(k/2)=2/k+O(k)$ 及余弦积分即得。将 $\mathcal S$ 按普通磁腿的位置律展开，得到所需下盖。于是当 $\log(w_2/w)/\log\log w_2\to\infty$ 且 $w\to\infty$，
$$
 \frac1T\int_w^{w_2}[W(v)+\mathcal D(v)]\,d\log v\longrightarrow\tfrac13 .
                                                                    \tag{8}
$$
此处 $T=\log(w_2/w)$。由 (6) 的同一端点估计，(5) 此时可用一个固定 $c>0$，所以 $\mathcal D$ 自身的平均上极限至多 $1/3-c$。在 $w_2=w(\log w)^K$ 时，(8) 的 $1/3$ 有至多 $2a/K+o(1)$ 的两侧误差。该式对有号的端距偏置取积分，没有预设其符号。

另外，在每个 $K>6a$ 的同一整段热钟上，有一个固定的、较低的实际轴向动量 $k$，使
$$
 -\frac6T\int_{\beta(w)}^{\beta(w_2)}
    \frac{v\,\operatorname{Cov}_{\beta}\{\cos(k Z_1),\mathbf1_S\}}
             {1-H_v(\lambda)}\,d\beta
                       \ \ge\ \tfrac13-2a/K-o(1).                   \tag{9}
$$
取 $\lambda=2(1-\cos k)=[C R(w_2)(\log w_2)^a]^{-2}$，固定 $C$ 足够大，保证 $\lambda \xi_{\beta(v)}^2\le1$。令 $d=1-H_v(\lambda)$，由 (1) 有 $d\asymp\lambda E_{\Pi_v}(\tau^{-1})$；后一矩等于普通磁腿一坐标二阶矩的一半。该坐标的零层边际界给下盖 $c R(v)^2$，质量隙给上盖 $C R(v)^2(\log v)^{2a}$。热微分准确地给
$$
    \partial_{\log v}\log(d/v)=-b_v(k)/d-d+\lambda H_v(\lambda)^2/(6d).
$$
其中 $\lambda/d=O(R(w)^{-2})$。对整段积分，用上述 $d$ 的端点下、上盖，得到 $T^{-1}\int[-b_v(k)/d]\,d\log v\ge 1/3-2a/K-o(1)$。最后用 $dv/d\beta=6v^2\Pr(S)$，条件分离的分母恰好抵消，给 (9)。这样，一个实际温段既需由 (5) 支付磁谱宽度，也需由 (9) 支付同一低频最近邻热流的有号偏置。这两项各有正常数预算；还未证明各自的主要贡献发生在同一个瞬时温度。

上述论证排除了单移动质量支配的整段真实热历程。裸的正对数幂临界两点本身仍可与每段都具有所需宽度和根分离偏置的亚临界热流并存；本文未导出该临界包络的无条件矛盾。

## 每个亚临界温度去掉谱底以后

在同一正对数幂包络上另假定临界场所有切向高斯，记 $\delta=\beta_c-\beta$、$s_\delta=\delta^{-2/3}[\log(1/\delta)]^{-a/3}$。可以选 $M_\delta\to\infty$、整数 $m_\delta\to\infty$，使在**每个**充分晚的真实温度，删掉整段 $E\le M_\delta/\xi_\beta$ 并再任删 $m_\delta$ 个可依 $\beta$ 选择的磁极点，剩余的未归一易感率 $\chi_{\rm rem}$ 仍有
$$
       \frac{\delta\,\chi_{\rm rem}}
                          {[\log(1/\delta)]^{a/2}}\longrightarrow\infty .
                                                                    \tag{10}
$$
(3) 用易感率本身归一，(10) 改用温差读取全部晚温度上的带外磁量。

确实，对每个预定固定 $A>0$、$r=\lfloor A s_\delta\rfloor$，有 $\delta u_r/\sqrt{H_r}\asymp_A1$，$H_r=u_r/r^{3/2}$。正宽窗的真实半方差温宽下盖为 $c\sqrt{H_r}\,d_r^{-1/4}$（温差单位为 $1/u_r$）。因 $d_r\to0$，在该 $\beta$ 的宽窗方差至少保留一半临界值。取支撑含于 $Q_{r/2}$ 的固定形状宽窗，它的方差至多 $C r^3u_{\beta,r}$，因此 $u_{\beta,r}\asymp u_r$。常数可独立于 $A$；起始温度可依此固定选择。[真实首碰的半方差温带 (13)](current-encounter.md#从普通-fk-割键到四磁源首次命中)

令 $F_\beta(\lambda)=vH_v(\lambda)$、$\lambda=r^{-2}$。上述轴–盒比较给 $F_\beta(\lambda)\asymp u_r$，也适用于 $r$ 的预定固定倍数。在 Stieltjes 表示中，$\tau\le\lambda/B$ 对 $F_\beta(\lambda)$ 的贡献至多 $(2/B)F_\beta(\lambda/B)$，$\tau\ge B\lambda$ 的贡献至多 $2F_\beta(B\lambda)$。对数幂包络使两项相对于 $u_r$ 各至多 $C B^{-1/4},C B^{-3/4}$，这里先取固定大 $B$，再送 $\delta\downarrow0$，$C$ 可只依模型和包络。于是 $\lambda/B\le\tau\le B\lambda$ 的真实易感率至少 $c u_r$。任取固定任意大的 $A$，此带含有真实质量即给 $\xi_\beta\ge c A s_\delta$，故 $\xi_\beta/s_\delta\to\infty$。

给定任意有限 $m$，把 $r$ 取在 $A s_\delta,B_1A s_\delta,\ldots,B_1^m A s_\delta$，固定 $B_1>B$。所得 $m+1$ 个能带不交，且对任何先固定的 $M$，它们在充分晚时全部高于 $M/\xi_\beta$。任删 $m$ 个原子仍留至少一带，它贡献 $c A^{3/2}\delta^{-1}[\log(1/\delta)]^{a/2}$。先对各固定 $A,m,M$ 取全尾，再送 $A$ 至无穷并慢对角放大 $m,M$，即得 (10)。例如若真实冷谱在任何一列晚温度除去一枚孤立 OZ 极点后只剩 $O(\delta^{-1}[\log(1/\delta)]^{a/2})$ 的磁易感率，就已排除全高斯。固定温度的远距单极渐近没有给这种随温度的总谱余量上盖。

同一结论还给相邻根分离在物理温度中的费用。$p(v)=\Pr_{\beta(v)}(S)$，由 $dv/d\beta=6v^2p(v)$，
$$
 \frac1\delta\int_{\beta_c-\delta}^{\beta_c}p(\chi(\beta))\,d\beta
   =\frac{1}{6\delta\,\chi(\beta_c-\delta)}
   =o([\log(1/\delta)]^{-a/2}).                                     \tag{11}
$$
因此每个 $[\beta_c-\delta,\beta_c-\delta/2]$ 中，占 $1-o(1)$ 的真实温度历时上有 $p=o([\log(1/\delta)]^{-a/2})$，其中小量可按 (11) 慢选。在这些温度和其余全部晚温度，(10) 皆保有同一带外易感率结论。

若从任意预定的小温差 $\delta$ 出发，取上文的 $w=\chi(\beta_c-\delta)$，则 (2) 的整段实际温差都位于
$$
   c\,\delta[\log(1/\delta)]^{-K-2a-1}
                 \le \beta_c-\beta\le\delta .
$$
因同温原泡热界给 $\delta w\le C(\log w)^{2a+1}$，而在任何更大 $v\le w(\log w)^K$ 仍有 $(\beta_c-\beta(v))v\ge1/6$；并有 $\log w\asymp\log(1/\delta)$。这样选取的真实温度上下端允许测量同一组固定能带。小分离的高历时比例在 (11) 的每个固定比例温段上成立，未将它自动移到这个较短的倍增子段。[原易感率、实际温差与泡 (4)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较)
