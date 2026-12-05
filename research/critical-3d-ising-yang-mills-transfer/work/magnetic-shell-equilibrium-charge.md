# 普通大根的壳势低尾与整根平衡荷

在三维最近邻、单位耦合、精确临界零场的无限自由态，设轴向两点在全部充分大半径有双侧包络
$$
 q(r)\asymp r^{-3/2}[\log(2+r)]^\alpha,\qquad \alpha\ge0 .
$$
记 $u_R=\sum_{Q_R}G(0,z)$、$h_R=u_R/R^3$、$J_R=u_Rh_R$、$B_R=\sum_{Q_R}G(0,z)^2$，故 $J_R\asymp(\log R)^{2\alpha}$、$B_R\asymp J_R\log R$。对普通双无源原点簇 $C$ 数全格体量 $M=|C|$。以 $C_*=F_*(\mathcal L)$ 表由原零横动量磁谱构造的全格 Markov Green 核，$\operatorname{cap}_*(C)$ 是该核的容量。对任意固定 $0<w<b<\infty$ 取 $E_R=\{w u_R\le M\le b u_R\}$。当 $P_{00}(E_R)\ge c_0 h_R$ 时，
$$
 h_R E_{00}[\operatorname{cap}_*(C)\mid E_R]
 \le C_{w,b,c_0}J_R\log\log(3+R)
           \left[\frac{1}{B_R}+\frac{1}{\log(2+R)}\right].           \tag{1}
$$
估计作用于整枚分量，包括可能被最优荷选中的外露格站。式 (8) 还给真实宽窗方差损选根的定量上盖。在 $0\le\alpha<1/2$ 的两点支上，它迫使原立方窗缺口 $d_R^\square\to0$，故所有方差归一的磁化场标度子列均须高斯。文末另及 $\sqrt{\log R}$ 振幅带严格迭代对数衰减的情形。这些判定以真实两点在全部充分大半径的包络为前提。[原泡尺度与普通体量界 (7)–(8)](ordinary-vacuum-mass-spectrum.md#原格自身的双侧体量界与方差损选根) · [已知一部分实站的两侧容量 (8)–(9)](vacuum-mass-renewal.md#同一宏距大簇上能反复择邻的站集)

## 一条普通源的两次实际访问

先固定 $0<a<a'<1$，例如 $a=1/4,a'=1/2$。以下用 $s$ 遍历 $R^a\le s\le R^{a'}/2$ 的二幂，$A_s=Q_{2s-1}\setminus Q_{s-1}$。令 $m$ 为尺度数，$m\asymp\log R$。固定任意 $K_0>0$，取
$$
 R/[\log(2+R)]^{K_0}\le |y|_\infty\le R[\log(2+R)]^{K_0}.
$$
在 $0y+\varnothing$ 的真实两色电流上，$K$ 为完整源分量，取 $X_s=\sum_{z\in A_s\cap K}C_*(0,z)$、$X=\sum_s X_s$。这份律准确满足
$$
 \begin{split}
 P(z\in K)&=G(0,z)G(z,y)/G(0,y),\\
 P(z,w\in K)&\le
 [G(0,z)G(z,w)G(w,y)+G(0,w)G(w,z)G(z,y)]/G(0,y).
 \end{split}                                                         \tag{2}
$$
第二式中每个次序的系数均为一。可以先从一访扣去没有访问 $w$ 的权。揭该无源分量后，余权是两条删域磁腿相乘；把删前删后的积作差，两项一次损分别给 (2) 的两个次序，另有一个被扣去的非负乘积。重合站也可如此处理。[两访的同域证明及其系数 (3)](incipient-root-mass-balance.md#一个只用原两点的有限格混合下限)

写 $m_s=E X_s$。在所取全段上 $C_*(0,z)\asymp G(0,z)$，又 $G(z,y)/G(0,y)=1+O(R^{-c})$，故 $m_s\asymp J_R$，$E X\asymp B_R$。使用的全方向比较如下。在 $|x|\asymp t$ 时有一个正径向 Yukawa 混合核 $K_*(|x|)$，$G(0,x)=K_*(|x|)(1+O(t^{-c_1}))$；格 Markov 参照同样有这个相对幂精度。$rK_*(r)$ 是正 Laplace 变换，双侧包络使其固定倍径比有界。由对数凸性，$|\partial_r\log K_*(r)|\le C/r$。从而在 $|z|\le |v|/2$ 有 $G(z,v)/G(0,v)=1+O(|z|/|v|+|v|^{-c_1})$。这些界对该段全部 $y$ 一致，常数可依 $K_0,a,a'$。[格磁谱参照与相对位移 (1)–(2)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)

对 $t\ge 8s$（若需比较欧氏范数可再增大固定倍数），(2) 的第一个次序与两条一访之积的比是 $G(z,w)G(0,y)/[G(0,w)G(z,y)]$，其上盖为 $1+C(s/t+R^{-c})$。反次序的相同比至多 $C(s/t)^{3/2}$，因 $s,t$ 均在上述固定幂区间。故 $\operatorname{Cov}(X_s,X_t)\le C m_sm_t(s/t+R^{-c})$。对相邻固定倍径和同壳的项，在 (2) 中先求 $w$，短腿行和至多 $C u_{Ct}$，其它壳权直接以上盖 $C h_s$ 计，得到 $E(X_s X_t)\le C J_R^2$。按尺度距离求和可得
$$
    0\le\operatorname{Var}_{0y,0} X\le C m J_R^2,qquad
    P^{0y,0}(X<c_1 B_R)\le C/\log R .                               \tag{3}
$$
这里估的是同一物理源根上的原势。间隔很大的壳在两访上盖中主要只付一个次序，因而减掉均值平方后没有留下 $m^2$ 项。

## 在普通未标根上控制低势站

对上述壳每站放剂量 $v C_*(0,z)$ 的独立 Poisson 钟，先从一份普通双真空删去全部碰钟分量，余域为 $D$，$T=G_D(0,y)/G(0,y)\in[0,1]$。按一条源插入和两条同端源插入，分别得 $E_{0y,0}e^{-vX}=E T$、$E_{0y,0y}e^{-vX}=E T^2$。这给 $E_{0y,0y}e^{-vX}\le E_{0y,0}e^{-vX}$。取 $v=C_1\log\log(3+R)/B_R$，$C_1$ 足够大，(3) 右侧及 $e^{-v c_1B_R}$ 合计至多 $C/\log R$。故
$$
   P^{0y,0y}(X<1/v)\le C/\log R .                                   \tag{4}
$$
没有将 Laplace 序当成相同阈值的概率序。[同一余图的一、二次方 (1)](short-root-mass-transport.md#退去两枚宏观端标)

对普通 $C$ 置 $U_C(x)=\sum_{z\in C}C_*(x,z)$。在 $E_R$ 上匀选 $C$ 的第二枚站 $y$。当 $|y|_\infty<\epsilon R$ 时，其未归一权至多
$$
 (w u_R)^{-1}
    [P_{00}(E_R)\,E_{00}|C\cap Q_{\epsilon R}|^2]^{1/2}
       \le C_w h_R\epsilon^{3/4} .
$$
这里取 $\epsilon=(\log(2+R))^{-K_0}$，用 $P_{00}(M\ge w u_R)\le C_wh_R$、真空三访给出的 $E|C\cap Q_t|^2\le C h_tu_t^2$，并用 $\log(\epsilon R)\asymp\log R$。$|y|_\infty>R/\epsilon$ 的权至多是原点根的六面逃逸率 $C h_R\epsilon^{3/2}$。中间各 $y$ 的未归一权，把 $1/M$ 上盖为 $1/(wu_R)$，用 $P_{00}(0\leftrightarrow y)=G(0,y)^2$ 及同簇后的总整数换源；$\{U_C(0)<1/v\}$ 蕴涵 $\{X<1/v\}$。这些 $y$ 只有 $O(\log\log R)$ 张二幂壳，其平方磁量之和至多 $C J_R\log\log(3+R)$。在 (4) 求和，选固定 $K_0>4$，得到
$$
 P_{00}\{E_R,\ U_C(0)<c_2 B_R/\log\log(3+R)\}
      \le C_w h_R\frac{\log\log(3+R)}{\log(2+R)} .                    \tag{5}
$$
此处保留了真正的全格簇质量；给第二端设截断只用于证明 (5)。

令 $e_C$ 为 $C_*$ 过程的平衡荷，取规范 $C_* e_C=1$ 于有限集 $C$、$\sum e_C=\operatorname{cap}_*(C)$。最后离开分解给 $0\le e_C(x)\le 1/C_*(0,0)$。普通双真空平移不变，且 $E_R$ 在一个簇上对各锚相同。把每站的荷平摊在本簇内，再把 $e_C(x)C_*(x,z)$ 在两个真实簇站之间互换方向，分别有
$$
 E_{00}[\mathbf1_{E_R}\operatorname{cap}_*(C)/M]
       =E_{00}[\mathbf1_{E_R}e_C(0)],\qquad
 E_{00}[\mathbf1_{E_R} e_C(0)U_C(0)]=P_{00}(E_R).                   \tag{6}
$$
在 (5) 的低势区用点荷的常数上盖，在其余报告用 (6) 第二式。因此即使质量带没有概率下盖，也有
$$
 E_{00}[\mathbf1_{E_R}e_C(0)]\le C_w h_R\log\log(3+R)
                 [B_R^{-1}+1/\log(2+R)] .
$$
再用 (6) 第一式和 $M\le b u_R$，即得 (1) 及未条件的版本。这里控制了最优正荷在未留作高势核心的全部真实站上的贡献。[同一普通大簇的均匀站重标](vacuum-mass-renewal.md#只按原簇体量筛选后的站环境)

## 从平衡荷到真实删域方差

对任一有限 $P\subset\mathbb Z^3$，以及固定形状的平滑宽窗 $F$（按原方差归一），有
$$
 0\le G_H(F,F)-G_{H-P}(F,F)
           \le C_F h_R\operatorname{cap}_*(P)                        \tag{7}
$$
于非负 $F$。上侧也适用于有号测试的有号差。为证，删掉一站 $z$ 时，给 $\sigma_z=+$ 的条件协方差是 $G_H$ 在 $z$ 上的 Schur 补，因为其条件均值为 $G_H(i,z)$，给负号只作全局翻号。给正号后，图 $H-z$ 的各个相邻站得到非负场 $J_{iz}$。Ding–Song–Sun 的正场协方差矩阵序使这份条件协方差小于等于 $G_{H-z}$。逐站使用，并用 Schur 补的变分式和矩阵序，可得
$$
   G_H(F,F)-G_{H-P}(F,F)\le g_{F,P}^{\mathsf T}G_P^{-1}g_{F,P},
   \qquad g_F(i)=G_H(i,F).
$$
这也容许 $F$ 在 $P$ 有站权，右侧即观察 $P$ 的线性自旋后能够解释的方差。先在有限宿主得到不等式，再固定 $R,P$ 作自由耗尽。[正场矩阵序 (1)](finite-field-thermal-spectrum.md#实场的矩阵序)

在全格 Fourier 空间有 $G\succeq c C_*$。小动量处，$\widehat G(k)$ 与 $F_*(\widehat{\mathcal L}(k))$ 的差是 $O(1/|k|)$，而 $F_*(r^{-2})\asymp u_r$。离零动量处，给定棋盘一色后另一色各站条件独立，条件方差至少 $\operatorname{sech}^2(6\beta_c)$。交换两色取较大的条件方差下界，得 $G\succeq cI$；$C_*$ 在该动量区有界。这证明全算子比较。[原格旋转谱参照](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md) · [盒行和与 $F_*(r^{-2})$](separator-dose-rate.md#同一格上保住可变小球的跳跃)

给出使 (7) 的常数在全格一致的能量证明。取窗心为原点，$F_i=f(i/R)/\sqrt{R^3u_R}$，$f$ 光滑、紧支，改变一个固定归一因子无碍。置 $a(i)=g_F(i)/\sqrt{h_R}$、$t=R+|i|$。用原磁腿卷积和，把一格差分移到 $f$ 上，得 $|a(i)|+R|\nabla a(i)|\le C_f h_t/h_R$。在核心 $|i|\le C_f R$ 用原核的盒行和，在外区用到窗的距离与 $t$ 可比。记 $\mathcal E_*$ 为 $C_*$ 的 Dirichlet 形式，$j(z)$ 为其对称跳率。$\Psi=1/F_*$ 是 Bernstein 函数，$\Psi(0)=0$，且
$$
 \sum_z j(z)\min(1,|z|^2/r^2)\le C/u_r,\qquad
          j(z)\le C/[r^3 u_r]\quad (r=|z|\ge1).
$$
首式用从属前格游走的截断二阶矩上盖 $C\min(1,v/r^2)$ 对 Bernstein 表示积分。次式对转移核用 $p_v(z)\le C r^{-3}\min(1,v/r^2)$ 再积分，另加漂移带来的最近邻项。具体在 $v\ge1$ 时将游走分成两个独立的半段，至少一段位移达 $r/2$，另一段用 Fourier 给的核上界 $C v^{-3/2}$。半段位移的六阶矩至多 $C v^3$，遂得 $C v^{-3/2}\min(1,v^3/r^6)$。$v<1$ 时跳数的 Poisson 尾给 $C v r^{-5}$。

写 $W(i)=\sum_z j(z)|a(i+z)-a(i)|^2$。在 $|z|\le t/2$ 用 $C_f(h_t/h_R)\min(1,|z|/R)$ 上盖差分并使用首个跳率界。更远的跳若 $|i+z|>2t$，仍用 $C_f h_t/h_R$ 和跳尾 $C/u_t$。余下的远跳对 $a(i+z)^2$ 用逐点跳率以及 $\sum_{|l|\le2t}a(l)^2\le C_f R^3(t/R)^{1/2}$，对 $a(i)^2$ 仍用跳尾。所需固定幂余量由 $h_t/h_R\le C_\epsilon(R/t)^{3/2-\epsilon}$、$u_t/u_R\le C_\epsilon(t/R)^{3/2+\epsilon}$ 给出。因而
$$
 W(i)\le\frac{C_f}{u_t}(R/t)^{1/2},\qquad
                 \sup_y\sum_i C_*(y,i)W(i)\le C_f .
$$
后一式在以窗为心的每张 $t$ 壳用 $\sup_y\sum_{|i|\le 2t}C_*(y,i)\le C u_t$；近设行和由两点包络、远设行和由体积乘远距上盖支付。核 $\sqrt W C_*\sqrt W$ 以 $\sqrt W$ 作 Schur 检验，得 $\sum_i W(i)b(i)^2\le C_f\mathcal E_*(b)$，先用于有限支撑，再由能量闭包延拓。对乘积作差分遂有 $\mathcal E_*(a b)\le C_f\mathcal E_*(b)$。对实际 $P$ 取其全格平衡势 $b=C_*e_P$，以 $\sqrt{h_R}a b$ 延拓 $P$ 上的原磁势。其能量至多为 $C_f h_R\operatorname{cap}_*(P)$。若平衡势不平方可和，可以从杀出有限大盒的平衡势逼近，或直接在瞬时过程的延拓能量空间使用。对 $G_P\succeq c (C_*)_P$ 取逆即得 (7)。故对半径 $L R$ 中的孔，常数关于 $L$ 的幂指数为零。

## 同一完整体量带的近远站重标

取 $s=\log(2+R)$、$\ell=\log(2+s)$，以及一个固定 $A>1$。以下一致于 $s^{-A}\le w\le1\le b\le s^A$。给原盒 $Y=\sum_{Q_R}\sigma_i$ 记 $V=G(Y,Y)$、$F_x=G(x,Y)$。按 $F_x/V$ 抽根站，再按删簇方差损除以 $F_x^2$ 取权，记为 $\nu_R$。原方差对非负加权窗的逐点删损非负，故可在 (7) 用盖住盒指标的平滑平台，得到 $\Delta_C G(Y,Y)/V\le C h_R\operatorname{cap}_*(C)$。对每个候选锚都有 $V h_R/F_x^2\asymp1$。同一普通整根只需作一次体量加权，得到
$$
 \nu_R(M\ge w u_R)\le \frac{C}{b}
          + C_A J_R\left[\frac{[1+\log(b/w)]\ell}{B_R}
                         +\frac{\ell}{s}\right].                      \tag{8}
$$

具体地，(6) 在簇事件上再乘 $M$ 仍可平移重标，故 $E[\mathbf1_{E_R}\operatorname{cap}_*(C)]=E[\mathbf1_{E_R}M e_C(0)]$ 和 $E[\mathbf1_{E_R}M e_C(0)U_C(0)]=E[M\mathbf1_{E_R}]$。原格的体量尾给 $P(M\ge z u_R)\le C_A h_R/z$ 于 $s^{-A}\le z\le s^A$，于是 $E[M\mathbf1_{E_R}]\le C_A J_R[1+\log(b/w)]$。后一个重标恒等式在 $U_C(0)\ge c_2 B_R/\ell$ 上支付 (8) 的第一笔平衡荷。

在低势区，直接把 $\mathbf1_{E_R}M$ 展为对整簇各站 $y$ 的求和。对 $\epsilon=s^{-D}$，近端部分至多 $[P(M\ge w u_R)E|C\cap Q_{\epsilon R}|^2]^{1/2}\le C_A J_R w^{-1/2}\epsilon^{3/4}$。远端部分至多 $b u_R P(\operatorname{rad}C\ge R/\epsilon)\le C b J_R\epsilon^{3/2}$。取固定 $D=4(A+1)$，两尾在全部所用质量带上都至多 $C_A J_R/s^2$。对中段各 $y$ 仅用同簇率 $G(0,y)^2$ 和均匀低尾 (4)，其和至多 $C_A J_R\ell/s$。这里 $y$ 遍历一次，故即使体量带跨 $O_A(\ell)$ 张倍程，也只付一次中段磁壳费用。低势站再用 $e_C(0)\le 1/C_*(0,0)$，即可估计整枚普通簇的平均容量。超过 $b u_R$ 的尾直接用 $\Delta_C G(Y,Y)\le V$ 与普通尾 $C_A h_R/b$，这就得到 (8)。对固定 $A$ 隐含常数可依 $A$，(3)–(4) 的端距允许 $K_0=D$。

例如在 (8) 取 $b=1/w=s^A$，右侧为 $O_A(s^{-A}+J_R[\ell^2/B_R+\ell/s])$。由 $d_R^\square\le Cw+C\sqrt{\nu_R(M\ge wu_R)}$，$0\le\alpha<1/2$ 的整个包络迫使 $d_R^\square\to0$。先对每个固定测试盒取原自由热力学极限，再送 $R\to\infty$。盒指标占优、负四阶逐点非负以及同尺度方差可比，把这项结论送给全部固定光滑磁窗和磁化场标度子列的高斯性。[原根体量与原四点的双向式 (8)](ordinary-vacuum-mass-spectrum.md#原格自身的双侧体量界与方差损选根) · [从盒窗到场极限](critical-vacuum-root-radius.md#在原格只留半径)

在缓慢逼近 $\sqrt{\log R}$ 的振幅上，可先去掉普通几何例外，避免 $\ell/s$ 中的 $\ell$。具体如 $q(r)\asymp r^{-3/2}\sqrt{\log(2+r)}/[\log\log(10+r)]^\delta$，任意固定 $\delta>0$。对每个固定 $w,b$，去掉 $\operatorname{diam} C>LR$ 的报告，再去掉有某枚半宽 $\eta R$ 盒含至少 $M/2$ 个簇站的报告。前者的普通率为 $O(h_R L^{-3/2})$，后者至多 $2P(M\ge wu_R,\,|C\cap Q_{2\eta R}(0)|\ge wu_R/2)\le C_w h_R\eta^{3/2}$，均按先固定 $L,\eta$ 再送 $R$ 的上极限理解。第二项因若有此密盒，至少半簇的根站都使相应双宽盒包含密盒的所有簇站；平移换根后用原三访。对 $\nu_R$，坏率上盖分别除以 $c h_R$。所余簇的每一个站都有至少 $M/2$ 个伙伴落在 $\eta R\le|y-z|_\infty\le 2LR$。因此在这项锚无关的筛选上执行同一带质量的重标：低势站的伙伴和至多付 $C_{\eta,L} J_R/s$，高势部分仍至多付 $C_{w,b}J_R\ell/B_R$。这些两点只需在 $[R^a,R^{a'}]$ 有 $J_t\asymp J_R$、$B_R\asymp J_R\log R$ 及上述固定小幂余量；所举对数修正满足。原体量尾在固定 $b,w$ 上仍给 $P(M>b u_R)\lesssim h_R/b$ 和 $P(M>w u_R)\lesssim h_R/w$，在六面及三访界取 $u_t\asymp b u_R$ 或 $w u_R$ 即可，$\log t/\log R\to1$。由于 $J_R/s\to0$，先固定 $w,b,\eta,L$ 送 $R\to\infty$，再送 $L,b\to\infty$、$\eta\downarrow0$，得到每个固定 $w$ 的 $\nu_R(M\ge wu_R)\to0$，最后令 $w\downarrow0$ 得 $d_R^\square\to0$。

若 $\alpha\ge1/2$ 且保持最初的纯对数幂包络，(4) 的 $C/s$ 低尾尚不能给 $o(1/J_R)$。单靠本文的二访和 Markov 容量，一般也未得到 $O(J_R/B_R)$。
