# 用单层真实磁场控制缺陷面片外的键能

两份三维最近邻单位耦合格都在 $c=\beta_c$。只在同一平面 $\Pi$ 的对应站间加无量纲铁磁键 $g$。记 $e_\Pi(g)=\langle\sigma_0\tau_0\rangle_{g\Pi}$，$S_R=\Pi\cap Q_R$，$E_R(g)=\langle\sigma_0\tau_0\rangle_{g S_R}$。两者均在零外场的无限自由宿主中读出。写 $u_R=\sum_{Q_R}G_c(0,z)$、$h_R=u_R/R^3$、$s_R=u_R/R$、$J_R=u_R^2/R^3$、$B_R=\sum_{Q_R}G_c^2$、$B_\Pi=\sum_{\Pi}G_c^2$。$m_0(t)$ 是**一份未加跨键的原格**仅在整面施正场 $t$ 时的面磁化，$m_c(t)$ 是同一单层在三维均匀场中的磁化。

以下在 $q(r)=G_c(0,re_1)\asymp (1+r)^{-3/2}[\log(2+r)]^\alpha$、$\alpha>0$ 的端点工作。取一枚固定充分小 $\theta>0$，以 $g s_R\asymp\theta$ 选普通二幂半径，缩小比较常数使有限面核 $C_R=(G_c(i,j))_{i,j\in S_R}$ 的 $g\|C_R\|\le1/2$。在真正的单层面等温线上选 $H>0$ 使 $m_0(H)/H=1/(2g)$，记 $x=m_0(H)$。此割线在小场发散，在大场降至零。原计量有
$$
 0\le e_\Pi(g)-E_R(g)\le C_\alpha(h_R+x^2),\qquad
      h_R\asymp_\theta g^3[\log(1/g)]^{4\alpha}.                     \tag{1}
$$
被估的是在所有内面跨键已经加到 $g$ 后，再加任意多枚外面跨键的实际增量。已有的有限面片六圈误差及全高斯时的四圈系数仍在精确零场原格中读取。[有限面片及整张耦合面的真能量 (8)–(9)](plane-overlap-pressure.md#全格只读一枚同位键的响应)

## 整段加键共用的一枚正面场

先在任意两份相同的有限自由宿主工作。在所有可用面站给两层同一正场 $h=H/2=gx$。不要求各站的跨键相同。任一确定剖面 $0\le b_z\le g$ 的全部面站都满足
$$
 m_i\le x,\qquad
    \sum_{j\ {\rm 在两面}}\Gamma(i,j)\le \frac{x}{h}=\frac1g,
       \qquad \Gamma(i,j)=\langle\sigma_i;\sigma_j\rangle .          \tag{2}
$$
给每一待开边指定 $a_z=b_z/g$，在 $v\in[0,g]$ 开 $v a_z$，同时使所有面场为 $H-vx$。初始 $m_i\le x$ 由增域 GKS。在两副本对应点分别记 $z,\bar z$，GHS 给路径导数的上盖
$$
 \dot m_i\le\sum_{z\in\Pi}
    [\,\Gamma(i,z)(a_z m_{\bar z}-x)+
                         \Gamma(i,\bar z)(a_z m_z-x)\,].
$$
每个 $\Gamma$ 非负。面站中最大磁化相对 $x$ 的正部在初端为零，其上右导数至多为这项正部乘有限的最大面行和。故沿整段都不超过 $x$。在终图沿面外场由零到 $h$，GHS 凹性给 $h\sum_j\Gamma(i,j)\le m_i(h)-m_i(0)\le m_i(h)$。这样 (2) 对其后要用的每一真实剖面同时有效，有限宿主先后沿不同路径证明同一个上盖即可。

现在固定这个正面场，只开任何所选的跨键，参数长度至多 $g$，每键斜率在 $[0,1]$。两枚格点对的能量协方差至多为其交叉配对中的一条截断腿乘一条未截断腿，再加交换两腿或两配对的各项。其换源证明把场写成同一鬼站，分离的两枚真实源分量中至少一枚避鬼，揭出它后以未删图的未截断两点上盖另一枚，因而也适用于非齐次非负场。令
$$
      w(r)=(1+r)^{-3/2}[\log(2+r)]^\alpha,\qquad K(r)=w(r)+x^2 .
$$
在从无跨键到任意剖面 $b$ 的直线增键过程中，两层任意面站的截断两点都有
$$
                 0\le\Gamma(i,j)\le C_\alpha K(|i-j|_\Pi).          \tag{3}
$$
这里 $|i-j|_\Pi$ 为两点投影在同一坐标面后所量的格距。为证取有限图同一时刻的 $D(v)=\max_{i,j}\Gamma_v(i,j)/K(|i-j|_\Pi)$。$D(0)\le C_\alpha$ 由单层 GHS、MMS 与自由域比较得到。固定正场下各磁化随键强度非减，故 $\dot\Gamma(i,j)\le\partial_v\langle\sigma_i\sigma_j\rangle$。在上面的两腿式中写未截断腿为 $\Gamma+m_i m_j$。任一截断双腿项在 $r=|i-j|_\Pi$ 时总有一腿长度至少 $r/2$；仅对这条腿用 $C_\alpha D(v)K(r)$，另一腿直接用 (2) 对端口求和。这里对任意 $t\ge r/2$ 有 $K(t)\le C_\alpha K(r)$。常数项至多为 $C x^2/g$。因此在**同一个时间参数**上有
$$
              D(v)\le C_\alpha+
                 (C_\alpha/g)\int_0^v[1+D(s)]\,ds .
$$
一次 Gronwall 得 (3)，因 $v/g\le1$。常数不随距离的倍径层数、不随 $g$ 或宿主增长。所得点态界对所有剖面适用，故也可用于从内键全开以后才动外键的路径。[任意非负场的交叉截断腿 (16)](critical-energy-correlation.md#一个无序温度的真实场控制两侧能量差)

在 $g S_R$ 与 $g\Pi$ 间的后一段，$0$ 到每个待动端口均相距至少 $R$。再用两腿协方差上盖，(3) 和 $m_i m_j\le x^2$ 使长的未截断腿至多为 $C_\alpha(h_R+x^2)$，另一条截断腿的和仍至多 $1/g$。所以在真实正场 $h$ 下整段外区增加至多 $C_\alpha(h_R+x^2)$。正场的内键初值至多是同图的零场 $E_R(g)+x^2$，由 GHS 的截断两点撤场比较给出。零场末值又受正场末值上盖。固定 $R,g$ 作自由耗尽，GKS 给下界，即得 (1)。

## 三维均匀场及有序纯相能支付多少

取上述半径处的 $H_R^{\rm b}>0$ 使单层三维均匀场割线 $m_c(H_R^{\rm b})/H_R^{\rm b}=u_R$，记 $\mathcal K_R=m_c(H_R^{\rm b})^3/H_R^{\rm b}$。$\theta$ 足够小时，
$$
 x^2\le C\frac{\mathcal K_R}{u_R}
       \asymp_\theta g^3 J_R\mathcal K_R,\qquad
  e_\Pi(g)-E_R(g)\le C_{\alpha,\theta}g^3 J_R(J_R+\mathcal K_R).
                                                                         \tag{4}
$$
任给真实均匀体场 $b>0$，记 $\chi_{c,b}=\sum_{z\in\mathbb Z^3}\Gamma_b(0,z)$。先在原单层加这个体场，再开 $t$ 的整面场。GKS、GHS 及向均匀未截断二点的两侧 MMS 同时减去 $m_c(b)^2$，给
$$
        m_0(t)\le m_c(b)+t\sum_{z\in\Pi}\Gamma_b(0,z),\qquad
        \sum_{z\in\Pi}\Gamma_b(0,z)\le C_\alpha s_R+C\,\chi_{c,b}/R.
                                                                         \tag{5}
$$
内区以原零场磁权上盖。外区的面壳至多有 $C n$ 个点，每点由轴值 $\Gamma_b(0,ne_1)$ 支付。对应三维 $\ell^1$ 壳有至少 $c n^2$ 个点，每点至少是此轴值，故整个外区至多花 $C\chi_{c,b}/R$。如选 $b=H_R^{\rm b}$，则 $\chi_{c,b}\le u_R$，故面行和至多 $C s_R$。代 $t=H=2g x$，取 $2C g s_R\le1/2$，可吸收 $x$ 的这一份，即得 $x\le2m_c(H_R^{\rm b})$ 和 (4)。这里从原体场只读一点磁化和已匹配的割线。

还有单个有序零场温度的上盖。取任何 $\beta_o>c$，$m_o$ 为其正相自发磁化，$\chi^{\Pi}_{+,o}=\sum_{z\in\Pi}G^{\rm T}_{\beta_o,+}(0,z)$ 为其正相的面截断磁量。增耦、取正相、再从有序侧的零场沿面开场，GKS、GHS 给 $m_0(t)\le m_o+t\chi^\Pi_{+,o}$。因而
$$
       2g\chi^\Pi_{+,o}\le\tfrac12
       \quad\Longrightarrow\quad
       e_\Pi(g)-E_R(g)\le C_\alpha(h_R+m_o^2).                       \tag{6}
$$
这项比较允许有序侧的三维全易感率大于所需的二维行和。

还可以用同一真实体场、两个无序温区端点的一键能量来付清 (1) 的面片外费用。给定 $U=u_R$、固定 $0<\varepsilon<1$，用零场 $\chi(\beta_w)=\varepsilon U$ 定 $\beta_w<c$，$\Delta=c-\beta_w$。取任一 $1\le A_R=o(\sqrt{\log R})$，设三维均匀场 $b=A_R/\sqrt{R^3U}$，$\mathcal E_\beta(b)=3\langle\sigma_0\sigma_{e_1}\rangle_{\beta,b}$。若有一列 $R$ 满足
$$
          R^3\Delta[\mathcal E_c(b)-\mathcal E_{\beta_w}(b)]
                                      \le C A_R^2 ,                   \tag{6a}
$$
则该列 $x^2\le C' A_R^2 h_R=o(g^3[\log(1/g)]^{4\alpha+1})$，其中 $\theta$ 依 $C,\varepsilon$ 取足够小的固定值。确实热压强 Hessian 半正定，定场热容 $\partial_\beta\mathcal E_\beta(b)$ 至少为 $(\partial_\beta m_\beta(b))^2/\chi_{\beta,b}$。结合 $\chi_{\beta,b}\le S_\beta(b)=m_\beta(b)/b$、$\partial_\beta m_\beta(b)\ge0$，先沿温度积分再用 Cauchy–Schwarz 得
$$
 2b[\sqrt{S_c(b)}-\sqrt{S_{\beta_w}(b)}]
       \le \sqrt{\Delta[\mathcal E_c(b)-\mathcal E_{\beta_w}(b)]}.
$$
初端 $S_{\beta_w}(b)\le\varepsilon U$。由 (6a) 便有 $S_c(b)\le C_1U$，于是 (5) 的面行和至多 $C_2s_R$。代 $t=2gx$ 再吸收，得 $x\le2m_c(b)\le C_3 A_R\sqrt{h_R}$。若真温宽 $\Delta U\le C(\log R)^\tau$ 且此场的平均定场热容至多 $C(\log R)^\sigma$，只要 $\tau+\sigma/2<\alpha+1/2$，便可取 $A_R=(\log R)^v$，$\max(0,\tau+\sigma/2-\alpha)\le v<1/2$，在此**同一**场验证 (6a)。也可直接用固定磁化热容扣去后的平方根热积分，以 $A_R/R^{3/2}$ 为上盖。旧自然场的常数磁功要求 $A_R=O(1)$；此处允许增大的真实热费用，因为需要吸收的是面四圈多出来的一份对数。[固定磁化热容与原等温线 (15)](thermal-field-amplitude.md#两个正场端点与定磁化热容)

还有只收宏观距离的热响应的实现。取实际三维等温线记录 $b_0\downarrow0$ 及 $b_0^2V_R=1$，$V_R\asymp R^3U$ 是同一固定原空间体窗的方差。对每个这样的 $R$ 可取 $g=\theta/s_R$，无需把已选半径再挪到另一列。令 $v=\chi(\beta,0)$、$a(v)=\tfrac12(U/v)^{1+\nu}$，其中 $0<\nu<1/2$ 固定。令 $I_R$ 为在 $\beta(U)\le\beta\le c-(\log R)^{-k}/U$ 上，实际均匀场 $a(v)b_0$、距一枚热键至少 $c_0R$ 的正热面积；具体取纯截断磁腿行和与 $(S_\beta(a(v)b_0)/S_\beta(b_0))\,\sum_{\rm 远端}\operatorname{Cov}_{\beta,a(v)b_0}(E_e,\sigma_z)/(2m_\beta(a(v)b_0))$ 两者之小，$k,c_0>0$ 均固定。若
$$
     I_R=o(\log\log R),\qquad\text{则}\qquad
      x^2\le h_R(\log R)^{o(1)}=o(g^3 L_R),\qquad
      L_R=(C_R^4)_{00}.                                                \tag{6b}
$$
确实，旧真实热积分估计给温段上端的 $S_{\beta_*}(b_0)/U\le\exp[C(I_R+1)]$。用 $\partial_\beta S_\beta(b_0)\le6S_\beta(b_0)^2$ 越过余温段，因为 $6(\log R)^{-k}S_{\beta_*}(b_0)/U=o(1)$，故 $S_c(b_0)/U\le(\log R)^{o(1)}$。该等温线记录对全部过往剂量给 $S_c(a b_0)\le a^{-2/3+\epsilon_R}S_c(b_0)$，其中 $\epsilon_R\to0$、$1\le a\le b_{\rm fix}/b_0$，$b_{\rm fix}>0$ 固定。代 $a=H_R^{\rm b}/b_0$ 得 $a\le(\log R)^{o(1)}$；$a<1$ 时本已满足。因而 $\mathcal K_R=(H_R^{\rm b})^2U^3\le J_R(\log R)^{o(1)}$，用 (4) 即得 (6b)。若同一 $I_R=o(\log\log R)$ 对全部实半径的自然场成立，则 $b_0\asymp R^{-9/4}(\log R)^{-\alpha/2}$、$V_R$ 连续趋于无穷，故全部小 $b$ 都有 $m_c(b)\le b^{1/3}[\log(1/b)]^{2\alpha/3+o(1)}$，也可去掉上述等温线记录条件。这里不要求热面积有界。[保留邻站的远磁热积分 (11)–(13)](thermal-field-amplitude.md#同一热段上只控制一根正场两点的远尾) · [原等温线过往剂量记录 (8)](odd-end-screening.md#同一真长根要由多远的独立场标命中)

## 在整张实耦合面比较四圈振幅

记 $L_R=(C_R^4)_{00}$，则 $L_R\asymp(\log R)^{4\alpha+1}$、$J_R^2\asymp(\log R)^{4\alpha}$。在每个真实零场磁模型上，有限面片的四阶式给
$$
         e_\Pi(g)-gB_\Pi\le
               g^3 L_R+C_{\alpha,\theta}[g^3 J_R^2+x^2] .           \tag{7}
$$
事实上原两层独立时四标重叠的正四阶由三种四圈配对上盖，磁四阶损失逐项非负；有限片真实余项至多 $C g^5(C_R^6)_{00}\le C_\theta g^3J_R^2$。接入 (1) 并从线性项扣去片外的平方磁量即得 (7)。绝对值的同量级上盖同样成立，因有限片的四阶绝对值有同圈上盖，且 $g\sum_{\Pi\setminus S_R}G_c^2\le C_\theta g^3 J_R^2$。用原三维等温线的 $\mathcal K_R\lesssim B_R^3$ 可得对全部小 $g$ 的
$$
          |e_\Pi(g)-gB_\Pi|\le
                C_{\alpha,\theta}\,g^3[\log(1/g)]^{8\alpha+3}.       \tag{8}
$$
这使用真实体场的对数上盖。它独自仍大于全高斯所需的 $g^3L_R$。[原面片的四圈计数及六圈余项 (2)、(4)、(9)](plane-overlap-pressure.md) · [均匀体场的对数泡上盖](thermal-field-amplitude.md#在等温线记录上逐枚剔除承担四阶的零点)

若有一列 $g\downarrow0$ 满足 $\mathcal K_R=o(B_R)$，或 (6) 的真实有序温度可使 $m_o^2=o(g^3L_R)$，则全高斯要求这一列有**确定的整面振幅**
$$
           \frac{e_\Pi(g)-gB_\Pi}{g^3(C_R^4)_{00}}\ \longrightarrow 1 .
                                                                         \tag{9}
$$
(7) 给上极限，原有限片的同温高斯四圈及增键给下极限。也可直接要求 $x^2=o(g^3 L_R)$。体场版本使用 $B_R\asymp J_R\log R$：在 $\mathcal K_R/J_R\to\infty$ 且 $\mathcal K_R/B_R\to0$ 的历程，旧的有界磁功条件仍未成立，但新的面片外面已经不能改变主振幅。按 (9) 任一方向偏离固定份额，即给原临界非高斯子列。仅给原两点的正对数幂包络时，目前仍缺小于主对数的面磁化幅度上盖，或直接压低有限面片的四圈供应。[全格点能首项的既有下盖 (8)](plane-overlap-pressure.md#全格只读一枚同位键的响应)

式 (6a) 也独立给出 (9)。在有序温度一项中，例如只须沿某列 $\beta_o\downarrow c$ 读取同一温度的 $m_o,\chi^\Pi_{+,o}$。令 $X=\chi^\Pi_{+,o}$，若 $X\to\infty$ 且 $m_o^2 X^3=o([\log X]^{4\alpha+1})$，取预定小常数 $\lambda$、$g=\lambda/X$，则 (6) 左端已配准。这允许 $m_o^2 X^3/[\log X]^{4\alpha}$ 本身趋向无穷。

## 缺陷面自身的有序响应

记 $m_g(t)$ 为两层在同一弱键面上都施正场 $t$ 后其中一面的磁化，$M_g=m_g(0+)$。式 (2) 及 (4) 对整个面的极限给 $M_g\le x$。特别在上述双侧对数包络，$M_g\le C g^{3/2}[\log(1/g)]^{4\alpha+3/2}$。若确有一列 $g\downarrow0$ 满足 $M_g>0$，则还能仅在**这一缺陷模型**中测一份面割线。取 $y=5M_g/2<1$，可用
$$
  S_g^+(y)=\sup\{(y-M_g)/t:\ t>0,\;m_g(t)\ge y\}.
$$
这个数只需模型在严格正面场的读数，且 $S_g^+(y)\le\chi_g^+$，其中 $\chi_g^+$ 为 $t\downarrow0$ 的右切线磁化率，容许无穷。设 $H_0(y)$ 为单层面上达到磁化 $y$ 的真实场。增键 GKS 给 $y=m_0(H_0(y))\le m_g(H_0(y))$，因此
$$
     \frac{y^5}{H_0(y)^3}
              \le \frac{3125}{108} M_g^2 S_g^+(y)^3 .                \tag{10}
$$
常数来自 $(5/2)^5/(3/2)^3$。若原场全高斯，单层面等温线要求左边除以 $[\log(1/H_0(y))]^{4\alpha}$ 趋于无穷。$m_0(t)=t^{3/5+o(1)}$，所以 $\log(1/H_0(y))\asymp\log(1/M_g)$。因此一列真实正的 $M_g$ 与有界的 $M_g^2 S_g^+(5M_g/2)^3/[\log(1/M_g)]^{4\alpha}$ 已给非高斯子列。该结论没有预设所有 $g>0$ 都能单独建立缺陷面磁序。[单层面等温线及其全高斯幅度 (3)、(7)](magnetic-plane-isotherm.md)
