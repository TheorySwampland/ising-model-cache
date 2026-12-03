# 一张自由磁骨架与一份折叠真空的面通量

在三维最近邻零场临界 Ising 取 $v=\tanh\beta_c$、$q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$。下面的比较把中面两簇接触的一个正贡献，交给一个自由立方的真实磁骨架避开独立真空附面分量的概率。自由立方提供的正磁通量已有临界锐性定理。在未决的 $p_*\ge6/5$ 分支，真空碰到根附近一块近乎 $\sqrt n$ 的球所花概率，已比需要的 $n^{-1/5}$ 小一个幂。靠面的确定性窄管亦可全程保有固定生存率。

## 临界锐性留下的磁腿

令 $S_n=[-n,n]^3\cap\mathbb Z^3$ 取自由边界，$F_n=\{(n,k):|k|_\infty\le n\}$ 为一个完整外面。记 $g_x=\langle\sigma_0\sigma_x\rangle_{S_n}$、$Z_n=\sum_{x\in F_n}g_x$。取 $x$ 的律 $g_x/Z_n$，再按原 $0x$ 电流抽一条依固定有向键序的骨架 $\gamma$。独立地，在关于位面 $y_1=n+1$ 对称的外图抽一份无源整数电流。将两侧折叠，记所有连到镜面的近侧点为 $B$，令 $H=\{y_1<n+1\}$。可先在任一包含 $S_n$ 及其镜像的大对称自由盒完成。固定 $n$ 时，以下隔离事件都可取外盒无穷耗尽的任一子列局部极限。

在原无限格二点上有
$$
 \begin{split}
 Z_n&\ge (6v)^{-1},\\
 c\,Z_n\,\mathbb P(\gamma\cap B=\varnothing)
 &\le n q(\lfloor n/2\rfloor),\qquad n\ge2.                         \tag{1}
 \end{split}
$$
因此只要有任意无界半径和某个 $\alpha<1/5$ 使这次独立避让概率至少为 $c_\alpha n^{-\alpha}$，便有 $p_*=\liminf[-\log q(r)]/\log r\le1+\alpha<6/5$，从而得到非高斯子列。也可保留 (1) 中未经放松的 $Z_n$。这些半径无需满足磁化率增长记录条件。[轴向指数的条件定理](../../critical-3d-ising-lorentzian/work/strict-record-volume-bound.md)

第一式是临界 $\sum_{a\in S,b\notin S,\ a\sim b}v G_S(0,a)\ge1$ 加立方对称，棱角按真实外向键重数计入。固定 $B$，表示 $G_{S_n\setminus B}(0,x)$ 的随机线中，单条保留骨架的权至少为它在 $S_n$ 中的原权；若任一端被删，左侧取零。故
$$
 \sum_{x\in F_n}\mathbb E\,G_{S_n\setminus B}(0,x)
          \ge Z_n\,\mathbb P(\gamma\cap B=\varnothing).
$$
Duminil-Copin–Panis 的折叠换源与附面分量的完整披露给
$$
 \mathbb P(y\in B)=q(2d(y)),\qquad
 \mathbb E\,G_{H\setminus B}(0,(n,k))=G(n,k)-G(n+2,k),
 \qquad d(y)=n+1-y_1.                                                \tag{2}
$$
有限外图时第一式取同图的镜像二点，上盖于所列全格值。先由 GKS 扩大 $S_n\setminus B$ 至近侧余图，再耗尽。原磁转移的谱测度给 $|G(n,k)-G(n+2,k)|\le Cq(\lfloor n/2\rfloor)/n$，因为每项的时间乘子为 $e^{-nE}(1-e^{-2E})$，横向相位的模为一，去掉横相位即得轴核。整个立方面有 $(2n+1)^2$ 枚端，求和便得 (1)。[Duminil-Copin–Tassion，临界锐性及骨架性质 P1、P3](https://arxiv.org/pdf/1502.03050) · [Duminil-Copin–Panis，引理 2.3、式 (2.13) 及 (2.19)–(2.22)](https://arxiv.org/html/2404.05700v2#S2.SS2) · [同一折叠真空的两点披露](../../critical-3d-ising-lorentzian/work/folded-vacuum-dirichlet.md)

## 窗口内部的全尺度下界

令 $F_n^0=\{(n,k): |k|_\infty\le\lfloor n/2\rfloor\}$，用上标 $0$ 表示只在此窗选择磁端点，归一为 $Z_n^0$。前稿 [式 (13) 的有向桥流及式 (15) 的全正接触数](ym-kinetic-transfer.md#经过中面窗口的有向桥流) 满足
$$
          \Phi_n\ge c_{\beta_c} Z_n^0
               \mathbb P^0(\gamma\cap B=\varnothing),\qquad
                    Z_n^0\ge c Z_n                                      \tag{3}
$$
于全部 $n\ge2$。这将位面披露与实际键面的奇偶 FK 接触接在同一个中心窗。

首先，自由立方的 $g_{(n,k)}$ 随任一 $|k_i|$ 增大而不增。将相邻的两个横向格点关于它们的中间键面反射，取靠近原点的半边作代表。有限立方的远侧有足够的近侧镜像，额外未配对自旋均在近侧。对成对自旋用和、差符号，条件于哪类活跃。配对片内部给两个域各自的铁磁键，穿镜面键只读类型，未配对片与邻接代表点的活跃符号也用正耦合相接。故给定类型后，近侧根与目标镜差的二点非负。由切向符号对称及逐坐标求和，中心半宽方窗承担整个 $Z_n$ 的固定比例。这个窗内还有 $G(n,k)\ge q(n+|k|_1)\ge q(2n+1)$。

其次，固定键面 $n+1/2$。写 $\delta_n(k)=G(n,k)-G(n+1,k)$，则 $\delta_n(k)/2$ 是折叠异号 FK 图内 $0\leftrightarrow x$ 的无条件概率；$\delta_{n+1}(k)/2$ 是**同一键面**中将根移到 $-e_1$ 后的概率。在该图中相邻根的接通率相差至多常数倍。确实，若 $-e_1$ 连 $x$ 而 $0$ 为同号类型，先关掉 $0$ 的同号 FK 键，再改为异号类型并开 $0,-e_1$；原异号路径仍在。若 $0$ 已是异号但不在该簇，仅须开这条键。类型与各域 FK 的联合权中只改有界多条键、点，簇数改变及映射重数由格度统一控制，各种允许改动的权比均有仅依赖 $\beta_c$ 的正下盖。因此 $\delta_{n+1}(k)\le C_{\beta_c}\delta_n(k)$，进而 $G(n,k)-G(n+2,k)\le C'_{\beta_c}\delta_n(k)$。键面公式的每项是 $\delta_n(k)[G(n,k)+G(n+1,k)]/[(v^{-1}-v)q(2n+1)]$，任何 $k$ 均非负。只保留中心窗，代 (2) 和骨架比较便有 (3)。

## 已能支付的穿孔损失

对深度在 $[h,2h]$ 的球心 $y$、$1\le r\le h/8$，有
$$
          \mathbb P\{B\cap (y+[-r,r]^3)\ne\varnothing\}
                   \le C r^2 q(\lfloor c h\rfloor).                  \tag{4}
$$
若球内有孔点，它在同一折叠真空内沿一条连到镜面的真实路走出两倍球，至少经过 $r$ 枚不同格点。用 (2) 对两倍球的孔点总数取均值即得。在任何预先指定的关于镜面对称的删键图中，此证明仍成立，右边由 GKS 统一采用全格的 $q$。

例如在 $p_*\ge6/5$ 分支，对固定 $0<\epsilon<1/2$，取 $\ell=\lfloor n^{1/2-\epsilon}\rfloor$。则
$$
       \mathbb P(B\cap[-\ell,\ell]^3\ne\varnothing)
                    \le C_\epsilon n^{-1/5-\epsilon}.                \tag{5}
$$
用 $q(cn)\le C_\epsilon n^{-6/5+\epsilon}$ 代 (4)。因此在 (1) 的**归一概率**中，可先让 $\gamma$ 在这个根球内随意运动，舍弃的生存率至多为 (5)。若在根球以外证明避让概率至少为 $c n^{-\alpha}$、$\alpha<1/5$，总概率仍付得起同一幂。

靠面处也有固定生存率。取一条从深度一入内的确定射线，每跨一个深度的横向位移至多常数。给它在深度 $j$ 的截面加宽到半径 $C(1+j)^a$，得到管 $T$。若 $0\le a<p_*-1$，则
$$
                      \inf_n\mathbb P(B\cap T=\varnothing)>0.       \tag{6}
$$
管可在根深度截断，常数依赖 $a$、宽度、斜率界和原模型。在深度从 $h$ 到 $2h$ 的倍径块，用至多 $Ch/r$ 枚半径 $r\asymp h^a$ 的球覆盖整管。由 (4)，该块发生触孔的概率至多 $C h^{1+a}q(ch)$。二幂向远端求和可取成小于 $1/2$。对靠面的有限起始管段，将所有入射键及其镜像原键的电流强制为零。涉及至多固定的 $M$ 条原键，真空中发生概率至少为 $e^{-\beta_c M}$，由删键前后无源配分和之比得到。条件律正是删去这些键后的无源电流；尾端每个上盖仍由 (4) 的删键版本支付。因此 (6) 的正概率统一于管的长度和它的横向位置。特别在 $p_*\ge6/5$ 中，任意 $a<1/5$ 均可选。

更一般地，在一个给定的磁骨架形状上，若深度 $\le J$ 的访问点数为 $M_0$，并且剩余骨架可用深度 $h_i$、半径 $1\le r_i\le h_i/8$ 的球覆盖，则
$$
 \mathbb P(B\cap\gamma=\varnothing\mid\gamma)
    \ge e^{-12\beta_c M_0}
         \left[1-C\sum_i r_i^2 q(\lfloor c h_i\rfloor)\right]_+.     \tag{7}
$$
该式可先隔离前 $M_0$ 个浅点的全部镜像星，再在删键图上用 (4)。球盖可以依赖 $\gamma$，两种随机物独立。也可预先给出宽管的确定形状，让 $\gamma$ 在其中选择任意支路。式 (7) 给出了一个可直接对**真实磁骨架律**估计的充分事件。管内单条几何路的存活并不定价磁化；在原有限温度下，一根长度 $n$ 的确定直链单独只给 $v^n$ 量级的磁腿。尚缺的下界是原自由磁骨架在可存活形状上的总权，或它在 (1) 中的直接避让概率。

还有一项直接改良逐点并集的原模型系数。对互异近侧点 $u,w$，记 $g=G(u,w),k=G(u,\theta w),D=g-k$，$p_i=G(i,\theta i)$。则
$$
 kD\ \le\ \operatorname{Cov}({\bf1}_{u\in B},{\bf1}_{w\in B})
                    \ \le\ 2gk .                                     \tag{7a}
$$
这里亦可逐张有限对称图计算。由两点披露，此协方差等于
$\operatorname{Cov}(\sigma_u\sigma_{\theta u},\sigma_w\sigma_{\theta w})-\mathbb E G_{H\setminus B}(u,w)^2$。前项为 $g^2+k^2$ 减去正的四点缺口，以交叉两腿换源，该缺口至多 $2k^2$。后一项由 $0\le G_{H\setminus B}(u,w)\le g$ 及其均值 $D$ 上盖于 $gD$，即得左式。右式来自四点缺口非负及均方下盖 $D^2$。当 $u,w$ 相邻，深度趋于无穷时，两点披露给 $k/p_w\to1$，$D\to q(1)$。确实 $k$ 在轴读数 $q(2d(w)+1)$ 和 $q(2d(w)-1)$ 之间；轴向转移谱给 $q(m+1)/q(m)\to1$，因临界磁化率发散使谱能量下端为零。于是一条确定路径从 $u$ 首次进入 $w$ 处孔集的概率上盖可用
$$
 \mathbb P(w\in B,\ u\notin B)
 \le (1-p_u)p_w-kD\le(1-q(1)+o(1))p_w .
$$
沿路径只需对第一次入孔计数，从而逐步并集在深处的系数严格小于一。这个两点估计未给出在任意长的不入孔历史下的进入概率。

## 披露未附面分量后逐段相乘

处理整段不入孔历史时，可以披露比这些指示量更多的真实几何。给任意确定近侧有限点集 $K$，在 $K\cap B=\varnothing$ 上揭示碰到 $K$ 的**全部**折叠分量及其中原电流。它们和镜像组成的顶点集 $U$ 与镜面分离，原图从 $U$ 到外面的全部键电流均为零。给定这种完整记录，余图正是 $\Lambda\setminus U$ 上的无源整数电流。因而任一新点 $y$ 的条件附面率为零，或等于删点图上的 $G_{\Lambda\setminus U}(y,\theta y)$。GKS 给
$$
 \mathbb P(y\in B\mid K\cap B=\varnothing)
   \le G_{\Lambda\setminus(K\cup\theta K)}(y,\theta y)
   \le q(2d(y)).                                                       \tag{9}
$$
这一步先在有限对称外图实施，剩余边权在揭示后严格因子化。实际附面率中已被揭示并摘出的点记零。固定 $K$ 后取局部极限，末端的全格上盖保持。这里可依次选取任意预定的点或球，无需为整数电流的所有递增事件假设正关联。

在一条给定的独立路径 $\gamma$ 上每个不同格点只标记一次。置 $\ell(j)=-\log[1-q(2j)]$，由相邻自旋有限能量 $q(2)<1$，且 $\ell(j)\sim q(2j)$ 于远处。式 (9) 的条件乘积及 Jensen 给可在一阶矩上使用的下盖
$$
 \begin{split}
 \mathbb P(B\cap\gamma=\varnothing\mid\gamma)
      &\ge\exp[-T(\gamma)],\qquad
 T(\gamma)=\sum_{y\in {\rm range}\,\gamma}\ell(d(y)),\\
 n q(\lfloor n/2\rfloor)
      &\ge c Z_n\exp[-\mathbb E_\gamma T(\gamma)] .                  \tag{10}
 \end{split}
$$
所以只要 $\liminf_{n\to\infty}[\mathbb E_\gamma T-\log Z_n]/\log n<1/5$，即可闭合子列指数条件。也可保留 $\mathbb E_\gamma e^{-T}$，让分布中的低费用路径单独贡献。与 (7) 比，累计费用现在允许达到对数级。对球盖也可逐次揭示前球遇到的一切未附面分量，每个足够深的球于是支付因子 $1-Cr_i^2q(\lfloor c h_i\rfloor)$，只需要每个因子各自为正。

甚至可以明确折扣深处相邻两个新标记的概率费用。条件于更早的完全披露，若 $u,w$ 均未移除且相邻，余图中的 $g'\ge v$，$k'\ge v p'_w$，而 $k'\le q(2d(w)-1)\le v/2$ 于充分深处。把 (7a) 用在这张对称余图上得
$$
 \mathbb P(B\cap\{u,w\}\ne\varnothing\mid \text{此前皆避开})
              \le p_u+(1-v^2/2)p_w .
$$
若一端已移除，只有另一端能进孔；在 $w$ 仍保留而 $u$ 已移除的情形，用 $p_w\le [1+o(1)]p_u$ 即得同一上盖。相邻深度比的极限来自上面的轴谱。这样可以先在路径上选择点不交的深处近邻对再作条件乘积，每个被配对的第二点都取得一个严格小于一的原模型系数。

为把面旁来回运动的费用隔出，还可对任意 $1\le L<n/2$ 先在 $S_{n-L}$ 按其自身的尖锐面通量选磁端 $y=(n-L,k)$，再沿法向直链延至 $x=(n,k)$。将 $S_{n-L}$ 与该链的并置于余图，下盖只用这张真实子图。链上每步热磁传递恰为 $v$。在所有不同点上使用 (9)，链段避孔费用至多 $\sum_{j=1}^{L}\ell(j)$；内骨架各点的深度改以原面 $y_1=n+1$ 计算。若 $p_*>1$，这一链段的**全部**孔费有统一上界。设 $T_{n,L}$ 仅为内立方原磁骨架在这一深度下的总费用，则
$$
 n q(\lfloor n/2\rfloor)\ge c\,Z_{n-L}\,v^L
                   \exp[-\mathbb E T_{n,L}] .                       \tag{11}
$$
可取 $L=\lfloor b\log n\rfloor$，用 $b\log(1/v)$ 的指定幂换掉最靠面的整段，且 $Z_{n-L}$ 的正常数仍由已发表的临界锐性支付。此时真内骨架只在 $d\ge L+1$ 处计费。

该费用有一项仅用一张有限自由立方两点函数的正上盖。记 $s_n(a)=\sum_{x\in F_n}G_{S_n}(a,x)$。在第一次访问 $a$ 处切开磁骨架，后段在已经删去已查边的真实图上传播，由 GKS 上盖于原图的 $G_{S_n}(a,x)$，所有可行前缀的权和至多为 $G_{S_n}(0,a)$。故
$$
          \mathbb E_\gamma T\le \frac1{Z_n}
            \sum_{a\in S_n}\ell(d(a))G_{S_n}(0,a)s_n(a).             \tag{12}
$$
用 (11) 时可将内立方和面同时改为 $n-L$，$\ell$ 中仍保留原面的深度。这是一项可直接尝试估计的表面至体磁响应；对它粗放地以无限格二点取代两条自由磁腿会留下正幂。

相反方向还能无条件约束一整族真实路径。在 $p_*\ge6/5$ 分支，对任何固定 $0\le t<p_*-1$，
$$
   \mathbb P_\gamma\{T(\gamma)\le t\log n\}
        \le C_\epsilon Z_n^{-1}n^{-(p_*-1-t)+\epsilon}
                 \qquad(\epsilon>0).                                \tag{13}
$$
这是 (1)、(10) 保留 $\mathbb E_\gamma e^{-T}$ 后对事件下盖所得。在 (6) 的统一斜率、宽度条件下，即使允许从所有这样的管中根据骨架本身选取一条，只要管能包含整条骨架，它的条件避让率就有共同正常数。故这类自由磁骨架的**总概率**仍至多为 $C_\epsilon Z_n^{-1}n^{-(p_*-1)+\epsilon}$。这解释了只证明确定管内存在几何通路，距离所需的真实磁权还差多少。

## 已有幅度突破常数

固定 $0<\eta<2^{3/2}-1$。还可把前稿 (16) 的端点系数提高至
$$
 \limsup_{\substack{R\to\infty\\
              \chi_{2R}\ge(1+\eta)\chi_R}}
           \sqrt{n_R}\,\Phi_{n_R}=\infty,\qquad n_R=\lfloor R/10\rfloor ,
                                                                        \tag{8}
$$
其中 $R$ 取二幂。若 $p_*<3/2$，(16) 已给更强的正幂增益。若 $p_*=3/2$，旧单元利用原磁厚壳证明 $\sup_r r^{3/2}q(r)=\infty$，因而 $\chi_S/S^{3/2}$ 在二幂上亦无界。取该比值的前缀最高记录趋于无穷，$R=S/2$ 满足 $\chi_S/\chi_R\ge2^{3/2}$ 且 $\chi_R/R^{3/2}\to\infty$，后者用固定二倍率上界。在这些记录上 $n_R^{3/2}q(n_R)\asymp\chi_R/R^{3/2}$，前稿 (14) 给 (8)。已知幂区间仍容许无界的缓变系数。式 (1)、(3)、(5)–(7) 指定了可以在原格上取得固定幂增益的独立试验及其中已可去掉的部分。[端点厚壳与轴向无界幅度](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)
