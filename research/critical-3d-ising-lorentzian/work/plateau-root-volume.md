# 易感率的长平台迫使单根真实磁分量出现快出球

取精确临界、零场、三维最近邻 Ising 无限自由态，记 $G(x)=\langle\sigma_0\sigma_x\rangle$、$q(s)=G(se_1)$、$\chi_s=\sum_{Q_s}G$，其中 $Q_s=[-s,s]^3\cap\mathbb Z^3$。假定 $p_*>1$。取一份从 $0$ 出发的有源 IIC，加一份独立的原无源电流，$K$ 是二者并图的含根分量。令
$$
        N_r=|K\cap Q_r|,\qquad D(s)=\chi_{4s}-\chi_{\lfloor s/2\rfloor}.
$$
对所有整数 $r\ge2$、$s\ge C r\log(2+r)$，有
$$
        D(s)\,E\frac1{N_r}\ \ge\ c\,\frac{s}{r\log(2+r)} .          \tag{1}
$$
这比较同一模型在两个可相距正幂的尺度上的原量。远尺度只用一个固定倍率环的易感率增量，近尺度测一份有源加真空的根分量。原一访给 $EN_r=\chi_r$。[原 IIC 与固定近点的局部识别](current-ergodic-intersection.md#去掉骨架后的有限分量) · [Panis 的临界有源电流](https://arxiv.org/html/2406.15243v2#S3.SS1)

尤其设某序列 $r\to\infty$、$s\ge r^{1+\eta}$，其中 $\eta>0$ 固定，且 $\chi_{4s}/\chi_r=r^{o(1)}$。则
$$
 E\frac{\chi_r}{N_r}\ge r^{\eta-o(1)},\qquad
 E\left(\frac{\chi_r}{N_r}\right)^a
       \ge r^{\,\eta-(2-p_*)(1-a)-o(1)}
       \quad (0<a<1).                                                \tag{2}
$$
对 $a$ 充分接近一，第二式亦为发散的正幂。给定以 $[R^\alpha,R^\beta]$ 表示的真平台，可取 $r=\lceil R^\alpha\rceil$、$s=\lfloor R^\beta/4\rfloor$，以及任一 $\eta<\beta/\alpha-1$。此处只要求 $\log(\chi_{\lfloor R^\beta\rfloor}/\chi_{\lceil R^\alpha\rceil})=o(\log R)$。

## 沿一条连通路分配局部逆体积

对任一到达 $Q_{3s}$ 外的含根连通格点集 $T$，记 $n_r(z,T)=|T\cap(z+Q_r)|$。确定性地有
$$
 \sum_{z\in T\cap(Q_{4s}\setminus Q_{\lfloor s/2\rfloor})}
                 \frac1{n_r(z,T)}\ \ge\ c\,\frac{s}{r\log(2+r)}.   \tag{3}
$$
取 $L=\lceil C_0\log(2+r)\rceil$，使 $2^{L-1}>(2Lr+1)^3$。沿一条由 $0$ 到 $Q_{3s}$ 外的路，在 $[s,2s]$ 中每隔 $3Lr$ 个整数半径取一个首次抵达点 $x$。这些点的 $Lr$ 盒两两不交，都包含于所写的环中，可取至少 $c s/(Lr)$ 个。对每个 $x$ 都有 $1\le k<L$ 满足 $|T\cap(x+Q_{(k+1)r})|\le2|T\cap(x+Q_{kr})|$。否则从 $x$ 起逐步倍增将超出 $Lr$ 盒的全部格点数。对 $z\in T\cap(x+Q_{kr})$，其 $r$ 盒含于上述较大盒，故这些 $z$ 给 (3) 的和至少贡献 $1/2$。所选点可在见到整张图后确定。

## 在真实访问点改变根

先固定 $r,s$ 和距 $Q_{4s}$ 充分远的一枚真实远端 $d$，在含这些点的有限自由图 $H$ 中取 $0d+\varnothing$ 的根分量 $K_d$。有 $d\notin Q_{3s}$ 时，(3) 逐记录适用。在 $z\in K_d$ 的条件下沿到 $z$ 的路径换色，含根的总图有独立两份 $z0,zd$ 有源电流之和的同一律。条件事件的概率恰为
$$
                         \lambda_z=\frac{G_H(0,z)G_H(z,d)}
                                                    {G_H(0,d)}.
$$
在 $zd+\varnothing$ 的总图中给定一枚确定靶 $B\subset z+Q_r$。把真空换成 $z0$ 源，根分量避开 $B$ 的概率只会下降。具体地，在原真空配对的总图中揭示接触 $B$ 的全部分量 $C_B$。带 $\mathbf1_{\{C_B\cap\{z,d\}=\varnothing\}}$ 的揭示权在换源以后还要乘 $G_{H-C_B}(z,0)/G_H(z,0)\le1$，删掉的端点作零延拓。现在以概率 $1-e^{-t}$ 独立选取 $z+Q_r$ 中每个格点加入 $B$。对 $B$ 平均，再从 $t=0$ 积到无穷，得到
$$
 E_{0d,0}\!\left[\frac{\mathbf1_{\{z\in K_d\}}}{n_r(z,K_d)}\right]
       \le \lambda_z\,E_{zd,0}\frac1{n_r(z,K_{zd})}.               \tag{4}
$$
左式在 $z\notin K_d$ 置零。右式的 $K_{zd}$ 是普通 $zd+\varnothing$ 分量。这一步按一个指定访问点换源，保留了真实的逆体积，并未用均值的倒数替代它。[原图揭示和加源比较，附录 A.1](https://arxiv.org/html/1912.07973v4#A1.SS1)

在 (3) 求期望并对 (4) 的有限环求和。先在 $r,s,d$ 固定时耗尽有限自由图，再以 $r,s$ 固定令 $|d|\to\infty$。固定平移的远端二点比趋一，故 $\lambda_z\to G(z)$。在每个固定 $z+Q_r$，普通 $zd+\varnothing$ 含根分量的成员指示收敛到有源 IIC 加真空的成员指示。确实，$|x|q(|x|)\to0$ 时，去掉真实无限骨架后的分量均有限；属于含根分量与属于另一个有限分量分别有有限的通路与闭边界见证。由于 $r$ 固定，逆体积有界并有同一局部极限。平移回原点即得 (1)。[原骨架及删后两色图的局部收敛](current-ergodic-intersection.md#去掉骨架后的有限分量)

## 在平台后第一枚恢复尺度保留有限远端

令 $S$ 为首个 $\chi_S\ge2\chi_{8s}$ 的二幂半径，写 $E=Q_S\setminus Q_{8s}$、$A=Q_{4s}\setminus Q_{\lfloor s/2\rfloor}$。$S$ 有限且 $S\le C s^2$，因为原 $q(t)\gtrsim t^{-2}$、MMS 及红外上界给 $ct\le\chi_t\le C t^2$。按正权 $G(0,z)G(z,d)$ 在 $z\in A,d\in E$ 抽取两个确切格点，再抽真正的 $zd+\varnothing$ 源分量 $K_{zd}$。有
$$
        E\frac1{|K_{zd}\cap(z+Q_r)|}
                  \ge \frac{c\,s}{r\log(2+r)D(s)} .                 \tag{4a}
$$
因此 (2)、(5) 对这组有限端点的实验同样成立。

确实，将出发点为 $0$ 的原 $0d+\varnothing$ 试验按 $G(0,d)$ 在 $E$ 上混合，每条真路都到达 $Q_{3s}$ 外。对 (3) 取均值，再用 (4)。原来的端点总权 $Z_0=\sum_{d\in E}G(0,d)\ge\chi_S/2$，而换根后的总权
$$
    Z_1=\sum_{z\in A,d\in E}G(0,z)G(z,d)
       \le D(s)\chi_{S+4s}\le C D(s)\chi_S .
$$
末次固定倍率比较只用 MMS 或滑动红外。两次试验的归一比给 (4a)。所有端点到各自根至少 $4s$，其 $r$ 盒质量同样至少 $r+1$。有限自由耗尽先在固定 $r,s,S$ 进行，此版本保留位于平台两端的原格点。

还可以直接使用尺度 $S$ 上两枚相同的固定宽体磁源。取一枚非负紧光滑形状，其格点概率权 $\pi_S$ 在 $Q_{3S}$ 至少为 $c S^{-3}$，全域至多为 $CS^{-3}$。按 $\pi_S(x)\pi_S(y)G(y-x)$ 的归一权取 $x,y$，再取 $xy+\varnothing$ 的根分量 $K_{xy}$。即便只保留长磁腿，仍有
$$
 E\!\left[\frac{\mathbf1_{\{|x-y|_\infty\ge4s\}}}
                    {|K_{xy}\cap(x+Q_r)|}\right]
       \ge \frac{c\,s}{r\log(2+r)D(s)} .                             \tag{4b}
$$
在 $Z_1$ 归一以前的证明中换元 $w=d-z$。固定 $w$ 后，所有准入 $z$ 的 $G(0,z)$ 权至多为 $D(s)$，局部逆体积的期望平移后只依赖 $w$。从而
$$
 \sum_{4s\le|w|_\infty\le2S}G(w)\,E_{0w,0}|K_{0w}\cap Q_r|^{-1}
           \ge \frac{c\chi_S s}{r\log(2+r)D(s)} .
$$
对这些 $w$，两份宽磁源的位移先验 $\sum_x\pi_S(x)\pi_S(x+w)\ge cS^{-3}$，其总磁权至多 $C\chi_S/S^3$，遂得 (4b)。这里短距端点可以保有很大的方差份额；下界已支撑在间距至少 $4s$ 的真正端点对上。

## 平台两端的定量下尾

置 $H_{r,s}=c s/[r\log(2+r)D(s)]$，常数取自 (1)。每条根簇都有到无穷远的最近邻通路，故 $N_r\ge r+1$。分解逆矩即给
$$
 \Pr\{N_r\le 2/H_{r,s}\}\ge (r+1)H_{r,s}/2.                       \tag{5}
$$
实根从盒心出发，在这批记录上抵达 $r$ 层时，整份根分量在该盒中的总质量都至多为 $2/H_{r,s}$。在 (2) 的平台，$2/(H_{r,s}\chi_r)\le r^{-\eta+o(1)}$。概率 (5) 自身仍可趋零。由于对每个 $p'<p_*$ 有 $G(x)\le C_{p'}(1+|x|)^{-p'}$，$\chi_r/r\le r^{2-p_*+o(1)}$。由 $\chi_r/N_r\le \chi_r/(r+1)$ 把一阶逆矩降到 $a$ 阶，就得 (2)。

因此要排除一段给定宽度的真平台，只需在它的内端证明某个足够接近一的固定阶数满足 $E(\chi_r/N_r)^a=r^{o(1)}$。同一份真实有源加真空 IIC 的负矩需要控制随 $r$ 缩短的质量窗口。按固定比例截断后的占据分布收敛仍允许 (5) 由稀有记录承担。由全部尺度的小 Binder 缺口推出这项负矩估计，目前仍缺一步。

## 普通体源的一项磁桥响应与正谱 Markov 桥

在 (4b) 的两枚实际宽体磁源上，令 $F(t)=E[\mathbf1_{\{|x-y|\ge4s\}}\exp(-t|K_{xy}\cap(x+Q_r)|/\chi_r)]$，距离仍取最大范数。对 (2) 的每一段平台，至少有一个确定强度满足
$$
 r^{\eta-o(1)}\le t\le C(\chi_r/r)\log(2+s),\qquad
                         tF(t)\ge r^{\eta-o(1)} .                   \tag{5a}
$$
确实，$\int_0^\infty F(t)\,dt$ 是 (4b) 左端乘 $\chi_r$。所留长腿从 $x$ 出了 $x+Q_r$，故其盒质量至少 $r+1$。取 $T=4(\chi_r/r)\log(2+s)$，$T$ 后的积分至多 $(\chi_r/r)e^{-Tr/\chi_r}=o(1)$，用到 $\chi_r\le Cr^2$。$[0,1]$ 也只花一。在 $[1,T]$ 按 $dt/t$ 对 $tF(t)$ 取上确界，至多损失 $C\log(2+s)$ 的因子。这里 $s\le r^{O(1)}$ 随平台成立，因为 $cs\le\chi_{4s}\le r^{o(1)}\chi_r\le C r^{2+o(1)}$。最后 $F(t)\le1$ 给强度的下界。对每个根即以速率 $t/\chi_r$ 在其 $r$ 盒内清除整份被钟击中的双真空分量。根盒可随已抽到的起点平移；有限图的磁腿避钟恒等式使 $F(t)$ 是实际穿孔磁二点与原体源二点的比值，并保留所写的长端限制。[原清除恒等式](current-occupation-limit.md)

三维正谱高斯参考场的从属 Brown 运动给出不同的统一界。令 $X$ 有 Fourier 指数 $\phi(|k|^2)$，$\phi$ 是非零 Bernstein 函数，过程可带常数杀死率。以 $C(dx)$ 记其全空间 Green 测度，并假设局部有限，$\chi_l^{\rm G}=C(Q_l)$。有限总跳率时允许 $C$ 在根处有原子。取上述固定宽体源的连续版本，按 Green 势取两端及整条桥；以 $\mathcal L_r$ 表过程在起点 $r$ 盒中的累计时间。对所有 $S\ge4s\ge4r>0$ 及 $t>0$ 有
$$
       t\,E^{\rm G}_{\pi_S,\pi_S}\!
           [\mathbf1_{\{|x-y|\ge4s\}}e^{-t\mathcal L_r/\chi_r^{\rm G}}]
                      \le C_\pi .                                  \tag{5b}
$$
常数与质量测度及三个尺度无关。各非零径向 Stieltjes 协方差的倒数为完全 Bernstein 函数，故 (5b) 包括本单元正谱极限的 Green 桥。若核只有接触质量，所测长端读数为零。[正谱及 Green 桥识别](current-occupation-limit.md)

记 $\tau_r$ 为 $X$ 首次离开根盒的时间，可将杀死计作出盒。把 $X$ 写成从属时钟 $T_u$ 下的 Brown 运动，时间规范取 Fourier 指数 $|k|^2$。在 $u$ 前出盒的概率由普通 Brown 在 $T_u$ 前的最大位移给出上盖。条件于时钟，Doob 平方不等式上盖它于 $C\min(T_u/r^2,1)$，杀死后取 $T_u=\infty$。由 $\min(v,1)\le C(1-e^{-v})$ 及从属的 Laplace 变换，
$$
  \Pr(\tau_r\le u)\le C u\phi(r^{-2}),\qquad
                     \chi_r^{\rm G}\phi(r^{-2})\le C .             \tag{5c}
$$
第二式在位置空间用 $Ce^{-|x|^2/(C r^2)}$ 上盖 $Q_r$ 的指示。到 Fourier 空间即积分 $C r^3 e^{-c r^2|k|^2}/\phi(|k|^2)$。当 $|k|\le r^{-1}$，凹性给 $\phi(|k|^2)\ge r^2|k|^2\phi(r^{-2})$；另一部分用单调性。三维中的 $|k|^{-2}$ 可积。由 (5c) 对出盒时间的分布积分，有 $E e^{-t\tau_r/\chi_r^{\rm G}}\le C/t$。

由于从属 Brown 转移核是径向非增密度与可能的根原子的和，任一平移的固定倍数 $S$ 盒内 Green 质量至多 $C\chi_S^{\rm G}$，可用有限个平移球覆盖，再用中心球的质量比较。故 $\sup_w(C\pi_S)(w)\le C\chi_S^{\rm G}/S^3$，而宽体归一 $C(\pi_S,\pi_S)\ge c\chi_S^{\rm G}/S^3$ 由固定正子盒给出。按时长对从 $x$ 出发的过程积分，凡终端距 $x$ 至少 $4s$ 者，先经过 $\tau_r$，此前的占据时间是 $\tau_r$。在该停时用强 Markov 性并丢掉后续非负势，余下全部终端势至多 $\sup C\pi_S$。与前述归一和出盒时间上盖合并即得 (5b)。

(5a) 与 (5b) 在普通外磁源上相差正幂。内根窗和探针强度随尺度变化；现有固定势下的高斯占据识别尚未给出对 (5a) 全部强度的误差界。

## 冷却整个物理环所得的均匀模型锐长度

写 $\beta(u)=\operatorname{arctanh}(e^{-u}\tanh\beta_c)$，用 $L(\beta)$ 表均匀最近邻 Ising 的锐长度，阈值取 $1/2$。所有充分大整数 $s$ 和所有 $0<u\le1$ 同时满足
$$
          \frac{s}{1+L(\beta(u))}
              \le C\big[u D(s)+\log(2+s)\big].                       \tag{6}
$$
在 $s/r\ge \log(2+s)$ 时，取 $u_{r,s}=s/[rD(s)]$ 即得 $L(\beta(u_{r,s}))\ge c r$，对充分大 $r$ 成立。真实跨环通路和下面的一访均值给 $D(s)\ge c s$，故 $u_{r,s}\le C/r$。在 (2) 的平台，该温差已经满足 $u_{r,s}\chi_r\ge r^{\eta-o(1)}$。

沿用 (4a) 的有限远端区域 $E$ 和 $Z_0=\sum_{d\in E}G(0,d)\ge\chi_S/2$。将 $d$ 按 $G(0,d)/Z_0$ 取样，原 $0d+\varnothing$ 的根分量 $K_d$ 一定穿过整枚 $A=Q_{4s}\setminus Q_{\lfloor s/2\rfloor}$。一访给
$$
       E|K_d\cap A|=\frac1{Z_0}
                \sum_{z\in A}G(0,z)\sum_{d\in E}G(z,d)
                        \le C D(s).
$$
只将两端都在 $A$ 的键的 $\tanh\beta_c$ 乘 $e^{-u}$，记所得无限自由二点为 $G_{\rm mix}$。若 $M_A$ 是原 $0d$ 有源奇边分量在环内的奇边数，真实逐记录比较给 $G(0,d)E_{0d}^{\rm odd}e^{-uM_A}\le G_{\rm mix}(0,d)$。降温将已取奇边的权乘上指数，余图无源配分函数与全图无源配分函数的比值在降温时增加。因为 $M_A\le3|K_d\cap A|$，Jensen 即给
$$
                    \frac1{Z_0}\sum_{d\in E}G_{\rm mix}(0,d)
                         \ge e^{-CuD(s)} .                           \tag{7}
$$
这些比较均可先在有限自由盒逐端实施，再在固定 $s,S,u$ 耗尽。[奇分量的原降温比较](visited-ball-mass.md#访问迫使冷区出现长连接)

在混合模型中对 $\partial Q_{2s}$ 的必要访问使用一次换源和并集上界，有 $G_{\rm mix}(0,d)\le\sum_{z\in\partial Q_{2s}}G_{\rm mix}(0,z)G_{\rm mix}(z,d)$。首因子至多为一。每个 $z+Q_{\lfloor s/8\rfloor}$ 的内部键均已降温。在这枚盒对 $z,d$ 作 Simon–Lieb 分解，每条出界键的内腿至多是均匀冷侧全格二点的 $C\exp[-c s/(1+L(\beta(u)))]$ 上界。边界键有 $O(s^2)$ 枚，另一端的临界外腿对 $d\in E$ 求和至多 $C\chi_S$。中面点亦有 $O(s^2)$ 枚，故 (7) 左侧至多为 $Cs^4\exp[-c s/(1+L(\beta(u)))]$。两边取对数，即得 (6)。若 $s$ 小于冷侧锐长度，所用指数上界也成立。[齐次锐长度和冷二点估计 (1.10)–(1.11)](https://arxiv.org/html/2404.05700v2#S1)

有限端的 (4a)、(4b)、(5a) 以及热学结论 (6) 只用原图换色、连通和通用二点界，因而也适用于其它 $p_*$ 分支。(2) 中涉及 IIC 成员指示的识别在正文保留 $p_*>1$。给出一个与 (6) 冲突的均匀冷侧锐长度上界，也足以排除相应的平台。
