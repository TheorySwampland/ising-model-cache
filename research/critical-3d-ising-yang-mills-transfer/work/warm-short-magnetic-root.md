# 三个暖两点频率与宏距短磁根

在同一个三维无序温度 $\beta<\beta_c$，以真实 $G_\beta(0,y)/\chi$ 抽磁端 $y$，取 $0y$ 源加独立真空的完整整数分量 $K$。写 $a=\lceil\xi_{\rm ax}(\beta)\rceil$、$\chi=\sum G_\beta$、$W=|K|/\chi$。输入只需量到三个实频率的两点，以及原磁场四阶上盖所在的范围。定义
$$
 p(k)=\widehat G_\beta(k)/\chi,\quad
 \Xi(k)=\frac4{p(k)}-3-\frac1{p(2k)},\quad
 g=\frac{-\sum_{i,j,l}\kappa_{4,\beta}(\sigma_0,\sigma_i,\sigma_j,\sigma_l)}
          {a^3\chi^2}.                                                \tag{1}
$$
以下近临界列上假设 $\chi\asymp u_a$，且对 $1\le r\le a$ 有
$$
 \frac{u_{\beta,r}}{\chi}\le C(r/a)^{3/2},\qquad
 \frac{q_\beta(r)}{\chi/a^3}\le C(a/r)^{3/2}.
$$
临界磁振幅的前缀纪录或正对数幂支在上述暖质量条件下满足这两式。设有 $|k|\le C/a$、$p(k),p(2k)\ge\kappa$、$\Xi(k)\ge\kappa$，$\kappa>0$ 固定。则当 $g$ 充分小，对
$s_0(\kappa)\le s\le c_\kappa g^{-1/6}$ 有
$$
 \boxed{\quad
  P_{\beta}^{0S,0}\{\,|y|\ge c_\kappa a,\ |K|\le C_\kappa\chi/s\,\}
                         \ge c'_\kappa/s^2 .\quad}                    \tag{2}
$$
$S$ 表按普通易感率抽端。此处给的是整枚完整根的**总格点数**上盖，两磁端仍相隔固定比例的真实相关长度。先前的[穿壳极限 (1)](marginal-jump-transport.md)允许参考跳跃的两端各承载宏观磁量。(2) 将两个端区和所有中间区的格点计在同一笔上，误差随真实 $g$ 控制。

## 固定格动量的独立时钟

先在无序温度的大环面取 $f=\mathbf1$，各站独立以速率 $1/\chi_\Lambda$ 开钟，删除命中的普通双无源分量。$\ell^2(\pi)$ 此时用匀地址概率。用[固定钟的磁矩阵 (2)–(6)](fixed-clock-magnetic-root.md)所定义的 $T_t$；对单位 Fourier 向量 $v(x)=e^{ik\cdot x}$，未删矩阵本征值是 $p=p_\Lambda(k)\in[0,1]$。令 $r_t=p/(1+tp)$、$e_t=(T_t-r_t I)v$、$E_t(k)=E\|e_t\|^2$。固定温度取无限体积极限后，
$$
  m_k(s)=E_{\beta}^{0S,0}\!\left[e^{-sW}\cos(k\cdot y)\right],
  \qquad
  0\le r_s-m_k(s)=\frac1{(1+sp)^2}\int_0^s(1+tp)^2 E_t(k)\,dt.     \tag{3}
$$
在环面，$m_k(t)=E\langle v,T_t v\rangle$ 取实部；用源根避开全部独立钟作权即给其空间表达。生成元满足 $\mathcal L T=-T^2$，因此 $e_t$ 的漂移为 $-(T_t+r_tI)e_t$，且 $m_k'=-E\|T_t v\|^2$。与 $r'_t=-r_t^2$ 比较给 (3)。余图的磁两点损逐元非负，$|v_x|=1$，所以 $T_tv$ 的条件平方跳率不超过 $T_t\mathbf1$ 的相应量。

在 $\mathbf1$ 的噪声中按 $|x-y|\le r$ 分割，对近对保留真实的 $T_t\mathbf1$，其平均范数平方为 $-m_0'(t)\le C(1+t)^{-2}$。远对则用原温的未归一负四阶。给有限体积平移求和后，远对上盖在热力学极限为 $q_\beta(r)D_\beta/\chi^3$，$D_\beta=g a^3\chi^2$。故所有频率的平均平方跳率均至多为
$$
 C\left[\frac{u_{\beta,r}}{\chi(1+t)^2}
               + g\,\frac{q_\beta(r)a^3}{\chi}\right]
                  \le \frac{C\sqrt g}{1+t}
      \quad\bigl((r/a)^{3/2}\asymp(1+t)\sqrt g\le1\bigr).
$$
取整时可用无序反泡下盖 $g\gtrsim\chi^2/(a^3 B_\beta)$。本文的短距磁腿上盖给 $\sum_{|z|\le a}G_\beta(z)^2\lesssim(\chi^2/a^3)\log(2+a)$；外部由轴向对数凸性及 MMS 给 $G_\beta(z)\le C(\chi/a^3)e^{-c|z|/a}$。所以 $g\gtrsim1/\log(2+a)$，所选的 $r$ 在需要的近临界列总能取整。[无序侧反泡下盖](bubble-four-point-bound.md#从原临界格点到场子列) 对 $p\ge\kappa$，半正定性使 $E_t'(k)\le-2r_t E_t(k)+C\sqrt g/(1+t)$，积分 (3) 给
$$
             0\le r_s-m_k(s)\le C_\kappa s\sqrt g
          \qquad (1\le s\le c g^{-1/2}).                              \tag{4}
$$
先在固定 $\beta,r,s$ 的环面证，只用原零场可和的二点、四点上包络和一个有界的源根读数。无序态指数衰减使环面原量收敛；等价地先截根于有限盒，波数可取收敛的环面波数。每次在固定温度取该极限，之后再选趋临界的列。原场若全高斯，暖质量保重列上 $g\to0$，由同温体窗、热单调及暖指数尾给出。[原温的弱键输运与 $g$](magnetic-response-bond-range.md)

令 $D_k(y)=1-\cos(k\cdot y)$。其平方等于 $[3-4\cos(k\cdot y)+\cos(2k\cdot y)]/2$。由 (4)，在 (2) 的剂量区间，
$$
 E[D_k(y)e^{-sW}]\le C_\kappa/s^2,\qquad
 E[D_k(y)^2e^{-sW}]\ge c_\kappa/s^2.                                \tag{5}
$$
因为 $r_s=s^{-1}-p^{-1}s^{-2}+O_\kappa(s^{-3})$，平方测试的首个系数恰是 $\Xi(k)/2$；取 $s_0$ 够大、$c_\kappa$ 够小即可。先扣 $D_k(y)<\delta$，它对第二项的贡献至多 $\delta$ 乘第一项。再扣 $W>A/s$，在 $D_k\ge\delta$ 上只需 $e^{-A/2}E[e^{-sW/2}D_k]/\delta$，仍为 $C_{\kappa,\delta}e^{-A/2}s^{-2}$。故在剩余报告上有 $c'_\kappa/s^2$ 的未偏概率。$D_k\ge\delta$ 及 $|k|\le C/a$ 保证 $|y|\ge c_\kappa a$，证明 (2)。$s_0$ 可先加倍以容纳半剂量。

这个两点输入在多质量支有具体的谱含义。若真实归一暖两点在轴向频率 $k/a$ 的极限为两种或更多质量的正 Stieltjes 混合，写成 $p_\infty(\sqrt t)=\int(1+t v)^{-1}\rho(dv)$，其倒数是 $t$ 的严格凹函数。导两次后由 Cauchy–Schwarz 得到严格号，等号仅当 $v$ 在 $\rho$ 下为常数。因此任一固定 $t>0$ 都有 $4/p_\infty(\sqrt t)-3-1/p_\infty(2\sqrt t)>0$。单一质量给零。应用 (2) 也可直接测 (1)，无需先取谱型的极限。

## 短根给另一真实温度的远磁腿定价

在同一列，任取 $\beta_c/2\le\beta'<\beta$，$a'=\lceil\xi_{\rm ax}(\beta')\rceil$。保留 (2) 的整份根报告，比较两色在两温度的未归一两端磁权，得到
$$
 \frac1\chi\sum_{|y|\ge c_\kappa a} G_{\beta'}(0,y)
      \ge \frac{c_\kappa}{s^2}
              e^{-C_\kappa(\beta-\beta')\chi/s},\qquad
 \frac{a}{a'}\le C_\kappa\left(1+\log s+
                                 \frac{(\beta-\beta')\chi}{s}\right). \tag{6}
$$
固定根内两色每键的零、正偶、奇类别，非零类权为 $\cosh\beta-1,\sinh\beta$，降耦合的每个对数价格至多 $C(\beta-\beta')$。根邻接的非零键数至多 $6|K|$，两色只再付固定倍数；所有根外双真空的因子为 $(Z_{H-K}/Z_H)^2$，降耦合时由 GKS 只增。在有限图作同一更温，保留短根并在终温收起全部根，即给第一式。第二式用普通无序暖两点在超过 $c_\kappa a$ 的总质量上盖 $C\chi_{\beta'}\exp(-c'_\kappa a/a')$，且 $\chi_{\beta'}\le\chi$。[真实轴长的均匀磁尾 (3)](warm-magnetic-field-scale.md#只读两个实场的磁两点)

例如若一列真实温对在 (1) 的三频检验有正份额，且长度比 $a/a'$ 超过 $\log(2+1/g)+(\beta-\beta')\chi g^{1/6}$ 的无界倍数，则 (6) 排除此列上 $g\to0$，在暖磁量匹配时即给原临界非高斯子列。此处须独立得到短根的下尾不足，或得到这一同模型的温宽与长度比。仅有三频曲率为正尚能与足够慢的暖长度变化共存。
