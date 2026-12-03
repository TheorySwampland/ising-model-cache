# 同一小孔在两个磁尺度上的传递

沿用[指定平面小孔与真实热钟](seam-component-matching.md)的 $A,B,R,\chi_R,\rho_R=\chi_R/R^3,V_R=R^3\chi_R$。指定孔中心 $z_0R$、半宽 $r\le cR$，仅孔内法向缝键可取 $0\le J_e\le\beta_c$，两半内部保持原临界耦合。以下先固定 $R$ 在真正自由半空间上读磁势。两侧各取一个边长与 $s$ 可比的三维访问小盒 $U_s^+,U_s^-$，位于孔中心附近，距面也与 $s$ 可比，$1\le s\le c r$；整数很小时可调整格点。$G_J(U,V)$ 指两个指标自旋之和的普通协方差。

## 法向望远镜给每个孔内深度供应一条磁腿

在原严格磁历史记录或具有非零空间 Yukawa 部分的原曲率切向，存在不依赖 $i,R$ 的 $c,c_1>0$。在 $A$ 所在的自由半空间 $D_+$ 中，深度 $0\le i\le c_1R$、横距孔中心 $\le c_1R$ 的每点 $w$ 都满足
$$
                  G_{D_+}(A,w)\ge c\,(i+1)\chi_R/R .               \tag{1}
$$
另一半的 $B$ 同样成立。常数可依两个固定源及指定宏观孔位。不要求 $i$ 是记录尺度。

令 $D_+=\{x_1\ge0\}$，将 $w=(i,z)$ 关于 $x_1=-1$ 镜为 $\bar w=(-i-2,z)$。在全格给定该站面自旋。两侧条件独立，镜像对称使 $G_c(x-w)-G_c(x-\bar w)$ 为原侧的平均条件协方差。条件外场带符号，Ding–Song–Sun 将其上盖于零场自由半空间二点。因此这个非负镜像差是 $G_{D_+}(w,x)$ 的下盖。取一个临时体柱 $x=(n,z+v)$，$aR\le n\le bR$、$|v|_\infty\le aR$，其中先固定 $b>0$ 小于 $A$ 的最小高度的四分之一。再取足够小但固定的 $a<b/4$ 和 $c_1<a/4$。固定 $v$，沿 $n$ 相加镜像差，恰等于起始处 $2i+2$ 层的二点和减去末端同样多层的二点和。末端每项至多 $C_b\rho_R$。起始处的各位移在 $|x|_1\le 5aR$ 内，可使其每项至少 $(C_b+1)\rho_R$：严格记录用滑动红外与内壳质量，非接触切向用有限质量带在小固定环上的 $c a^2$ 质量；两者的逐点 MMS 推导见[小孔的体内短腿](seam-component-matching.md#先接的指定小孔)。整个体柱的 $G_{D_+}(w,x)$ 总和因而至少是 $c(i+1)R^2\rho_R$，对 $i=0$ 也有此式。[Ding–Song–Sun，推论 1.3](https://arxiv.org/html/2107.09243v3#S1)

将这个体柱传到指定的 $A$ 只需一次原二访。对任意非负源 $X,Y$ 和有限访问集 $U$，令 $m=\inf_{u\in U}G_J(X,u)>0$、$D_U=\sup_{u\in U}\sum_{v\in U}G_J(u,v)$。在两访问不等式中对 $u$ 取权 $1/G_J(X,u)$，恰好消去这条腿，得到
$$
                     G_J(X,Y)\ge \frac{m}{2D_U}G_J(U,Y).           \tag{2}
$$
具体地，分子是 $G_J(U,Y)^2$，分母至多 $2D_U G_J(U,Y)/m$。这里没有对两端磁势作统一上下比的假设。[原电流的一访、两访公式](../../critical-3d-ising-lorentzian/work/interior-point-correlation.md#带两点源的中间访问) 取 $X$ 为 $A$ 正平台的一站、$Y=w$，访问集是刚才的体柱。平台到体柱的点距以及两者到面距离，均在固定 $R$ 比例内。小立方镜像与有限次体内两访使 $m\ge c\rho_R$，$D_U\le C\chi_R$。这次宏观移动的成本与 $s,r,i$ 全部无关。对 $A$ 的正平台 $\gtrsim R^3$ 个站求和即得 (1)。

## 实际局部两点只需传一次

真实自由面磁通还给 (1) 一个可取较大者的补充。记 $\Phi_j=\sum_{|z|_\infty\le j}G_{D_+}((0,0),(j,z))$，$S_\partial(s)=\sum_{|z|_\infty\le s}G_{D_+}((0,0),(0,z))$，$\bar\Phi_R$ 是 $j\in[a_0R,2a_0R]$ 的 $\Phi_j$ 平均，其中 $a_0$ 是预定的小常数。每个离孔中心 $O(R)$ 的面站 $z$ 到其正上方一个宏观体柱的磁腿总和至少是 $cR\bar\Phi_R$，在体柱内逐层保留半宽 $j$ 的横窗即可。像 (1) 一样在固定深度作一次 (2)，把柱传到任一侧的指定源；从而 $G_{D_+}(A,z)\ge cR\bar\Phi_R$。对于深度 $i\asymp s$ 的访问点 $w$，在 (2) 以其正下方半宽 $i$ 的自由面方形作访问集，行和至多 $S_\partial(Cs)$。因此在每个未再删去体点的孔状态，两侧访问盒的外磁势最小值还至少是
$$
                 c R\bar\Phi_R\,\frac{\min_{i\asymp s}\Phi_i}{S_\partial(Cs)} .              \tag{2a}
$$
深度范围取实际访问盒的范围。有限自由面磁化率分支可将分母直接上盖于 $s_H$；无穷分支只读有限截断。以下写出的保守费用用 (1)；(2a) 较大时，可在每一侧改用它，从原面通量取回相应余量。[同一自由面的磁通与跨层比较](surface-flux-history.md)

对孔键的每一份当前剖面 $J$，有
$$
 \frac{G_J(A,B)}{V_R}\ge c\,\tau(R,s)\,
   \frac{G_J(U_s^+,U_s^-)}{V_s},\qquad
          \tau(R,s)=\left(\frac{s}{R}\right)^2\frac{\rho_R}{\rho_s} .    \tag{3}
$$
先对 $A,U_s^+$ 再对 $B,U_s^-$ 用 (2)。各端的最小磁势由自由半空间的 (1) 下盖，两个访问集的行和至多 $C\chi_s$；恢复或减弱孔内键不损失这两份裸磁势。如此在未归一单位中乘两次 $cs\chi_R/(R\chi_s)$，整理方差单位即得 (3)。不同形状的 $A,B$、同一恢复次序中每个时刻都适用，$J$ 两侧须保有原半空间；后来删去大量体点，(1) 不能自动沿用。(3) 比较当时的累积磁钟，不比较每条键的导数。若某时孔内的 $U_s^+,U_s^-$ 已建立 $bV_s$，外磁窗到该时的热记录便已有 $cb\tau(R,s)V_R$ 的实际质量。

接完孔时，可用其内一个真正的全耦合自由立方从下方支付右端。以下给出几个可核算的量词。

* 在严格历史 $\chi_t/\chi_R\le C(t/R)^a$、$1<a<2$ 下写 $\theta=r/R$。有 $q(cr)\le C\theta^{a-3}\rho_R$。取 $\lambda=c_2\theta^{3-a}$，$s\asymp c_3\lambda^{2/a}R$，常数依次取小。在 $\lambda R$ 的质量中扣掉半宽 $Cs$ 的内盒，得 $q(Cs)\ge c\rho_R/\lambda$；可使它超过小孔自由立方的六面镜像总额 $Cq(cr)$ 并至少剩下 $c\rho_R\theta^{a-3}$。两访问盒中逐点因此有这个下盖，且 $\rho_s\le C(s/R)^{a-3}\rho_R$。代入 (3) 得
$$
       G_{P_r}(A,B)/V_R\ge c\,\theta^{(3-a)(16/a-5)}.               \tag{4}
$$
  这里只需 $s$ 大于一枚固定的取整门槛，因而允许与 $R$ 联动的孔径。例如 $r=R^\gamma$、$1-a/[2(3-a)]<\gamma<1$ 可以预先指定。

* 在具有非零空间部分的曲率切向，固定任意 $0<\theta<\theta_0$。其穿孔密度为正 Yukawa 混合 $H(t)$，满足 $H(s)\ge (t/s)H(t)$ 于 $0<s<t$，且 $H(t)\ge c/t$ 于小 $t$。由外环和内环分别配合 MMS，固定 $u>0$ 时有 $\liminf q(\lfloor uR\rfloor)/\rho_R\ge cH(Cu)$ 和 $\limsup q(\lfloor uR\rfloor)/\rho_R\le C H(cu)$。两环都离开接触点。故取 $s=\lfloor\varepsilon_0\theta R\rfloor$，使 $\varepsilon_0$ 足够小且与 $\theta$ 无关，小孔自由立方内两访问盒之间的点态下盖至少是 $c\rho_R/\theta$。由 $\rho_s\le C(R/s)^3\rho_R$ 和 (3) 有
$$
           \liminf_R G_{P_{\lfloor\theta R\rfloor}}(A,B)/V_R
                                  \ge c\theta^{7}.                   \tag{5}
$$
  常数与 $\theta$ 无关，有限格进入该下界的时间仍可依 $\theta$。若同一切向还具 $\chi_{tR}/\chi_R\le C t^a$ 的固定尺度内控，上式的幂可换为 $7-2a$。若全格 $q$ 本身按 $r^{-p}L(r)$ 正则变化、$0<p<3$，取固定小 $s/r$ 就有 $q(Cs)\ge 2C' q(cr)$、$\rho_s\asymp q(s)$；于是 (3) 在这些尺度直接给 $c(r/R)^2\rho_R/\rho_r$。这是同一模型在 $r,R$ 的比较，慢变因子保留在 $\rho_R/\rho_r$ 中。

* 在 $p_*=3/2$ 的曲率子列，即使全格只知所有整数的 $q(n)=n^{-3/2+o(1)}$，也能预定任意 $r=\lfloor R^\gamma\rfloor$、$0<\gamma<1$。对每个固定小 $\eta>0$ 取 $s=\lfloor r^{1-\eta}\rfloor$，两盒间的原磁腿至少 $q(Cs)\gg q(cr)$，小孔镜像损失可付。又 $\rho_s=s^{-3/2+o(1)}$，故孔内两点除以 $V_s$ 至少为 $s^{-o(1)}$。代入 (3) 再送 $\eta\downarrow0$ 得
$$
 \liminf_R\frac{\log[G_{P_r}(A,B)/V_R]}{\log R}
                         \ge-\tfrac72(1-\gamma).                    \tag{6}
$$
  这给真实传输的幂下界；要用[嵌套穿孔数](seam-component-matching.md#在剩余图内再次抽取)，仍须将该传输与同一 $R$ 的四点缺口平方根比较。[平方端点的全尺度轴向磁腿](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)

## 小尺度损失进入大尺度四点的单位

令 $Q_s$ 为孔附近尺度 $s$ 的固定非负体窗，$D_\infty(X)=-\kappa_{4,c}(X,X,X,X)$。记 $d_R=[D_\infty(A)D_\infty(B)]^{1/2}/V_R^2$、$d_s=D_\infty(Q_s)/V_s^2$。选择孔键恢复路径及其一段，设该段实际外端热记录总质量为 $a_{Rr}V_R$。选择首段至某个时刻时，(3) 可给 $a_{Rr}$ 实际下盖。在按这段真实热权归一、抽到的同一份 $(J,K)$ 上有
$$
 2a_{Rr}\,\mathbb E\frac{V_J(Q_s)-V_{J,\setminus K}(Q_s)}{V_s}
                          \le \sqrt{d_Rd_s}.                        \tag{7}
$$
对 $A,B$ 外端分别按源权求和，用热分量正增量、四点增键及四槽 Hölder，未归一右侧至多 $D_\infty(A)^{1/4}D_\infty(B)^{1/4}D_\infty(Q_s)^{1/2}$。因此若孔内探针在这段外端热记录上以概率 $b$ 损失 $\lambda V_s$，则原 $d_R\ge(2a_{Rr} b\lambda)^2/d_s$。这是把局部损失传入大尺度四点的充分输入。它要求按大窗的实际热记录取样，只知道小窗自己的热钟上发生同样损失尚不够。[逐键正预算](thermal-component-matching.md#逐键的正增量) · [四槽 Hölder](../../critical-3d-ising-lorentzian/work/first-order-magnetic-cluster.md)

## 删域以后仍适用的外余图边界权

另有从大向小的上界，给已经删去任意站或降低剩余键的图 $H$ 使用。对正、负两侧各自独立选 $\ell_\pm\in[2r,3r]\cap\mathbb Z$；设 $r\le cR$ 使两个外磁源都远离这些孔周立方。设 $D^+_\ell$ 是正半空间中扣去以孔中心为心、半宽 $\ell$ 的半立方后所得的原自由外余图。$\Gamma^+_\ell$ 是被扣去的半立方中与此外余图有近邻键的内边界站。定义非负表面权
$$
  P^+_\ell(z)=\mathbf1_{z\in\Gamma^+_\ell}\tanh\beta_c
      \sum_{v\sim z,\ v\in D^+_\ell}G_{D^+_\ell}(A,v),\qquad
  P^+(z)=\frac{\sum_{\ell=2r}^{3r} P^+_\ell(z)}{r+1} .
$$
负侧对 $B$ 同样定义 $P^-$。这些确定的权来自孔边的真实外余图，支撑在厚度 $r$ 的两个三维半环带。先对 $H$ 在正侧外余图、再在负侧外余图用 Simon–Lieb 截断不等式。外余图内的磁腿由 GKS 用上式中未删的磁腿支付；其余跨孔两点始终是 $H$ 中的二点。外余图不会在别处通过缝键跨侧，因为全部可用孔键都在 $Q_r$ 内。对 $\ell_+,\ell_-$ 独立平均即得
$$
                G_H(A,B)\le G_H(P^+,P^-) .                         \tag{8}
$$
删除站的源系数照例补零。(8) 给每轮嵌套图使用同一对预设的小孔端口读数。例如晚段原磁钟为 $C_J=G_J(A,B)$，若同一 $K$ 使 $G_{J,\setminus K}(P^+,P^-)\le(1-\lambda)C_J$，则 $V_J(A+B)-V_{J,\setminus K}(A+B)\ge2\lambda C_J$。这里比较的是删域后的绝对协方差与该时刻的原磁钟；无须将两个独立的传输下界相减。[Simon–Lieb 不等式与骨架切割](https://arxiv.org/pdf/1502.03050)

若能由原外余图另证 $\|P^\pm\|_\infty\le C r\chi_R/(R\chi_r)$，(8) 除以 $V_R$ 便是 $C\tau(R,r)$ 乘以同图半环带的未加权两点除以 $V_r$。该条件把上方的传输因子配到 (3) 的自然量级。每一站只出现在常数枚不同的格壳上；以全格裸势代替外余图目前只给 $\|P^\pm\|_\infty\le C\chi_R/r$，其差额因子为 $R\chi_r/r^2$。两项条件均可只对实际加权总和作更精细的检验。现已消去按 $R/r$ 重复的粗管成本，仍缺对真实热记录的孔内损失或对剩余外余图入射权的足够控制，孔截面的站数也尚不能换成尺度无关的嵌套次数上限。
