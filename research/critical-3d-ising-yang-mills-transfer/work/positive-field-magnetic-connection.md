# 用真实正场读两源接通宽度

先在有限零场铁磁图 $H$ 取 $Y=\sum_i f_i\sigma_i$，$f_i\ge0$，耦合保持不变。$G$ 为零场磁两点，$g_t(x,y)=\langle\sigma_x\sigma_y\rangle_{tf}$、$m_t(x)=\langle\sigma_x\rangle_{tf}$、$\Gamma_t(x,y)=g_t(x,y)-m_t(x)m_t(y)$。记 $F_x=G(\sigma_x,Y)$、$U_{xy}=-\kappa_{4,0}(\sigma_x,\sigma_y,Y,Y)$、$D_x=-\kappa_{4,0}(\sigma_x,Y,Y,Y)$。其中 $U_{xy}/(2F_xF_y)$ 是按 $f_iG(x,i)$ 和 $f_jG(y,j)$ 各抽一个远端后，两个独立原磁源在并图中相遇的概率；等号近端 $x=y$ 也包括在内。分母为零的项可先分连通分量。[普通两有源的接通核 (1)](magnetic-response-bond-range.md#真实热响应的条件负定性)

## 有限磁场逐对逼近未改动的两条源

对于一切 $t\ge0$、任意 $x,y$，
$$
 0\le\frac{t^2 U_{xy}}2-[G(x,y)-\Gamma_t(x,y)]
                 \le t^2F_xF_y-m_t(x)m_t(y),\qquad
 0\le tF_x-m_t(x)\le\frac{t^3}{6}D_x .                             \tag{1}
$$
左侧有具体的电流取样。取普通 $xy$ 源加真空的完整分量 $K$，令 $W(t;K)=\log[\langle e^{tY}\rangle_{H,0}/\langle e^{tY}\rangle_{H-K,0}]$，删去的站源置零，配分以各自零场归一。把场图加鬼站并只收两磁端未接鬼的完整记录，得 $\Gamma_t(x,y)=G(x,y)E e^{-2W(t;K)}$。真实删站的磁压满足 $0\le 2W(t;K)\le t^2[\operatorname{Var}_H(Y)-\operatorname{Var}_{H-K}(Y)]$。对固定 $K$ 用 $1-e^{-2W}\le 2W$，二次项的精确系数由在 $t=0$ 取两阶导数得到 $U_{xy}/2$。因 $m_t'(x)=\sum_y f_y\Gamma_t(x,y)$，对第一项上盖求和并从零积分即得 (1) 的三次误差。这条证明不把超线性剂量上的路径分布用 Taylor 极限替换。[原根的删图配分与平方场剂量 (2a)](field-current-sampling.md#任意正场下全部带标分量的命中只用一枚普通本色根定价)

另一侧误差用同一物理真键的响应。对一枚可加的 $xy$ 铁磁键，在各站 $z$ 有
$0\le\partial_{J_{xy}}m_t(z)\le t\partial_{J_{xy}}F_z$：两种热配对中各冻结联到 $z$ 的那枚普通完整源根，其未归一权乘 $e^{-2W}$，另一磁化以余图的一阶磁腿上盖。给 $xy$ 增设零强度探针也可用这一比较。于是 $\partial_t g_t(x,y)=\partial_{J_{xy}}\sum_z f_z m_t(z)\le t\operatorname{Cov}_0(\sigma_x\sigma_y,Y^2)$。在固定的原耦合积分，得到 $g_t-G\le t^2(F_xF_y-U_{xy}/2)$，即 (1) 右界；$x=y$ 时两边的原始键能响应都为零。[真实热配对的逐键微分 (2b)](field-current-sampling.md)

把一份同样的真实场用于四个磁槽，消去任意试探强度 $t$，得到直接的零场比较
$$
          U_{xy}^2\le\tfrac83G(x,y)[F_y D_x+F_x D_y] .                \tag{2}
$$
因为 $G-\Gamma_t\le G$ 及 (1) 给 $U_{xy}/2\le G(x,y)/t^2+t^2(F_yD_x+F_xD_y)/6$。对 $t^2$ 优化即可；零系数取极限。也可以先对任意联合地址律求两项的均值，再选同一个 $t$。在平移不变无序态与 $f\equiv1$ 时，若 $D_\beta=-\sum_{j,k,l}\kappa_{4,0}(\sigma_0,\sigma_j,\sigma_k,\sigma_l)$，$\chi=\sum_zG(0,z)$、$K_0(z)=U_{0z}/(2\chi^2)$，(2) 即
$$
                  K_0(z)^2\le\tfrac43 G(0,z)D_\beta/\chi^3 .          \tag{3}
$$
先取有限环面的有限场比较再在固定无序温度耗尽；此处无场各磁导数由指数衰减可和。

## 一倍真实相关长度上的首个接通胞

仍取三维原无序态，$a=\lceil\xi_{\rm ax}(\beta)\rceil$，$u_s=\sum_{z\in Q_s}G_c(0,z)$，$h_a=u_a/a^3$。以 $X,Y$ 为近、远两个边长 $\asymp a$ 的固定分离立方的均匀自旋平均。假设近窗内实际暖磁腿 $\kappa h_a\le F_x=G_\beta(\sigma_x,Y)\le C h_a$，$\kappa>0$ 固定。均匀选近窗中一个边长 $s$ 的二幂子胞，再在其中独立匀选 $x,y$，记地址均值为 $\mathbb E_s$；两近槽的边际均为整个近窗的均匀律。两源相遇率 $p_\beta(s)=\mathbb E_s U_{xy}/(2\mathbb E_s F_xF_y)$。在三维全高斯反设下，其第一个降到 $1/2$ 以下的二幂 $s_\beta$ 已有 $p_\beta(s_\beta)\ge c_\kappa$，并有 $s_\beta\gtrsim_\kappa (u_a/\chi)b_0^{-1/2}$、$b_0=\chi'_\beta/(6\chi^2)$。[首个过渡胞的定义和两侧供给 (A)–(C)](thermal-pair-interaction-match.md#一倍指数长度上的接通宽度)

令 $D_{13}=-\kappa_{4,\beta}(X,Y,Y,Y)$、$d=d_{Ca}$ 是同一临界大平台的方差归一四阶缺口。四槽均为非负磁权，临界增域、增耦合和在包含两窗的大平台上求和，给 $D_{13}\le C d h_a^2$。对 (2) 的证明先作地址平均，用 $\mathbb E_s G_\beta(x,y)\le C u_s/s^3$（子胞内任一位移的权至多 $s^{-3}$），及 $\mathbb E_s(F_yD_x+F_xD_y)\le C h_a D_{13}$。遂对每个子胞尺度得到
$$
 p_\beta(s)^2\le
 C_\kappa\frac{D_{13}}{h_a^3}\frac{u_s}{s^3}
 \le C_\kappa d\,\frac{u_s}{s^3h_a},\qquad
 \boxed{\quad \frac{u_{s_\beta}}{s_\beta^3}
                  \ge c_\kappa \frac{h_a^3}{D_{13}}
                  \ge c_\kappa\frac{h_a}{d}.\quad}                    \tag{4}
$$
这里 $G_\beta$ 可先由 $G_c$ 上盖，立方取整只改常数。若 $D_{13}=0$，(2) 已排除正的首胞接通权。在 $q(r)\asymp r^{-3/2}\ell(r)$、$\ell$ 正慢变的分支，$u_s/s^3\asymp s^{-3/2}\ell(s)$。Potter 上盖给每个固定 $\epsilon>0$
$$
             s_\beta/a\le C_{\kappa,\epsilon}d^{1/(3/2+\epsilon)} .
                                                                         \tag{5}
$$
若 $\ell(r)=(\log(2+r))^\alpha$、$\alpha\ge0$，则 $s_\beta\le Ca$ 时 $\ell(s_\beta)\le C\ell(a)$，可直接取右边 $C_\kappa d^{2/3}$。此前的计数给 $C_\kappa d^{1/3}$；(4) 对振荡的振幅也只比较两个实际半径的磁密度。

在首胞上有真实有限场的见证。对远窗施 $tY$，取 $t^2=\delta_\kappa h_a/D_{13}$，固定 $\delta_\kappa>0$ 足够小。由 (1)，$t^2\mathbb E_s U_{xy}/2$ 与实际 $\mathbb E_s[G_\beta-\Gamma_t]$ 的差至多 $Ct^4 h_aD_{13}$，在首胞至多为第一项的一半。因此同一实际场在该胞造成至少 $c_\kappa h_a^3/D_{13}$ 的平均截断腿损失。也可取 $t^2=\delta'_\kappa/(d h_a)$，仍读出 $c_\kappa h_a/d$。这个场只在远窗；其幅度由同一分支的实际四槽量决定。均匀场的易感率减半点并不自动保证这个不均匀试验的割线误差小。

还可接到未预选远窗的齐次正场试验。令 $P_s$ 为同一子胞两站的位移分布，则 $\|P_s\|_\infty=s^{-3}$。将全格 $S$ 的两个远槽限制到给定远窗，所有负四阶求和项非负；对各近地址平移回原点后，整个远窗总有 $|\operatorname{supp}Y|^2$ 倍局部项。由于 $\chi\le C u_a$，得 $\sum_z P_s(z)K_0(z)\ge c_\kappa p_\beta(s)$。再由 (1)，$1-K_0(z)\ge[g_h(0,z)-G(0,z)]/(h^2\chi^2)$，而 $\sum_z[G-\Gamma_h]=\chi-\chi_h$。设 $u=(\chi-\chi_h)/\chi$，GHS 给 $m_h/(h\chi)\ge1-u$。按 $P_s$ 相加并用 $G-\Gamma_h\ge0$，便有
$$
 u\ge\frac{\tau}{1+2\tau}\sum_zP_s(z)K_0(z),\qquad
                   \tau=h^2\chi s^3 .                                \tag{6}
$$
允许 $z=0$，该项 $K_0(0)=1$。特别在 $s=s_\beta$ 取 $h=(\chi s_\beta^3)^{-1/2}$，均匀正场确实使未改温度的易感率减少一固定份额。这一份额依赖 $\kappa$，不能替换成恰减半。

## 正场的两个刀口各抽哪一枚真实分量

先保留有限 $H$、$f\ge0$ 和 $t>0$。在图上附一个鬼站 $g$，只在第一色开放耦合 $t f_i$ 的鬼键，第二色是**零场物理图**上的独立普通真空。第一色取 $xg$ 源后，忽略所有鬼键，只揭 $x$ 的两色物理并分量 $T$，并记录接到 $T$ 的全部鬼单位。它们的总数为奇。令 $m_{H-T,t}(y)=0$ 若 $y\in T$。则
$$
 \frac{G(x,y)-\Gamma_t(x,y)}{m_t(x)m_t(y)}
    =E^{xg,0}_{tf,0}\!\left[1-\frac{m_{H-T,t}(y)}{m_{H,t}(y)}\right].
                                                                         \tag{7}
$$
仅取两个磁化均正的点。为证，先令第一色为 $xy$ 源、第二色无源。若 $x,y$ 在物理总图已通，可只沿物理单位换源到第二色；第二色为 $xy$ 源时它们必已物理相连。故 $g_t(x,y)-G(x,y)$ 正是第一种源型中 $x,y$ 物理不通的未归一磁权。在这种报告上固定 $x$ 的物理分量及其鬼键，内部权与 $xg,0$ 记录完全一样，删除后产生余图的 $yg$ 源权。因而 $g_t-G=m_t(x) E m_{H-T,t}(y)$，这给 (7)。不能把所有经鬼点相连的站同时删去。

例如再独立抽 $yg,0$ 的物理分量 $T'$。令 $Z_t$ 为含场的磁配分（各站先验归一），对 $T,T'$ 不交写
$$
 \Theta_t(T,T')=\frac{Z_t(H)Z_t(H-T-T')}{Z_t(H-T)Z_t(H-T')} .
$$
$\Theta_t\ge1$，由恢复与一个站集相接的耦合及非负场的 GKS 增域得到。给出 $T$ 后，(7) 中的磁化比正好是 $E_{T'}[\mathbf1_{T\cap T'=\varnothing}\Theta_t(T,T')\Theta_0(T,T')]$。这是逐不交物理记录将场配分和无场配分分别从 $H$ 换到 $H-T$ 所得。故实际归一损失由这两枚独立物理分量的相遇率上盖。

另一种根适合读导数。取 $xy$ 源加真空，两色现处在**同一场**中，条件其完整源分量 $K$ 避开鬼站。$K$ 的未归一分布为 $\Gamma_t(x,y)dP_{t}^{xy;\rm av}=G(x,y)e^{-2W(t;K)}dP_0^{xy,0}$；其全部实体单位均在物理图上。对 $z$ 处的场求偏导得到
$$
 -\kappa_{3,tf}(\sigma_x,\sigma_y,\sigma_z)
       =2\Gamma_t(x,y) E_{t}^{xy;\rm av}
                           [m_{H,t}(z)-m_{H-K,t}(z)].                 \tag{8}
$$
因此在平移不变的齐次场 $h>0$，以 $\Gamma_h(x,y)/\chi_h$ 取 $y$，再抽上述 $K$。由三槽交换性，期望 $1-m_{H-K,h}(z)/m_h$ 就是 $-\partial_h\Gamma_h(x,z)/(2m_h\chi_h)$。相对于 (7)，这里只恢复一枚未接鬼的真正磁分量。以有限环面证明时 (7)、(8) 是两种不同源型的普通正概率取样。在无序无限态，(8) 的单次取样由零场可积磁根支配，(7) 亦可始终按有限宿主先算再耗尽，不需预设所有已接鬼的物理簇在任意正场都有限。

两种式中的删域损失还能用普通 FK 看得见的割来从下支付。对已经抽出的物理站集 $K$，独立取原正场 FK 的 $z$ 站物理簇 $C$，按其实际接鬼取条件。忽略鬼键时，每枚物理簇给配分因子 $2\cosh(h|C|)$，其接鬼率为 $\tanh(h|C|)$。只在这张已开物理图中删 $K$，以 $C'$ 记 $z$ 的余连通块，$z\in K$ 时取空。物理边条件开率在合并两簇时随两簇的非负总场递增，域单调也可从带鬼的通常 FK 直接取得。故普通 $H-K$ FK 受从已开 $H$ 图上删除 $K$ 的限制律支配。于是
$$
  1-\frac{m_{H-K,h}(z)}{m_h}\ \ge\
   E_{C\mid z\leftrightarrow g}
      \left[1-\frac{\tanh(h|C'|)}{\tanh(h|C|)}\right].               \tag{9}
$$
这是一条向下的传输；同簇中仍连到 $z$ 的站保留在 $C'$。若 $h|C|\le L$，括号至少是 $\operatorname{sech}^2(L)(1-|C'|/|C|)$，只用真实删站后隔开的体量。若 $K=T$ 也可在 (7) 使用 (9)。

## 逐个磁端撤去真实场

(8) 还保留普通零场源。对固定 $K$，
$$
 m_{H,t}(z)-m_{H-K,t}(z)\le t[F_z^H-F_z^{H-K}] .
$$
对 $z\notin K$ 从与 $K$ 相接的键全关起逐键恢复，用 (1) 证明中同一条键导数界；$z\in K$ 时直接用 GHS。不需对截断二点作有场增域的假定。用 $e^{-2W}\le1$，再在零场对 $\Gamma(x,y)=G(x,y)E e^{-2W}$ 作 $z$ 及 $Y$ 的混合二阶场导数，得到
$$
 0\le -\kappa_{3,tf}(\sigma_x,\sigma_y,\sigma_z)
        \le t[-\kappa_{4,0}(\sigma_x,\sigma_y,\sigma_z,Y)] .          \tag{10}
$$
实际上 (10) 中三阶除以 $t$ 非增。对 $z\notin K$ 的上述删域差，恢复每一枚 $ij$ 键时，两种交叉热配对分别给 $G(z,i)E_L[e^{-2W(t;L)}m_{H'-L,t}(j)/t]$ 及 $i,j$ 对换项，$H'$ 是恢复到该步的宿主，$L$ 是它的普通零场完整 $zi$ 根。$W$ 随 $t$ 非减是有场磁化的增域，$m_{H'-L,t}/t$ 随 $t$ 非增是 GHS，故积分回来的删域磁化差除以 $t$ 也非增。对 $z\in K$ 直接用 GHS。最后在固定的零场 $xy$ 根上再乘其非增的 $e^{-2W}$。因此正剂量强化在所有这些实际物理根上有同一取向。

特别是对齐次无序态，将 (10) 对第三槽求和并用三槽对称，有
$$
 \frac{-\partial_h\Gamma_h(0,z)}{2m_h\chi_h}
   \le \frac{h\chi^2}{m_h\chi_h}K_0(z),\qquad
 \frac{G(0,z)-\Gamma_h(0,z)}{m_h^2}
   \le\left(\frac{h\chi}{m_h}\right)^2 K_0(z).                       \tag{11}
$$
直到首次 $\chi_h=\chi/2$ 的整个真实场段，两系数均至多四，因为 $m_h\ge h\chi_h$。这里右端是两份**各自只有一个原磁源**的零场并图相遇率。近邻磁化的割线足够线性时，(1) 也给这两个有限场和零场读数之间的加性误差；(11) 本身不需要这样的线性假设。

反向比较无需回零场极限。取两独立正场原自旋的不一致站集 $D$，给域后的号在 $D$ 上为双倍耦合的零场 Ising，故 $\Gamma_h(x,y)=2E[\mathbf1_{x,y\in D}G_{2J,D}(x,y)]$。$D$ 的权正比于 $Z_{2J,D}(0)Z_{2J,D^c}(2h)$，具有 FKG 格条件（诱导子图的对数配分对站集超模，由 GKS 恢复内键）。从 $h$ 增至 $h'$ 后的密度比随 $D$ 增大而减小，因余图磁化随域增加。只条件 $x\in D$ 仍保持此比较。于是 $\Gamma_h(x,y)/(1-m_h^2)$ 随齐次 $h$ 非增，任意 $h>0$ 均有
$$
 \frac{-\partial_h\Gamma_h(0,z)}{2m_h\chi_h}
          \ge\frac{\Gamma_h(0,z)}{1-m_h^2},\qquad
 \frac{G(0,z)-\Gamma_h(0,z)}{m_h^2}\ge G(0,z).                        \tag{12}
$$
两归一核均非负、对角为一，且均不超过一，后者由截断磁两点的有号方向比较所得 Gram 界；有限差的上盖也直接由 $g_h\ge G$ 得到。[Ding–Song–Sun 的有号场比较](https://arxiv.org/abs/2107.09243) 因 (12) 的导数核总量至少 $\chi_h/(1-m_h^2)$，若把它按总量归一成空间地址，其实际中位半径至少为 $c\chi_h^{1/3}$ 于三维。这是地址中位数的界；(4) 的半高胞则保留了两枚近端自同一胞的普通四源测量。

在 (4) 若 $a$ 又是 $J_s=u_s^2/s^3$ 的前缀纪录，虽可有振荡，$u_s/(s^3 h_a)\le(a/s)^{3/2}$ 于 $s\le a$，仍给 (5) 的 $2/3$ 幂（若原近窗规格让 $s_\beta>a$，由原 $o(a)$ 上盖在充分晚温度排除）。更一般地，对不超过 $N$ 的二幂以 $J_a$ 取权。任给 $\epsilon,\eta>0$，除至多 $\eta$ 的权外，所有二幂 $s\le a$ 同时有 $J_s\le C_{\epsilon,\eta}(a/s)^{2\epsilon}J_a$。坏的 $J_a$ 权按见证 $s$ 各由 $C_{\epsilon,\eta}^{-1}(s/a)^{2\epsilon}J_s$ 上盖，对 $a\ge s$ 求和为几何级数。故在这些半径上，若同一暖温度还保住一倍长度磁腿，可直接取 (5) 的 $1/(3/2+\epsilon)$ 幂。这项取权没有提供所需的暖磁腿本身。三维非高斯仍缺在原模型保住所需宽度、或在相同场窗独立限制真实删根损失的估计。

还有一个同时保住两种结果的撤场比较。写 $L_h(z)=-\partial_h\Gamma_h(0,z)/(2m_h\chi_h)$，$\alpha_h=m_h\chi_h/(h\chi^2)$。由 (10) 的场比较和 (1) 所用的另外两种分离热配对，
$$
 \alpha_h L_h(z)\le K_0(z),\qquad
 \alpha_h[1-L_h(z)]\le1-K_0(z).                                      \tag{13}
$$
第二式即 $\partial_h g_h(0,z)\le 2h\chi^2(1-K_0(z))$，将 (1) 的逐热键式对观测站求和即可。这两个左侧还都随 $h$ 非增：首项已在 (10) 证明；次项的 $\partial_h g_h/h$ 逐热配对含未接鬼的根权和一个余图磁化除以 $h$，均随 $h$ 非增。特别在 $\chi_h/\chi\to1$ 的任何实际线性区，$\alpha_h\to1$，两种伯努利结果的概率在**全部端距上一致**满足 $|L_h(z)-K_0(z)|\le1-\alpha_h$。有限半值场窗内，两种稀有结果各自至多比其零场概率放大四倍。

对首次使易感率减半的均匀正场 $H_*$，还可固定一枚更小的非零场及一组来自真实暖两点的位移，在 (8) 读出定量供应。取 $h_0=\tfrac12\sqrt{\chi/D_\beta}$，令位移集 $A$ 满足 $\sum_{z\notin A}G(0,z)\le\chi/8$。可从暖两点的空间分位依次剔除质量至多 $\chi/16$ 的最内球和质量至多 $\chi/16$ 的远尾。由 (1)，$\chi-\chi_{h_0}\le h_0^2 D_\beta/2=\chi/8$，故 $h_0<H_*$；$\sum_{z\in A}[\Gamma_{h_0}(0,z)-\Gamma_{H_*}(0,z)]\ge\chi/4$。用 (10) 的逐剂量单调性在 $[h_0,H_*]$ 作积分，得
$$
       \sum_{z\in A} L_{h_0}(z)
            \ge\frac{\chi h_0}{4(H_*^2-h_0^2)m_{h_0}\chi_{h_0}}
            \ge\frac{1}{4H_*^2\chi}.                                \tag{14}
$$
位移和是在 (8) 的同一非零场、按一枚真未接鬼磁根删图得到的实磁化损失。$A$ 由该温度自己的磁两点决定；若真实磁质量半径与指数长不同，(14) 仍只指上述磁质量位移集。
