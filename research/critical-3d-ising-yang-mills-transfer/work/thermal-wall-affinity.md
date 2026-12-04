# 胞面一枚内邻站的磁热响应

记 $c=\beta_c$、$w=c-t$、$o=c+t$、$v=\chi(w)$，取 $u_R\asymp A v$，$A$ 为充分大的固定常数。$F,V,H,T_F=H^2V/2\ge3/d_R$ 沿用原窗的实际半值磁场。用间距 $b$ 的三族坐标面 $K_b$ 将原格分成胞 $D=\{1,\ldots,b-1\}^3$ 及其平移。设 $P_0=\sum_{y_3=0}G_w(0,y)$。下面只要求 $b\le R$ 且 $bP_0\le v$，可先依 $A$ 缩小 $b$ 的固定倍数。[原磁窗、面行和及整胞条件亲和度 (8)–(12)](thermal-magnetic-block-cost.md#在近宏观胞上把全部内部热响应换成零场亲和度)

边界 $\partial D$ 中的每个站 $x$ 恰有一个胞内邻站 $z_x$。暂去掉键 $xz_x$，其余边界站固定为 $\eta$，记该胞在温度 $j$ 的 $z_x$ 磁化为 $m_{j,x}^{\eta}$。这是有限格上只带实际边界号的单站读数。令
$$
 a_{j,x}=\max_{\eta}|m_{c,x}^{\eta}-m_{j,x}^{\eta}|,\qquad
 S_j=b^2t^2+\sum_{x\in\partial D} a_{j,x}^2
 \quad (j=w,o).
$$
则无序侧独自满足
$$
       T_F\ \le\ C\frac{R^3}{b^3}
                       \left(P_0+\frac{v}{b}\right) S_w.            \tag{1}
$$
特别若 $q(r)\asymp r^{-3/2}(\log r)^\alpha$、$\alpha>0$，可取 $b=\lfloor c_A R\rfloor$。写 $a_{w,\mathrm{rms}}^2=|\partial D|^{-1}\sum a_{w,x}^2$，在这个分支有
$$
   \frac{a_{w,\mathrm{rms}}}{t}
       \ \ge\ c_A'\,\frac{R^{1/4}(\log R)^{\alpha/2}}{t v}
                         \sqrt{T_F}                                 \tag{2}
$$
对充分大的 $R$ 成立。一列真实温度上，若左侧至多为 $C R^{1/4}(\log R)^{\alpha/2}/(t v)$，就有原临界磁化场的非高斯子列。压低两温的磁化差允许它的热割线按幂增长。上式在每个站先对其它壁号取最大，再在实际胞面上求均方。

## 临界壁号相对无序壁号的费用

在由完整胞组成的有限自由宿主取 $N$ 个站，$\nu_j$ 表零场温度 $j$ 在 $K_b$ 上的边缘律。对同一宿主的齐次场临界态在壁上的投影 $\lambda$，有限概率律的熵变分给
$$
 D_2(\nu_c\Vert\nu_w)
 \ge D(\lambda\Vert\nu_w)-2D(\lambda\Vert\nu_c).
$$
这里 $D_2(p\Vert q)=\log\sum p^2/q$。在第一项用原来的带权面磁化作熵测试。其无序零场每站方差至多 $v_K=v+2bP_0+o_N(1)$，非负场下由 GHS 作同一二次上盖。第二项投影前的每站熵至多 $Hm_c(H)/2+o_N(1)$。在固定 $R,t,b$ 的热力学极限，$m_c(H)/H\ge V/(2W)\ge8(v+2bP_0)$，最后一个不等号对足够大的固定 $A$ 成立。因此
$$
 \liminf_{N\to\infty}\frac{R^3}{N}D_2(\nu_c\Vert\nu_w)
    \ge R^3\left[\frac{m_c(H)^2}{2(v+2bP_0)}-Hm_c(H)\right]
    \ge c_1T_F .                                                    \tag{3}
$$
这一步在有场只用真实平均磁化，最终比较的两份壁号律都在零场。也可对固定壁号直接平方其临界概率再除以无序概率，得到 $D_2(\nu_c\Vert\nu_w)=N[f_-+f_+]_N+\log E_{\nu_o}e^{-X_b}$，其中 $X_b=\sum_D(F_w^D+F_o^D-2F_c^D)$。这个等式的负指数在真正的有序零场壁号下取平均。有限宿主边缘可截到完整胞，固定 $b$ 后边缘的站密度趋零。

## 一条零场磁腿控制壁号似然

在任何有限零场铁磁 Ising 图上，设壁号函数 $U$ 在单翻 $x$ 时改变至多 $l_x$，壁外令 $l_x=0$。写 $G_j(x,y)=\langle\sigma_x\sigma_y\rangle_{j,0}$。对 $s\ge0$ 有
$$
 \log E_j\exp[s(U-E_jU)]\le C s^2\sum_{x,y}l_xG_j(x,y)l_y.         \tag{4}
$$
事实上，在正场 $h_x=sl_x/2$ 的原态中，密度乘子 $e^{sU-h\cdot\sigma}$ 逐站递减。FKG 使 $e^{sU}$ 倾斜的零场态受该正场原态随机支配。用负场同理可从下支配它。把倾斜态与未倾斜态各自单调耦合到上面的正场态，每处不匹配概率由相应磁化差的一半给出。由自旋翻转对称性，故 $|E_{j,sU}U-E_jU|\le C\sum_x l_x\langle\sigma_x\rangle_{j,h}$。GHS 从零积分给 $\langle\sigma_x\rangle_{j,h}\le\sum_y G_j(x,y)h_y$，再对 $s$ 积分即得 (4)。$U$ 的各处翻差可有任意符号。[非均匀场的 FKG 与 GHS 不等式](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)

令 $Y_K$ 为两端都在壁上的原键能之和，$F_j^D(\tau)=\log Z_{j,D}^{\tau}$ 包括胞内键及从胞内到壁的键。对 $j=w,o$ 定义
$$
 U_j=(c-j)Y_K+\sum_D(F_c^D-F_j^D),\qquad
      \frac{d\nu_c}{d\nu_j}=\frac{e^{U_j}}{E_j e^{U_j}} .
$$
由 Jensen，$D_2(\nu_c\Vert\nu_j)\le\log E_j e^{2(U_j-E_jU_j)}$。在一个胞的面上把 $x$ 从负翻正，$F_c^D-F_j^D$ 的增量**准确**为
$$
  2\operatorname{arctanh}(\tanh(c)m_{c,x}^{\eta})
      -2\operatorname{arctanh}(\tanh(j)m_{j,x}^{\eta}).              \tag{5}
$$
将删去的键乘回后，两种号的因子均为 $\cosh(j)[1\pm\tanh(j)m_{j,x}^{\eta}]$。因此 (5) 的绝对值至多 $C(t+a_{j,x})$，常数在临界附近一致。每个壁站最多邻接两个胞，两个坐标面相交的站只参与 $Y_K$。按一个基本周期相加，故 $\sum l_x^2\le C S_j$，$\sum l_x\le C[b^2t+\sum_{x\in\partial D}a_{j,x}]$。

自由宿主无序两点受原无序两点上盖。对任一原格站 $x$，法向相距 $n$ 的整层磁行和 $P_n$ 是 $|n|$ 的非增函数，$\sum_nP_n=v$。对三个面的族分别求和可得 $\sum_{y\in K_b}G_w(x,y)\le C(P_0+v/b)$，不要求 $x$ 位于各族的面上。Schur 行和界与 (4) 给
$$
  \limsup_{N\to\infty}\frac1N D_2(\nu_c\Vert\nu_w)
       \le \frac C{b^3}(P_0+v/b) S_w .                              \tag{6}
$$
这就证明 (1)。正对数幂下 $P_0\le C_A v/R$，$v\asymp_A R^{3/2}(\log R)^\alpha$、$t v=R^{o(1)}$。真正的面内键 $b^2t^2$ 在 (1) 右侧仅耗 $R^{-1/2+o(1)}$，开平方即得 (2)。一般平方边际上也可按实测 $P_0$ 取 $b=\lfloor c_0\min(R,v/P_0)\rfloor=R^{1-o(1)}$。此时 (1) 强制 $a_{w,\mathrm{rms}}/t\ge R^{1/4-o(1)}\sqrt{T_F}$。这里用 $P_0\le R^{1/2+o(1)}+Cv/R$ 和 $v=R^{3/2+o(1)}$，允许振幅在相邻半径间变动。

## 扣去胞内亲和度后的两侧上盖

对 $o$ 取原齐次正纯相的自发磁化 $m_o$ 与截断磁腿 $\Gamma_o^+(x,y)$，置 $k_{o,b}=\sup_{x\in K_b}\sum_{y\in K_b}\Gamma_o^+(x,y)$。有限自由宿主施上述非负场的磁化，受同场的无限正相上盖。在正相从零按 GHS 积分，得到 $m_o+\sum_y\Gamma_o^+(x,y)h_y$。故 (4) 对温度 $o$ 可用 $C s m_o\sum l_x+C s^2\sum l_x\Gamma_o^+(x,y)l_y$ 作上盖。对称宿主中出现的相共存只在第一项收费。

以 $\mathcal I_b$ 记原格各胞两温条件亲和度的每站总费用，$f_-+f_+=p(w,0)+p(o,0)-2p(c,0)$。对原来的精确边缘式 (11) 作一次 Cauchy–Schwarz，右侧至多 $[D_2(\nu_c\Vert\nu_w)+D_2(\nu_c\Vert\nu_o)]/N$。于是
$$
  b^3[f_-+f_+-\mathcal I_b]
     \le C\left[(P_0+v/b)S_w
         +k_{o,b}S_o
         +m_o\left(b^2t+\sum_{x\in\partial D}a_{o,x}\right)\right]. \tag{7}
$$
零场壁配分在固定 $b,t$ 时有界且只有有限作用距离，有限宿主取自由或周期边界得到同一比压强。两侧压强及胞内热量允许分别很大，(7) 上盖的是扣除后的量。对 (1) 的单侧检验则只需一枚有限胞在 $[w,c]$ 的磁化割线。其分子也可在保留其它全部壁号、去掉同一枚键的有限胞中，对 $\sum_e\operatorname{Cov}_{\beta}^{\eta}(\sigma_{z_x},\sigma_{e^-}\sigma_{e^+})$ 作有号温积分求得。

## 只读预定格片中的真实近邻键能

正对数幂下，在 $O(R)\times O(R)$ 的指定格片固定一棵最近邻生成树，依使前缀连通的次序读键能 $E_i=\sigma_{p_i}\sigma_{x_i}$，其中 $x_i$ 为新加入的站。置 $g_{j,i}(\zeta_{<i})=E_{j,0}(E_i\mid E_{<i}=\zeta_{<i})$。取样温度 $j$ 可选 $w$ 或 $c$。两种选择各自满足
$$
    c_2 T_F\ \le\ \frac12\log E_j
        \exp\left[C\sum_i
                (g_{c,i}(\zeta_{<i})-g_{w,i}(\zeta_{<i}))^2\right]. \tag{8}
$$
在原单片磁化下盖 (12) 中，先把各格层平移到同一预定片，再独立取层号以决定所用权重。由数据处理，整片号的 $D_2$ 至少为 $c_2T_F$。树键能确定站号至一次整体翻转，两个零场温度下余下的根号都是独立公平号，故只读键能时 $D_2$ 精确不变。每个连通前缀也有上述性质。给它选定根号后，新键能的正号率是新站取指定号的概率，统一有限能量使它远离零和一。写每步对数似然为 $L_i$，$p,q$ 为该步在 $c,w$ 的条件正号率。对 $j=c$ 取 $k=2$，对 $j=w$ 取 $k=4$。逐步二项求和给 $\log E_j(e^{kL_i}\mid\zeta_{<i})\le C(p-q)^2$，因为在 $p=q$ 的一阶项为零。乘起逐步归一的正鞅再用 Cauchy–Schwarz，就把整片键能的 $D_2$ 上盖为 (8) 的右侧。

每个差都是一枚真实面内键在 $[w,c]$ 上的热量。可先在有限自由宿主固定先前的键号，对下一枚键与全图热键和的条件协方差作有号温积分，再取宿主极限。于是
$$
 \max_{i,\zeta_{<i}}
 \frac{|g_{c,i}(\zeta_{<i})-g_{w,i}(\zeta_{<i})|}{t}
                  \ge c_3\frac{\sqrt{T_F}}{Rt}.                       \tag{9}
$$
对任意预定的上述面树及连通揭示次序，(8)–(9) 都成立。只要沿一列在所选的树次序中把实际每步的割线上盖到 $C/(Rt)$，或把 (8) 中某个真温度的指数矩上盖到常数，就有原场的非高斯子列。每站逐一取最大值时，(9) 的门槛为 $R^{1/2}(\log R)^\alpha\sqrt{T_F}/(tv)$ 的量级。指数矩则允许少量真实前缀产生较大的热响应。

短前缀的费用可在原格直接排除。由 Lebowitz 及 Cauchy–Schwarz，对于任意站对，$0\le G_c(x,y)-G_w(x,y)\le C\int_w^c B_\beta\,d\beta\le C t[\log(1/t)]^{2\alpha+1}$，其中 $B_\beta=\sum_z G_\beta(0,z)^2$。末步将 $G_\beta^2$ 截到半径 $(c-\beta)^{-2}$，内部用正对数幂临界上盖，外部用该半径以外的临界两点上确界乘 $\chi(\beta)=(c-\beta)^{-1+o(1)}$。在单调的自由 FK 两温耦合上，$k+2$ 个站的诱导连通分割改变的概率至多为所有站对的上述差之和。分割相同即可同号着色。给定长度 $k$ 的键前缀，其概率又至少为 $\epsilon^k$，$\epsilon>0$ 是单站有限能量常数。[FK 的单调性及两点连通表示，§2.1](https://link.springer.com/article/10.1007/s00220-019-03633-y)

故所有这样的前缀均有
$$
  |g_{c,k+1}-g_{w,k+1}|/t
    \le C\epsilon^{-k}(k+2)^2[\log(1/t)]^{2\alpha+1}.               \tag{10}
$$
取 $k\le\delta\log R$，$\delta>0$ 固定充分小，(10) 是 $o(1/(Rt))$。因此裸面键与任意这样长的已读连通键列都不能供给 (9)。仍缺对更长的真实面键前缀、或对 (2) 中单胞内邻站的独立上盖。
