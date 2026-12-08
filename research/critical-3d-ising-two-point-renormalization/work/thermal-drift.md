# 真实温度的磁斜率与易感率倍增宽度

设 $\beta<\beta_c$，写 $v=\chi(\beta)$、$B(\beta)=\sum_xG_\beta(x)^2$、$\beta(v)=\chi^{-1}(v)$，并记 $D(\beta)=-\sum_{x,y,z}U_{4,\beta}(0,x,y,z)$。所有观测均取三维最近邻、零场、无限自由态。定义
$$
 p(\beta)=\frac{\chi'(\beta)}{6\chi(\beta)^2},\qquad
 W(v)=v[\beta(2v)-\beta(v)] .
$$
$p(\beta)$ 是两份真正有源电流从相邻根出发、各按 $G_\beta/v$ 抽外端时，在并图保持分离的概率。接用下述仓内的首次命中与加权交点估计，所有充分近临界的无序温度均有
$$
 p(\beta)\le \frac C{[1+\log B(\beta)]^{1/4}},\qquad
 (\beta_c-\beta)v\ge W(v)\ge c[1+\log B(\beta)]^{1/4}
                       \ge c'[\log\log v]^{1/4}.                       \tag{1}
$$
右端同样可用 $c''[\log\log(1/(\beta_c-\beta))]^{1/4}$。这给[既有严格热钟发散](../../critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)一个速度，也适用于零场易感率仅在 $v$ 与 $2v$ 之间的温度段。

若 $p_*=3/2$，设 $g(s)=\sup_{r\ge e^s}\log(2+B_r)/\log r$，其中 $B_r=\sum_{Q_r}G_{\beta_c}^2$，$g(s)\downarrow0$。写 $n=\log\log v$。全部充分大的 $v$ 上有
$$
 p(\beta(v))\le C\left[\frac{1/\log n+g(n)}n\right]^{1/4},
 \qquad W(v)\ge c\left[\frac n{1/\log n+g(n)}\right]^{1/4}.          \tag{2}
$$
若进一步存在固定 $A>1,\eta>0$，使临界平方和满足 $B_{\lfloor r^A\rfloor}\ge(1+\eta)B_r$ 于所有大半径，便存在 $\gamma>0$ 使
$$
 \frac{D(\beta)}{v^4}\le C(\log v)^{-\gamma},\quad
 p(\beta)\le C(\log v)^{-\gamma/4},\quad
 W(v)\ge c(\log v)^{\gamma/4}.                                       \tag{3}
$$
这包含 $q_c(r)\asymp r^{-3/2}(\log r)^a$、$a>0$ 的候选轨迹。对每个这样的空间包络，可排除沿真实温度子列出现 $\chi(\beta)=O((\beta_c-\beta)^{-1}[\log(1/(\beta_c-\beta))]^b)$、$b<\gamma/4$。式 (3) 同时给实际暖态磁化 $\langle\sigma_0\rangle_{\beta,h}$ 的零场线性范围，见末节。

## 由一个方向的热键估计原热钟

在很大立方窗用源 $f=\mathbf1_{Q_R}$，记 $F_x=(G_\beta f)(x)$。原逐键首次命中式给
$$
 -\kappa_4\!\left(\sum f_x\sigma_x\right)\ge
 c\sum_{\substack{(u,v')\\v'=u+e_1}}F_u F_{v'}^3\tau_{u,v'}^4,\qquad
 \tau_{u,v'}=\frac{\operatorname{Cov}(\sigma_u\sigma_{v'},(\sum f_x\sigma_x)^2)}
                    {2F_uF_{v'}} .
$$
这里 $v'$ 是顶点。近临界时 $c$ 可固定。先在有限自由宿主取值，再固定 $R$ 耗尽。左边除以 $|Q_R|$ 至多是 $D(\beta)$，由负四点核非负。在深度至少 $k$ 的内键上，$F_u,F_{v'}$ 与 $v$ 相差至多 $\sum_{|x|_\infty\ge k}G_\beta(x)$，而两枚窗端的未归一分离权和全空间值至多相差 $2v\sum_{|x|\ge k}G_\beta(x)$。在每个固定 $\beta<\beta_c$ 先令 $R\to\infty$，再令 $k\to\infty$，故
$$
                           c p(\beta)^4\le D(\beta)/v^4.                \tag{4}
$$
所有首次点来自同一方向的真实键，所以每站归一没有额外体积因子。亚临界自由端的加权交点界另给 $D(\beta)/v^4\le C/[1+\log B(\beta)]$。结合两侧，并用
$$
 \beta(2v)-\beta(v)=\int_v^{2v}\frac{dw}{6w^2p(\beta(w))},
$$
$B$ 随逆温非减，得到 (1) 前两式。暖侧 $B(\beta)/\log(1/(\beta_c-\beta))\to\infty$，并有 $c/(\beta_c-\beta)\le v\le C/(\beta_c-\beta)^2$，故可换成所述两种迭代对数。下面给出 (2)–(3) 所用的同温改进。[逐键首次命中 (11)](../../critical-3d-ising-yang-mills-transfer/work/current-encounter.md#从普通-fk-割键到四磁源首次命中) · [同温自由端与加权交点 (1)–(5)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md) · [亚临界平方和及温度上界](../../critical-3d-ising-lorentzian/work/marginal-bubble-response.md)

## 对典型的真实暖端恢复远腿比

取 $Y$ 的原分布 $G_\beta(y)/v$，并令 $L=\lfloor v^{1/8}\rfloor$。除去概率 $O(v^{-1/4})$，有 $|Y|_\infty>2L$ 且
$$
 \sup_{|w|_\infty\le L}\left|G_\beta(Y-w)/G_\beta(Y)-1\right|
                   \le v^{-1/8}.                                     \tag{5}
$$
为证，红外给 $P(|Y|\le2L)\le C L^2/v$。在 $|y|>2L$ 沿近邻路径用同温加性梯度，绝对差至多 $C L q_\beta(\lfloor c|y|\rfloor)/|y|$，其中 $c>0$ 固定。这个加性形式亦由原式 (5.49)–(5.50) 中 $a\log(2b/a)\le Cb$ 得到。对半径至 $\sqrt v$ 的壳用红外，此后用 MMS 的 $\sum_r (1+r)^2q_\beta(\lfloor cr\rfloor)\le C v$，得到 $\sum_{|y|>2L}\sup_{|w|\le L}|G_\beta(y-w)-G_\beta(y)|\le C L\sqrt v$。按 $Y$ 抽样后，除法的 $G_\beta(Y)$ 正好消去，Markov 即得 (5)。[Aizenman–Duminil-Copin，§5.5](https://arxiv.org/html/1912.07973v4#S5.SS5)

暖图较小尺度也可与临界值作逐点比较。令 $Z=\lfloor v^{1/4}\rfloor$，对 $|x|\le v^{1/16}$ 在 $Q_Z$ 取自由宿主。临界六面像的损失至多 $C/Z$，因所有像点至少在距根 $cZ$ 处。在此自由宿主降温的损失至多 $C(\beta_c-\beta)Z$，由 Lebowitz 的两腿乘积在宿主内求和、Cauchy–Schwarz 及红外平方和 $O(Z)$。用无限同温图上盖这个自由图及 $\beta_c-\beta\le C v^{-1/2}$，并用 $G_c(x)\ge c/(1+|x|)^2$，得到
$$
 (1-C v^{-1/8})G_c(x)\le G_\beta(x)\le G_c(x)
                 \qquad(|x|\le v^{1/16}).                            \tag{6}
$$
因此该区暖泡 $B_{\beta,r}$ 与 $B_r$ 的相对误差亦为 $O(v^{-1/8})$。指数长度满足 $\xi(\beta)\ge c\sqrt v$，由 $v\le C\chi_{\lceil\xi\rceil}(\beta)$ 和滑动红外得到。[自由宿主反射与红外](cylinder-resolvent.md) · [长度与集成磁腿 (1)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md)

## 把原环选择放进同一亚临界温度

在 $D(\beta)/(2v^4)$ 的逐根上盖中，四枚外端独立按 $G_\beta/v$ 抽样，所读数为四源根交集大小的倒数；在任一确定标点集上，四源漏标概率由两份源加真空的漏标概率上盖。每组指定一枚外端为长腿，(5) 的任一例外端直接用一支付，总费用 $O(v^{-1/4})$。以下源律始终使用实际 $\beta$。[自由端切换 (3)](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md)

对 (2)，沿用[两环稀有失败的换源与积分 (2)–(4)](critical-response.md)，把其中距离参数取为 $d=v^\epsilon$，其中 $\epsilon>0$ 固定充分小。亦可直接取那里的 $n=\log\log v$、最外中环 $b_2=\lfloor v^\epsilon\rfloor$，使全部外保护半径及固定幂转换区都小于 $v^{1/32}$。内环的 $w=\min\{\log n,\epsilon_0/g(n)\}$、$a_1,b_1,s,a_2$ 保持原定义，故 $a_2=v^{o(1)}$，$\log\log b_2=n+O(1)$。由 (6)，暖态各环的 $\Theta_i\asymp\log(B_{\beta,b_i}/B_{\beta,a_i})$ 仍分别至少为 $c\log n,cn$，$B_{\beta,a_2}\ge cnw$。换源前后的长腿比由 (5) 同时支付所有转换点和保护区，第一中环到转换点的短远比及第二中环移动两根的首腿比较用 (6) 和临界加性梯度。二者相对误差均比 $1/n^2$ 小。各保护环仍有 $q_\beta(t/2)\le q_c(t/2)\le Ct^{-5/4}$。

一次 Panis 转换亦在同一 $\beta$ 有效。中间选取正则尺度的上限小于 $\xi(\beta)$。转换事件的源无源保护费用可由临界加号一臂 $m^+_{r,c}\le C r^{-1/2}$ 支付，内段条件连通分母在转换点上由 (6) 上盖其倒数 $C M^2$。故同一稀有事件的不等式 $x\le pp'+C\sqrt{x/\log s}+C/s$ 在暖图成立。加权方差的逐壳推导适用于 $\beta_c/2\le\beta\le\beta_c$，见上引自由端估计 (5)。积分 $e^{-\lambda}d\lambda$ 并吸收 (5) 的例外端成本，得
$$
 D(\beta)/v^4\le \frac{C}{n}\{1/\log n+g(n)\}.
$$
由 (4) 并在 $[v,2v]$ 中使用右边的单调性即得 (2)。[Panis，定理 5.3、引理 5.4–5.6](https://arxiv.org/html/2406.15243v2#S5)

对 (3)，直接给出自由端所需的跨环计数。取 $h=16$，一个中环从 $m$ 到 $b=\lfloor m^A\rfloor$，内外分别加 $m^{1/h^2},m^{1/h}$、$b^h,b^{h^2}$ 的保护层。由 (6) 和前提，$B_{\beta,b}-B_{\beta,m}\ge c_\eta B_{\beta,b}$，且 $B_{\beta,2b}\le C B_{\beta,b}$。真实两份源加真空根分量在其中的共同点数，一阶矩至少 $c(B_{\beta,b}-B_{\beta,m})$，二阶矩至多 $C(B_{\beta,b}-B_{\beta,m})B_{\beta,2b}$，由 (5) 的远端比和两访界。一致地以至少 $c_*>0$ 的概率留下 $c B_{\beta,b}$ 个共同点。各保护层的首次返回、剥离余图横穿损失趋零。给每个中环独立放密度 $1-e^{-1/T}$ 的标记，只要 $T=o(B_{\beta,b})$，局部唯一穿越分量在中环共用标点的概率至少 $c_*/2$。这些局部事件的失败意味着试验未能辨认共同点。若实际两根分量在全部中环漏标，则各处局部试验都失败。[原圈的保护及定量转换](../../critical-3d-ising-lorentzian/work/logarithmic-current-mixing.md) · [标记到四源的传回](../../critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

从 $m_1=\lceil\exp(\sqrt{\log v})\rceil$ 起，每次把 $m$ 改为 $\lceil m^P\rceil$，其中 $P$ 是足够大的固定幂，使前一完整事件的外半径到后一完整事件的内半径容纳两层转换。末个完整事件及它所需的保护幂限定在 $v^{1/32}$ 以前。于是可用 $k\ge c_P\log\log v-C_P$ 个环。在每次内外混合中先做正则远端的转换权比较，再以第二层正则转换点给一般远端共同的内事件锚值。两层的正则尺度都在 $\xi(\beta)$ 内，余图一臂及内段分母与上一段的一次换源相同。因此旧的绝对混合误差 $C/\sqrt{\log s}$ 对本温度、指定的好端点一致，$s$ 为上一完整事件的外缘加一。此处不把暖态任意远端都视为正则。把独立标记先积分再用层集即可为局部失败求积，总失败概率至多
$$
 (1-c_*/2)^k+Ck(\log m_1)^{-1/2}\le C(\log v)^{-c_1}
$$
对某个 $c_1>0$ 成立。由 $B_{\beta,m_1}\ge c\sqrt{\log v}$，取 $T=(\log v)^\gamma$、$0<\gamma<\min(c_1,1/2)$。四源交集若至多 $T$ 个点，漏标概率至少 $e^{-1}$；因此其倒数期望至多 $C(\log v)^{-\gamma}+O(v^{-1/4})$，得到 (3)。$\gamma$ 可依固定的幂环增长参数及原模型。

## 两侧热费用与实场

例如 $q_c(r)\asymp r^{-3/2}(\log r)^a$、$a>0$ 时，MMS 各向比较给 $B_r\asymp(\log r)^{2a+1}$，选充分大的固定 $A$ 得到要求的平方和增量。(6) 给 $B(\beta)\gtrsim(\log v)^{2a+1}$。反向在 $|x|\le v$ 取临界上盖，外面以 $C v^{-3/2}(\log v)^a$ 支付一条腿，另一条求和为 $v$，故 $B(\beta)\asymp(\log v)^{2a+1}$。Aizenman–Fernández 零场热不等式给 $\chi'(\beta)\ge cv^2/B(\beta)$ 在近临界成立。因此
$$
 c(\log v)^{\gamma/4}\le W(v)\le C(\log v)^{2a+1},\qquad
 c[\log(1/\delta)]^{\gamma/4}\le\delta\chi(\beta_c-\delta)
               \le C[\log(1/\delta)]^{2a+1}.
$$
末式用 $\delta=\int_v^\infty dw/(6w^2p(\beta(w)))$，全尾的 $\int_v^\infty (\log w)^{2a+1}\,dw/w^2$ 为 $O((\log v)^{2a+1}/v)$，且 $\log v\asymp\log(1/\delta)$。这两侧约束的对象是候选空间慢变轨迹必须配备的实际热斜率及温宽。[Aizenman–Fernández，(A.4)](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf) · [同温磁量时钟 (1)](../../critical-3d-ising-free-tangent/work/massive-kinetic-clock.md)

混合 Lee–Yang 下界给 $m_\beta(h)\ge hv/[1+h^2D(\beta)/(6v)]$，上界为 $hv$。故 (3) 还要求 $m_\beta(h)/(hv)\to1$ 于所有 $h^2v^3=o((\log v)^\gamma)$ 的真实温度和场，首次减半场 $h_{1/2}(\beta)$ 满足 $h_{1/2}v^{3/2}\ge c(\log v)^{\gamma/2}$。一般端点的 (2) 证明给相同结论，只需把 $(\log v)^\gamma$ 换成 $n/(1/\log n+g(n))$。[同温场响应及其正谱比较](../../critical-3d-ising-lorentzian/work/ghost-crossover-scale.md)

两个调节量也可一起变化。令 $\mathcal L(x)=\log\log(1/x)$ 用于 (1) 的无条件情形，或用 $\mathcal L(x)=[\log(1/x)]^\gamma$ 用于 (3)。对所有充分小的 $\delta=\beta_c-\beta>0$ 和 $h>0$，
$$
 m_\beta(h)\ \ge\ c\min\{(h/\delta)\mathcal L(\delta)^{1/4},
                                  h^{1/3}\mathcal L(h)^{1/3}\}.
$$
给定场 $h$，取真实易感率 $w=\min\{v,h^{-2/3}\mathcal L(h)^{1/3}\}$ 的温度。若 $w\le h^{-2/3}$，Lee–Yang 分母的非线性项有界；若 $w>h^{-2/3}$，有 $\log w\asymp\log(1/h)$，同温四点上盖也使分母有界。于是真磁化至少为 $chw$，从该温度按 GKS 回到原 $\beta$，再代入 $v$ 的温度下界即可。因此沿 $h=\lambda\delta^{3/2}$、任固定 $\lambda>0$，同一实际暖态有 $m_\beta(h)/\sqrt\delta\ge c_\lambda\mathcal L(\delta)^{1/4}$。

原模型尚缺把 (3) 的对数增益提升为固定易感率幂的估计。这组上下界允许正对数幂的空间修正配备相应的亚临界热漂移，单靠 Aizenman–Fernández 上界与已得热下界尚不能排除这些剩余空间指数。
