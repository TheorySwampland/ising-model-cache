# 自由膜的两侧温度与齐次两点的共同振幅

取三维最近邻单位耦合 Ising，$c=\beta_c$。记 $p(\beta,h)$ 为每站压强、$e_\beta=\langle\sigma_0\sigma_{e_1}\rangle_{\beta,0}^{\rm f}$，于是 $\partial_\beta p(\beta,0)=3e_\beta$。在有序温度 $\beta_o=c+\delta_o$ 读正相的 $m_o,\chi_o,\Gamma_o(x)=\langle\sigma_0\sigma_x\rangle_{\beta_o}^{+}-m_o^2$。在无序温度 $\beta_w=c-\delta_w$ 读 $\chi_w,\Gamma_w=G_{\beta_w}$。临界零场核为 $G_c$。正对数分支指 $q_c(r)\asymp r^{-3/2}[\log(2+r)]^\alpha$、$\alpha>0$，允许比值不收敛。原窗磁量记作 $u_R=\sum_{Q_R}G_c$、$h_R=u_R/R^3$、$J_R=u_R^2/R^3$、$B_R=\sum_{Q_R}G_c^2$。

## 一个无序温度的能量和易感率不可同时过小

令 $a_\pm(t)=\pm(e_{c\pm t}-e_c)/t$，$f_\pm(t)=p(c\pm t,0)-p(c,0)\mp t\,p'(c,0)$。只给定真实无序温差 $t=\delta_w$，置 $v=\chi(c-t)$，选 $R$ 使 $u_R\asymp A v$，$A$ 是充分大的固定常数。则
$$
     f_-(t)\ge c_0 R^{-3},\qquad  a_-(t)(t v)^2\ge c_1 J_R .        \tag{A}
$$
特别在正对数分支，若沿一列 $a_-(t)\le C[\log(1/t)]^s$ 和 $t\chi(c-t)\le C[\log(1/t)]^\tau$，则 $s+2\tau\ge2\alpha$。例如原键能量的割线若有界，则同列 $t\chi(c-t)\gtrsim[\log(1/t)]^\alpha$。这个排除只用齐次零场的磁易感率和一枚近邻键的变温能量。

具体地，在大自由盒用不交边长 $R$ 的胞铺满其大部。在每胞取 $X_i=M_i/\sqrt{R^3u_R}$，$M_i$ 为该胞自旋和。全格临界 $\langle X_i^2\rangle_c\ge b>0$，因为两点非负，内部位移的和有 $u_R$ 的固定份额。在无序自由盒，这组正磁窗的协方差矩阵 $C^w$ 的每一行和至多 $C v/u_R$，由胞不重叠及全格易感率直接求和。在 $\exp(\sum_i X_i^2)$ 的展开中，每项的全部自旋系数非负。真实偶矩的逐项 Wick 上盖给其对数期望至多 $-\frac12\log\det(I-2C^w)\le (b/2)\#\{i\}$，其中 $A$ 已固定充分大。对临界律相对于该无序律的 Gibbs 相对熵使用 $\sum_iX_i^2$ 的变分下盖，每胞至少保住 $b/2$，远离盒边的真实临界方差先按固定 $R$ 作自由耗尽。每站熵极限正是 $f_-(t)$，得到首式。又 $f_-(t)\le3t^2a_-(t)$，即得次式。[同温正磁窗的实际偶矩上盖](bubble-four-point-bound.md#从原临界格点到场子列) · [两侧零场能量和 Gibbs 熵余项](thermal-energy-endpoint.md#两侧能量差的原自由盒上盖)

有序端也有一项只依赖实等温线的约束。令 $h_c(m)$ 使临界磁化等于 $m$，则
$$
  3\delta_o^2 a_+(\delta_o)\ \ge\
  3\delta_o e_o-p(c+\delta_o,0)+p(c,0)
       \ \ge\ \int_0^{m_o} h_c(m)\,dm .                              \tag{B}
$$
中项是有序正相相对于临界态的每站熵，在均匀场的变分下盖中对场优化即可。正对数分支的真实等温线上盖 $m_c(h)\le C h^{1/3}[\log(1/h)]^{2\alpha+1}$ 给 $a_+(\delta_o)\gtrsim(m_o^2/\delta_o)^2[\log(1/\delta_o)]^{-6\alpha-3}$，用的是 $m_o=\delta_o^{1/2+o(1)}$。另以无序态为有序正相的参照，GHS 使它在场 $h$ 的压强增幅至多 $\chi_w h^2/2$，同一变分得 $6\chi_w(\delta_o+\delta_w)(e_o-e_w)\ge m_o^2$。[临界等温线与有序端的实场匹配 (16)–(19)](thermal-field-amplitude.md#从低温有序侧的自发磁化接回临界窗)

两侧还须各自保留同一份临界空间热量。以 $\mathcal H_s=\sum_{z\in Q_s}\operatorname{Cov}_c(E_0,E_z)$ 记同向真实近邻键的热和，则
$$
       \min\{a_+(t),a_-(t)\}\ \ge\
                   c_2\mathcal H_{\lfloor c_3t^{-1/3}\rfloor}.       \tag{C}
$$
在边长 $l\asymp t^{-1/3}$ 的每胞只取一个方向的格键和 $Y$，令常数使 $t|Y-EY|\le1$。两种符号都可用 $e^x\ge1+x+c x^2$ 在此区间内的下盖，得到 $\log\langle e^{\pm t(Y-EY)}\rangle_c\ge c't^2\operatorname{Var}_c Y$。对每种符号，关于非负逐键剂量的对数配分减去临界线性项，在铁磁区内各偏导非负、各二阶混合偏导非负，分别由增键比较与 GKS 得到。因此全格同号变温的余项至少为各不交胞分别改温的余项之和，均以同一全格临界律作基准。除以宿主体积后取热力学极限，再用 $\operatorname{Var}_cY\ge c l^3\mathcal H_{\lfloor l/4\rfloor}$ 及 $f_\pm(t)\le3 t^2a_\pm(t)$ 得 (C)。例如当原逐键热相关下盖为 $c r^{-3}(\log r)^{-b}$、$b<1$ 时，两侧的能量割线都至少增长为 $[\log(1/t)]^{1-b}$。若 $b=1$，两侧都必须支付 $\log\log(1/t)$。所用的是整段温差，允许临界点邻近的瞬时热容有峰。

## 在相同实易感率的两侧定位磁量

先定一个有序温度，选无序温度使 $\chi_w=\chi_o=v$。对每个趋近 $c$ 的有序温度均可这样做，亚临界易感率连续增至无穷。记 $Q_j(k)=1/\widehat\Gamma_j(k)-1/v$，$j=o,w$，$W=Q_o-Q_w$，$\omega(k)=\sum_{i=1}^3(1-\cos k_i)$。所有频率位于基本周期胞，$dk$ 已除以 $(2\pi)^3$。有真实正测度 $d\rho=\widehat\Gamma_o\widehat\Gamma_w\,dk$ 以及两个有号的精确积分，
$$
  \int W\,d\rho=m_o^2,\qquad
  \int\omega W\,d\rho=3(e_o-e_w).                                    \tag{1}
$$
第一式使用 $\Gamma_o(0)=1-m_o^2$、$\Gamma_w(0)=1$。第二式对每根切向格键作相同一次差分，其两端的 $m_o^2$ 正好消去。这两项可在相同均匀磁化率的两份真实齐次零场核上直接读取。

写 $S=\delta_o+\delta_w$、$E=e_o-e_w$。有 $E\ge c_0 S$ 于固定临界邻域，因为每枚键对本身的热导是其方差，有一致正下盖，其余键的热导非负。存在固定 $b>0$ 足够小、$B<\infty$ 足够大，使
$$
 \begin{split}
 k_{\rm lo}=b(m_o^2/v)^{1/3},\qquad
 k_{\rm hi}=B\sqrt{E/m_o^2},\qquad
 \int_{k_{\rm lo}\le |k|\le k_{\rm hi}} [W(k)]_+\,d\rho(k)
                      \ \ge\ \tfrac12 m_o^2 .                        \tag{2}
 \end{split}
$$
若 $k_{\rm hi}$ 超出基本周期胞，就保留全部较高频率。证明的有号控制来自同一个原键插入。在均匀正场 $h$ 下加一枚正幽灵，把物理自旋的均值作为它们与幽灵的交叉相关，增广零场磁矩阵的逆在物理主块恰是截断磁矩阵之逆。增物理键时该逆矩阵的导数在二次型序大于等于负的邻接矩阵。故 $W(k)\ge-S A(k)$，其中 $A(k)=2\sum_i\cos k_i$。先在相同正场比较两温，再从上撤场，这两端各自的截断核均可和，GHS 给逐点支配及傅里叶极限。红外界 $\widehat\Gamma_j(k)\le C/\omega(k)$ 在非零动量的两端均适用，有序侧的常数磁化只在零模。于是 $\int\omega\,d\rho\le C$，$\int\omega[W]_+d\rho\le C E$。高于 $k_{\rm hi}$ 最多承担 $m_o^2/4$。而 $[W]_+d\rho/dk=[\widehat\Gamma_w-\widehat\Gamma_o]_+\le v$，低于 $k_{\rm lo}$ 也最多承担 $m_o^2/4$。结合 (1) 得 (2)。[增键后的逆磁矩阵序及真实幽灵 (1)–(3)](irreducible-magnetic-response.md#任意有号输出的原图上盖) · [原格的红外比较](https://arxiv.org/html/1912.07973v4#S5.SS3)

取 $u_R\asymp v$。三维全高斯的正对数分支已有 $m_o^2 v/J_R\to\infty$，故 (2) 的下沿满足 $R k_{\rm lo}\to\infty$。任一固定 $M$ 都有 $\int_{|k|>M/R}[\widehat\Gamma_w-\widehat\Gamma_o]_+\,dk\ge m_o^2-C M^3 J_R/v=(1-o(1))m_o^2$。因此在等易感率的两实温把全部谱差局限于任意固定倍的质量尺度，已与原点对角和原有序截断量同时冲突。若另有 $E=o(m_o^2)$，上沿也趋零，固定格频同样付不出 (1) 的磁量。在余下的实际带内，$\int_{|k|\le k_{\rm hi}}\omega\,d\rho\le C k_{\rm hi}$，由三维红外界积分可得。因此
$$
 \mathop{\rm ess\,sup}_{k_{\rm lo}\le|k|\le k_{\rm hi}}
    \frac{[Q_o(k)-Q_w(k)]_+}{S\omega(k)}
          \ \ge\ c\,\frac{m_o^2}{S}\sqrt{\frac{m_o^2}{E}}
       \qquad(E=o(m_o^2)).                                           \tag{3}
$$
这排除了实际能量升幅相对磁化平台很小，且上述中间带的逆磁核变化只有 $O(S\omega)$ 的联合历程。允许另外两端的动能有任意变化。这里旧的正相条件只给了下沿所需的 $m_o^2v/J_R$，(1)–(3) 本身在两实温上成立。[依真实截断易感率选择原半径的下盖 (3)](ordered-magnetic-return.md#一枚纯相在每个距离缺了多少临界磁权)

## 只与无序侧比较时须付整段平方泡

单独选 $\beta_w=c-\delta$，记 $v=\chi_w$、$E_-=e_c-e_w$、$Q_c=1/\widehat G_c$、$U=Q_c-Q_w$，以及 $d\rho_-=\widehat G_c\widehat\Gamma_w\,dk$、$\mathcal B_-=\int d\rho_-=\sum_zG_c(z)G_w(z)$。原对角和所有近邻键给
$$
 \int U\,d\rho_-=\mathcal B_-/v,\qquad
 \int\omega U\,d\rho_-=3E_-+v^{-1}\int\omega\,d\rho_- ,
 \qquad U(k)\ge v^{-1}-\delta A(k).                                  \tag{4}
$$
逆矩阵序同上。临界端可先用另一无序温度，在开正八分体以原正转移磁谱的点态收敛取极限，其余频率用格对称，坐标面是零测集。临界磁谱足以作 $\rho_-$ 的可积核，因为固定无序核的密度有界。[原近临界磁谱与逆核的热微分 (2)](../../critical-3d-ising-free-tangent/work/ym-propagator.md)

在正对数分支，对 $u_R\asymp v$ 有 $\mathcal B_-\asymp B_R\asymp [\log(1/\delta)]^{2\alpha+1}$。具体地，实际尺寸上界给 $\chi_{c-s}=s^{-1+o(1)}$，以 $s^{-1}$ 截开平方和，用 $G_{c-s}\le G_c$ 及尾部的 $q_c(s^{-1})\chi_{c-s}$，得到 $\sum G_{c-s}^2\le C[\log(1/s)]^{2\alpha+1}$。同样截断用一条临界腿可上盖 $\mathcal B_-$。Lebowitz 热微分及磁腿 Cauchy–Schwarz 又给 $\|G_c-G_{c-\delta}\|_\infty\le C\delta[\log(1/\delta)]^{2\alpha+1}$。在 $Q_{\lfloor\delta^{-1/4}\rfloor}$ 中，后一误差是 $o(\min G_c)$，这里用临界两点的下侧 MMS。该盒内已保有固定比例的对数泡。正相另有 $\mathcal B_o=\sum G_c\Gamma_o\ge c[\log(1/\delta_o)]^{2\alpha+1}$，因为同一内盒上 $\Gamma_o\ge G_c-m_o^2$ 且 $m_o^2=\delta_o^{1+o(1)}$。[临界两侧长度与热钟上盖 (3)–(5)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md) · [真实自发磁化 (18)](thermal-field-amplitude.md#从低温有序侧的自发磁化接回临界窗)

取固定小 $c_1$、大 $C_1$。对所有小 $\delta$，
$$
 \int_{\ c_1(\mathcal B_-/v^2)^{1/3}\le |k|\le
         C_1\sqrt{(1+vE_-)/\mathcal B_-}}
            [Q_c(k)-Q_w(k)]_+\,d\rho_-(k)\ \ge\ c\,\mathcal B_-/v . \tag{5}
$$
小频部分使用 $[U]_+d\rho_-/dk\le\widehat\Gamma_w\le v$，因 $Q_w\ge0$。高频部分用 (4)、$[U]_-\le6\delta$ 及红外界，使 $\int\omega[U]_+d\rho_-\le C(v^{-1}+E_-)$。 下沿为 $R^{-1}[B_R/J_R]^{1/3}$ 的常数倍，比匹配质量的倒长度 $1/R$ 还大一个发散因子。若 $vE_-=o(B_R)$，上沿也趋零。因而若在此实际带内仅有 $[Q_c-Q_w]_+\le C\delta\omega$，则 $\delta v\gtrsim B_R$。原热时钟另给 $\delta v\lesssim B_R$，遂迫使 $\delta v\asymp B_R$。例如临界两点取上述正对数包络而 $\delta v=O((\log R)^{2\alpha})$ 的历程，已经不能在质量区之外维持这种动能幅度。在 $vE_-=o(B_R)$ 的子支，(5) 的带内上确界还至少为 $c[B_R/(\delta v)]\sqrt{B_R/(1+vE_-)}$，此处除数为 $\delta\omega(k)$。

有序侧若也只从 $|k|\ge c_1(\mathcal B_o/\chi_o^2)^{1/3}$ 起有 $[Q_c-Q_o]_+\le C\delta_o\omega$，则
$$
              (m_o^2+C\delta_o)\chi_o\ \ge\ c\,\mathcal B_o.         \tag{6}
$$
同一对角式是 $\int(Q_c-Q_o)\widehat G_c\widehat\Gamma_o=\mathcal B_o/\chi_o-m_o^2$。小频正部仍至多 $\widehat\Gamma_o\le\chi_o$，消去至多 $\mathcal B_o/(2\chi_o)$，其余按假设与红外界计。尖锐性给 $m_o^2\ge c_0\delta_o$，所以只要上述频带的条件成立，必有 $m_o^2\chi_o\gtrsim[\log(1/\delta_o)]^{2\alpha+1}$。这比只要求 $m_o^2\chi_o$ 超过 $[\log(1/\delta_o)]^{2\alpha}$ 给出额外一份对数。各处的动能条件均从真实升、降温后的两点读取。固定温度下 $k\to0$ 的解析区一直可以自由调整。

## 同一张壁的两次温移消去局部能量

在 $c$ 的全格把一张站面自旋全钉正，取距它 $n$ 至 $2n$ 间的连续 $n$ 个法向转移步。以 $\bar m_\Pi(n),\bar e_\Pi(n)$ 记这带中每步每站的平均自旋及总能量，后者在每站计三枚正向键。位于两个端层的场及切向键各给半权，法向键各给一次，正是对称格转移。两张相距 $n$ 的同号整面钉正相对各自单面成本的对数配分交互，每单位横面积记作 $\Psi_c^{++}(n)$。对任意 $0<\delta_w<c$、$\delta_o>0$，
$$
 \frac{\bar m_\Pi(n)^2}{2\chi_w}
   \ \le\ \frac{1+\delta_w/\delta_o}{2n}\Psi_c^{++}(n)
         + f_-(\delta_w)+\frac{\delta_w}{\delta_o}f_+(\delta_o).     \tag{7}
$$
这把同一格壁的正磁化同两个普通零场体热量配准，壁能无须另作假设。

先取有限自由横截面及无限法向柱，$T_{\beta,h},\lambda_{\beta,h}$ 为对称转移及其 Perron 值。将这整带中每步的 $T_{c,0}$ 换为 $T_{c+t,h}$，即在原柱插入一枚有限的指数权。以交换两张钉正面的中镜作反射 Cauchy–Schwarz，一边为钉正面事件，另一边为带指数。在单壁态对指数用 Jensen。指数的反射自配对包含两带，其增长由两份 $T_{c+t,h}^n$ 的算子范数支付，中间所有临界转移以自身 Perron 值归一后范数为一。除以横面积，横向自由耗尽后得到
$$
 h\bar m_\Pi(n)+t[\bar e_\Pi(n)-p'(c,0)]
 \ \le\ \frac{\Psi_c^{++}(n)}{2n}
       +p(c+t,h)-p(c,0)-t p'(c,0).                                 \tag{8}
$$
因此真实温移与场可异号。取 $t=-\delta_w$，用无序等温线的 GHS 压强上盖 $p(c-\delta_w,h)-p(c-\delta_w,0)\le\chi_w h^2/2$，再取 $h=\bar m_\Pi/\chi_w$。另取 $t=\delta_o,h=0$，两式相加消去同一带的壁能，给出 (7)。每单位面积的钉正面成本确有极限。对一张面全正或两张面同时全正分别使用 FKG，完整格中横向格片的对数概率超可加，有限能给面积线性下盖，故有每面积极限。横向自由柱的相应概率由 GKS 上盖于全格同片的概率，因为全正指示的自旋展开系数非负。反向将横截面铺成固定边长的小片，用同一宿主 FKG 取概率乘积。远离横边的小片概率在柱耗尽时趋于全格，余边可由有限能支付。最后增大小片，两个每面积成本都趋于完整格的值。单壁带均值则在已钉正截面后的各半格按 GKS 耗尽。

若单面为真自由切面，令 $\bar D_{\rm f}(n)$ 为同一带的每站总能量亏损，$\Psi_c^{\rm ff}(n)$ 为两自由面的交互。只取 $t=-\delta,h=0$ 的同一比较给
$$
            \delta\,\bar D_{\rm f}(n)
             \ \le\ \Psi_c^{\rm ff}(n)/(2n)+ f_-(\delta).           \tag{9}
$$
例如取 $\delta$ 为 $\Psi_c^{\rm ff}(n)/(n\bar D_{\rm f}(n))$，由前一单元的幂界这是一枚 $n^{-3/2+o(1)}$ 的实温差，且 $e_c-e_{c-\delta}\ge c\,\bar D_{\rm f}(n)$。若沿同一列 $\bar D_{\rm f}(n)\gtrsim n^{-3/2}(\log n)^b$、$\Psi_c^{\rm ff}(n)\lesssim n^{-2}(\log n)^p$，而相应无序能量割线 $(e_c-e_{c-\delta})/\delta\lesssim(\log n)^s$，则必有 $2b\le p+s$。存在半宽 $2n+O(1)$ 的正边界立方，其中心磁化 $b_+(2n+O(1))\le6\bar m_\Pi(n)$，因为一立方的六张面均可扩至整面，同号场的磁化次可加。若所取全高斯磁记录有 $b_+(2n+O(1))^2/h_n\to\infty$，在 $\chi_w\asymp u_n$ 对 (7) 乘 $n^3$，右侧三笔不能同时有界。可用不同的 $\delta_o$ 优化有序体热成本。[真自由膜与半值温差 (7)–(11)](free-wall-energy-spectrum.md#两张自由壁的实际配分与相邻厚度之差) · [原正壁磁化与有序板](ordered-plate-interaction.md)

## 在自由膜的实际半值温差比较有序磁化

取使 $\Psi_{c-\Delta}^{\rm ff}(n)=\Psi_c^{\rm ff}(n)/2$ 的任一解。现取 $\beta_o=c+\Delta,\ \beta_w=c-\Delta$，两侧温差相等，各自易感率可不同。令 $v=\chi_w$，$m=m_o$，$D=\Delta u_n$。对任意 $\beta,h$ 写 $T_{\beta,h}(n)=n p(\beta,h)+P_n(\beta,h)-P_{2n}(\beta,h)$，$P_j$ 是 $j$ 层普通自由膜每单位横面积的压强。令 $h>0$ 由同一无序端的真实磁化 $\mu=m(\beta_w,h)$ 决定，$n^3h\mu=1$。$\bar m_{2n,o}(h),\bar m_{2n,w}(h)$ 表该膜各自的每站平均磁化。实际配分差记为
$$
 L_n(h)=T_{\beta_o,h}(n)-T_{\beta_o,0}(n)
                    -T_{\beta_w,h}(n)+T_{\beta_w,0}(n).
$$
不论 $2n$ 层膜自身的转变落在哪里，均有
$$
 n^2 L_n(h)+2\,\frac{\bar m_{2n,o}(h)-\bar m_{2n,w}(h)}{\mu}
             \ \ge\ \frac{m}{\mu}-3
             \ \ge\ \sqrt{\frac{n^3m^2}{v}}-3 .                     \tag{10}
$$
有序端的 $n$ 份体磁功至少为 $nhm$，而 $2n$ 层的场功至多 $2nh\bar m_{2n,o}(h)$。在无序端，把两个 $n$ 层自由膜按真键接成一个 $2n$ 层膜，GKS 使磁功只增。因此该端的 $T$ 场增量至多为 $nh\mu$，且 $\bar m_{2n,w}(h)\le\mu$。合用两式并用 GHS 的 $\mu\le vh$ 即证。

在正对数分支，若真实半值有 $D\ge J_n$，锐性给 $m^2\ge c\Delta$，近临界热钟给 $v/u_n\le C[B_n/D+(J_n/D)^2]\le C'B_n/D$。所以 (10) 的右侧至少 $cD/\sqrt{B_nJ_n}-3$。若 $D\ge J_n(\log n)^{1/2+\eta}$，$\eta>0$，则同一原正场下，膜磁化的跨温差与两个厚度的配分矩形差中至少一项要承担 $c(\log n)^\eta$。两项沿一列有界就把该列的实半值幅度压至 $D=O(\sqrt{B_nJ_n})$。[真实无序半值的全部解](free-wall-energy-spectrum.md#自由膜配分交互的半值温度) · [易感率与原温差的联合上盖 (4)](../../critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md#温差与泡图在同一幅度上比较)

有序侧本身也确有分数温差。写 $\Psi_\beta=\Psi_\beta^{\rm ff}$。固定 $0<\theta<1$，取两侧任意实际解 $\Psi_{c\pm\Delta_\pm}(n)=\theta\Psi_c(n)$，以 $b_\beta^+(r)$ 记同温正边界立方中心磁化。先选 $l>n$ 使 $\Psi_c(l)\le(1-\theta)\Psi_c(n)/2$，令 $\beta_o=c+\Delta_+$。则
$$
 \frac{\Delta_+}{\Delta_-}\ \ge\
 c_0\,\frac{(1-\theta)\Psi_c(n)/\Delta_-}
 {\,n b_{\beta_o}^+(\lfloor c_1n\rfloor)^2+
    \displaystyle\sum_{j=\lfloor n/2\rfloor}^{l}
                       b_{\beta_o}^+(\lfloor c_1j\rfloor)^2\,} .     \tag{11}
$$
分子是无序侧两个真实配分端点的平均热斜率。当正温差远小于负温差，分母中的有限有序正盒必须比这份斜率大一发散因子。上限 $l$ 由临界自由膜自身决定，故有序纯相的常数磁化无需在无限深度求和。

确证解的存在时，有限横截面的正转移给 $\Psi_\beta(n)\ge\Psi_\beta(l)\ge0$。在恢复第一切面的逐键积分中，第二切面远去，靠近第一面的一支增域耗尽带一张部分恢复面的全格自由态，故对每个固定 $\beta$ 有 $\Psi_\beta(l)\to0$。于是 $\Psi_\beta(n)$ 是连续压强差 $(l-n)p(\beta,0)+P_n(\beta,0)-P_l(\beta,0)$ 对 $l\ge n$ 的上确界，对 $\beta$ 下半连续。另固定第一面恢复的耦合比例，两个被积的自由态键能各随 $\beta$ 左连续，由有限盒 GKS 上确界得到，故 $\Psi_\beta(n)$ 左连续。在低温，仅保留第一切面相邻两层的切向键与横跨该面的键。以该双层的能量从下比较恢复面键的能量，另一图用一上盖，得到 $\Psi_\beta(n)\le\beta-[P_2(\beta,0)-2P_1(\beta,0)]\le2\log(1+e^{-2\beta})$。后一步在单层用一棵生成树求和，在双层配分只保留全同号构形。对 $n\ge2$ 该双层的键避开第二切面。因此有序侧的第一次达到指定分数确实取等，即使中间有膜的相变。

最后应用上述有限厚度压强差。把 $n$ 层膜中的键按近端壁分别配至 $l$ 层膜的相应两端，中部余下的 $l-n$ 层与完整格逐层配对。每种切向键配对层数分别是 $n,l$，法向键是 $n-1,l-1$，两种差都恰为 $l-n$。第一批每对图参数相同至至少 $c_1 n$ 格，后一批至 $c_1 j$ 格，$j$ 是中部键到较近外壁的深度。对其能量用同域自由及全正边界夹逼，Ding–Song–Sun 将差上盖于两端的正磁化乘积。对 $[c,c+\Delta_+]$ 积分，以终点 $b_{\beta_o}^+$ 上盖全段，结合 $\Psi_{\beta_o}(l)\ge0$ 即得 (11)。各温度按其本身的定义选择。原三维格的热轴是否违反以上联合振幅约束仍待判定。
