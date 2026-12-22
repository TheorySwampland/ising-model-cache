# 双反射剪切的局部融合与共同环境下的两腿下界

取原临界最近邻三维 Ising 自由态。在两个垂直的半格坐标镜面之间，令 $p$ 为围住镜面交线的一个单位格面的四角轨道。用[双镜规范](reflection-shear.md)的四个角色 $a,b,c,d$，其中 $b$ 对第一面奇，$c$ 对第二面奇，$d$ 是双奇角色取负。取向为
$$
Q=\sigma_{--}\sigma_{++}-\sigma_{-+}\sigma_{+-}=-8b_pc_p=-8a_pd_p.
$$
正象限非负的相应奇偶磁窗写成 $F=\sum f_q b_q$、$G=\sum g_z c_z$，且 $f_q,g_z\ge0$，系数含原磁归一化。以下结论解释为什么一个外腿落到真面元时四点抵消只能损失固定比例，也把两个分离外腿的下界写成同一原律中的正量。

## 可带外磁插入的局部有限能量

把每个轨道的四个角色写成 $T_\ell=r_\ell s_\ell$，$r$ 是四个模长。单活轨道 $r=e_h$ 上只有一个独立公平符号，混合轨道 $r=(1/2,1/2,1/2,1/2)=r_*$ 上是四个乘积为正的均匀符号；各自用条件归一的计数测度。不同轨道间是非负强度 $J_{xy,\ell}$ 的同角色耦合，横越半格镜面的自轨道键为依 $r$ 的正权。条件于全部 $r$ 后，保留原 Gibbs 权，记符号期望为 $\langle\cdot\rangle_r$，原律的模长边际为 $\nu$。

固定完整轨道 $p$。若 $P$ 为角色单项式且在 $p$ 的总次数至多 $k$，则
$$
 c_{\beta,k}\langle P\rangle
       \le \langle \mathbf1_{r_p=r_*}P\rangle\le\langle P\rangle .       \tag{1}
$$
远处插入的个数、位置及正系数均不影响常数。允许在 $P$ 中取同一局部次数上限的非负线性组合。条件于 $r$ 时每个单项式期望都非负，故右界成立，即使 $P$ 本身有符号。

左界的证明保留 $r$ 以外的符号求和。对每个有效角色边写成
$$
 \cosh(J r_x r_y)\big(1+s_xs_y\tanh(Jr_xr_y)\big).
$$
由此每条角色边只取占或不占。符号积分的值是零或一，取一恰在各点总符号字符平凡时；计入 $P$ 的源字符。固定 $p$ 外所有模长，将 $p$ 从单活 $e_h$ 改成 $r_*$。原先非零的图在 $p$ 只可能有 $h$ 色，源和边总次数为偶；保持原占边图，新的四个角色奇偶都是偶，仍合法。各旧占边损失至多因子 $1/2$，因为 $\tanh(t/2)\ge\tfrac12\tanh t$。各双曲余弦比值有一致正下界，每点邻边数有界，$p$ 的源模长损失至多 $2^{-k}$。新添的颜色保留空边即可。$p$ 的局部参考模长权和穿镜自键因子同样有统一正比；四种旧单活类型只增加有限重数。逐图求和证明 (1)。这一结论也在固定 $p$ 外其余模长的条件下成立。

还可只比较符号条件期望。改变一个模长时，没有源的符号配分函数之比双向有界，因为删掉该点全部跨轨道耦合后它们相同，加回一个有界的局部能量只乘固定因子。故对 $p$ 外固定的 $\bar r$ 及局部次数 $k$ 同样有
$$
 \langle P\rangle_{(r_*,\bar r)}
      \ge c_{\beta,k}\langle P\rangle_{(e_h,\bar r)},\qquad
 \nu(r_p=r_*\mid\bar r)\ge c_\beta.                                  \tag{2}
$$

## 一个局部角磁腿给真实剪切的严格幅度

令 $G$ 为任一第二镜奇、第一镜偶且在正象限非负的原磁腿。单活时 $b_p^2c_p=0$，混合时 $b_p^2c_p=c_p/4$。从而原格恒有
$$
 c_\beta\langle c_pG\rangle
   \le -\langle Q b_pG\rangle
    =2\langle\mathbf1_{r_p=r_*}c_pG\rangle
   \le 2\langle c_pG\rangle .                                         \tag{3}
$$
同理可交换 $b,c$，或用 $a,d$ 表示同一个面元。对任意其他正角色单项式代替 $G$，只要它在 $p$ 处的次数有相同界，(3) 的证明与常数保持有效。

若 $G$ 与 $p$ 的轨道没有交点，(1) 在 $c_pG^{2k+1}$ 上的常数与 $k$ 无关。原律的反射奇偶性以及混合模式的 $b_p=\pm1/2$ 给实际两磁倾斜的闭式
$$
 -\langle Q e^{t b_p+sG}\rangle
       =4\sinh(t/2)\langle\mathbf1_{r_p=r_*}c_p\sinh(sG)\rangle .
$$
故对 $t,s>0$，右侧夹在 $4\sinh(t/2)\langle c_p\sinh(sG)\rangle$ 及其固定正倍数之间。固定 $s$ 时，后一传播量下界为 $s\langle c_pG\rangle$，上界是 $C_s U_R/R$：把根差分移到光滑远窗，在每个奇阶对一个磁窗求一阶平移导数并用配对上界；根先与一个窗相配付 $C U_R$，其余配对矩对固定 $s$ 的指数生成函数求和后有限。归一分母由零源磁矩包络及 $|b_p|\le1$ 双向统一控制。于是本节的非零 $U_R/R$ 等级也适用于固定的真正有限磁力。

更精确地，这是一个受控的原四点累积量抵消。四个不同角色的配对消失；故 $-\langle Q b_p G\rangle/8=\kappa_4(a_p,d_p,b_p,G)$。另一表示给出
$$
 \kappa_4(b_p,c_p,b_p,G)
   =\tfrac14\langle\mathbf1_{r_p=r_*}c_pG\rangle
        -\langle b_p^2\rangle\langle c_pG\rangle .
$$
不论第二个累积量与 Wick 项怎样抵消，原面元留下的一项至少是单腿传播的固定倍数。这里有一个局部腿，另一个磁窗可与面元有任意大的缓冲距离。

沿原二点位移测度含非零正 Yukawa 部分的磁矩子列，令 $U_R=\sqrt{\chi_R/R^3}$。取远离根、第一镜偶第二镜奇且在正扇区非负的光滑磁窗 $G=X_R(g)$，两镜间的面中心为 $u$。将根差分移到外窗给
$$
 \frac{R}{U_R}\langle c_pG\rangle
    \longrightarrow \tfrac12\partial_2(K*g)(u)>0 .
$$
这里两镜为坐标镜面，相邻格层距中心各半格；正性来自每个正 Yukawa 核在对应镜面的法向导数，接触原子无贡献。因此 (3) 的真实响应量级确为 $U_R/R$。保持远窗随中心共同平移，可在任意固定紧支锚窗中作非负三维平均。

这一量级还检验原磁场读数的局部接触稳定性。对上述逐锚的光滑远磁窗 $F_{u}$，再加 $\epsilon_R b_{p(u)}$，其中 $\epsilon_R=(R^2U_R)^{-1}\le R^{-1/2}$，因为 $\chi_R\ge1$。修改在一致范数趋零，保持所有有限个归一化磁矩和磁切线。对非负非零锚权 $h$，按格点面中心求和，
$$
 c_h\le -\sum_u h(u/R)\langle Q_u\,\epsilon_R b_{p(u)}G_u\rangle\le C_h .
$$
这是普通物理体积总和下的非消失原格接触。$F_u,G_u$ 原可取遥远且彼此分离；修改后的第一腿在面元上有真实格点支撑。因此该比较不提供两个严格缓冲的固定远窗的纯剪切幅度。

可让附加磁腿与面元之间有发散的格点间距。在正扇区中沿一条由完整轨道组成的最近邻路径，把 $b$ 色磁腿从 $p$ 移至 $q$。一步移动时，先由 (1) 强制这条边的两个轨道均为混合。固定其余模长及合法高温占边图，只翻转该边的 $b$ 色占据，将源 $b_v$ 改为 $b_{v'}$。两个端点的源和边总奇偶同时恢复，反向亦然。源模长相同，图权之比至少为 $\tanh(J_{vv',b}/4)$；立方格每条有效的该类邻边强度有固定正下界。取回原模长后，存在 $0<\rho_\beta<1$ 使
$$
   -\langle Q b_qG\rangle\ge
        c_\beta\rho_\beta^{d}\langle c_p G\rangle                          \tag{3a}
$$
对任意上述长 $d$ 的路径成立。沿镜线的第三坐标平移面元轨道 $d$ 步即可。在相反方向也有一步比较的上界，它给出的长距离代价同为指数。

取 $d_R\to\infty$、$d_R=o(\log R)$，且 $q$ 为如此平移后的轨道。用原律响应标定同一附加读出的强度为
$$
 \epsilon_{R,d}=\frac{\langle c_pG\rangle}
              {R^2 U_R[-\langle Q b_qG\rangle]} .
$$
式 (3a) 及正 Yukawa 窗保证分母非零、$\epsilon_{R,d}\le C\rho_\beta^{-d_R}R^{-1/2}\to0$。共同平移后，普通物理体积总和的改变量趋于
$\tfrac12\partial_2(K*g)(0)\int h>0$（取负号约定同上）。此时附加局部支撑与应力确已相隔趋于无穷多个格点，其物理距离 $d_R/R$ 仍趋零。它量化了宏观接触对消失物理距离内原磁读法的敏感性。

## 两个远磁腿共享模长时的正下界

在任一固定 $r$ 中，各混合轨道的四个符号可以取成三个独立 Ising 位和它们的三重积，各单活轨道只用一个独立位。因此条件符号律是各独立零场公平 Ising 位通过非负的多体乘积耦合给出的铁磁系统，适用 GKS 第二不等式。记
$$
 m_b(r)=\langle b_p F\rangle_r,\qquad m_c(r)=\langle c_p G\rangle_r.
$$
它们逐 $r$ 非负。将 GKS 作用于 $b_pb_q$ 与 $c_pc_z$ 再按非负源权求和，得
$$
 -\langle QFG\rangle\ \ge\ 8\int m_b(r)m_c(r)\,d\nu(r).                 \tag{4}
$$
这两腿允许是严格远离应力、互相分离且在各自反射角色锥内的真实磁窗。尤其令 $\bar m_\ell=\mathbb E_\nu[m_\ell\mid r_{\ne p}]$。由 (2) 同时作用于两个单腿，得到
$$
 -\langle QFG\rangle\ \ge\ c_\beta
            \int \bar m_b\bar m_c\,d\nu .                                 \tag{5}
$$
取条件平均先消除了面元自身单活模式对两色的互斥。原一阶传播因子的乘积是 $(\int\bar m_b d\nu)(\int\bar m_c d\nu)$。式 (5) 精确指出了非局部问题：证明共同外部模长下的这两个正传播量具有一致的重叠，便给出所需的原格双边传播下界。一般不同颜色的模长没有 FKG 可直接替换这一步。本文没有证明在两个严格远磁窗上该乘积与 (5) 可比，也没有取得相应的物理 Ward 等号。

事实上 (4) 丢掉的条件四点部分也有正的、可逐图判定的精确表达。在任意有限对称自由盒中固定 $r$ 及 $q,z$。若源模长乘积 $r_{p,b}r_{q,b}r_{p,c}r_{z,c}=0$，此项全为零；否则把所有独立符号位的字符写成 $\mathbb F_2$ 向量，每条正耦合 $e$ 对应源向量 $v_e$ 和强度 $J_e r_{x,\ell}r_{y,\ell}$。令 $A,B$ 分别是 $b_pb_q,c_pc_z$ 的总符号字符。Poisson 电流的边界是 $\partial n=\sum_e n_e v_e\pmod 2$。在两条条件独立的流上，给第一条源 $A+B$，第二条零源。若 $\langle b_pb_qc_pc_z\rangle_r>0$，则
$$
 \frac{\langle b_pb_q\rangle_r\langle c_pc_z\rangle_r}
      {\langle b_pb_qc_pc_z\rangle_r}
 =\mathbb P_r^{A+B,0}\!\left(B\in\operatorname{span}_{\mathbb F_2}
                    \{v_e:(n_1+n_2)_e>0\}\right).                       \tag{5a}
$$
证明时固定总重流，将各重边的副本暂时编号。两种源指定下给重流二染色的计数之比，为是否可在有支撑的副本中选一个子集、使其向量异或为 $B$ 的指标。若可，翻转此子集的染色给出两种分配间的双射；若不可，分配给第二条流 $B$ 无解。Poisson 阶乘恰支付重边编号，局部源模长在比值中约去。若四点母项为零，两个单腿的乘积亦为零，无须定义该比值。将 (5a) 的补事件乘回四点母项，按 $q,z$ 的正磁权及母律 $\nu$ 积分，就精确得到 (4) 的非负余项。它检验在保留共用模长的真实四符号响应中，一条外部颜色源是否能单独分给一条流。有限盒恒等式可先在任意目标尺度使用；没有假定无限图中无穷路径怎样接线。

## 钉扎一个真实面元后的等价两窗问题

也可只钉扎四个物理自旋。设 $\mu_\sharp$ 是在 $p$ 的 $(++,+-,-+,--)$ 四角固定为 $(+,+,+,-)$ 的原 Ising 条件律，此时 $a_p=b_p=c_p=d_p=1/2$。全局自旋反转和两镜作用在八个混合符号上是传递的；$b_pc_pFG$、$b_pF$、$c_pG$ 的总字符均为平凡。故有完全精确的读数
$$
 -\langle QFG\rangle=2\nu(r_*)\langle FG\rangle_\sharp,\qquad
 \langle\mathbf1_{r_*} b_pF\rangle
      =\tfrac12\nu(r_*)\langle F\rangle_\sharp ,
$$
其中 $r_*$ 简记面元为混合，$c_p,G$ 亦同。由 (1) 及 $\nu(r_*)\ge c_\beta$，钉扎后的两单腿均值分别与 $M_b=\langle b_pF\rangle,M_c=\langle c_pG\rangle$ 在统一常数内可比。这把两个真实远窗的目标下界等价化为 $\langle FG\rangle_\sharp\ge c\langle F\rangle_\sharp\langle G\rangle_\sharp$。它是在普通四角固定的原 Ising 律上的问题。给定同一固定面元而对两个外部独立取样，其乘积读数已严格为原两个反射量乘积的量级；真实两窗共享同一外部构形。

钉扎后的两个有符号远窗协方差在一般铁磁几何并非自动非负。取 $\{0,1,2,3\}^2\times\{0\}$ 的最近邻自由格，两格层镜面在 $1.5$，固定上述中心轨道。外角轨道 $q$ 的正象限代表为 $(3,3,0)$。在 $\tanh\beta=1/5$ 时有
$$
 \operatorname{Cov}_\sharp(b_q,c_q)
    =-\frac{29352664175}{1110300503453584}<0 .
$$
该数可用直接整数和核查：逐一列举剩余十二个自旋。对一种赋值，令 $m$ 为全体二十四条边上两端同号的数目，权为 $w=3^m2^{24-m}$。按 $--,-+,+-,++$ 排列外角自旋，计算 $B=-s_{--}-s_{-+}+s_{+-}+s_{++}$、$C=-s_{--}+s_{-+}-s_{+-}+s_{++}$，代入 $[(\sum w)(\sum wBC)-(\sum wB)(\sum wC)]/[16(\sum w)^2]$。再从每个外角沿第三轴正负各接长度 $L$ 的悬链。在顶端轨道测 $b$，底端测 $c$，给定外角自旋，两组链独立且各端有条件均值 $(\tanh\beta)^L$ 倍根自旋。故钉扎条件协方差仍为上述负数乘 $(1/5)^{2L}$。这给任意远、彼此分离的两个磁角位置。该自由子图计算只排除由一般铁磁性推出系数一的捷径，未决定临界无限原格上是否有某个统一正比较系数。

## 远窗响应微小时的无符号环境检验

若两个未条件化的单腿读数 $M_b=\langle b_pF\rangle$、$M_c=\langle c_pG\rangle$ 为正，将 $\nu$ 分别按 $m_b/M_b$、$m_c/M_c$ 倾斜，得两种真实单腿插入在无符号模长上的概率律 $\nu_b,\nu_c$。取含 $p$ 的任一固定有限组完整轨道 $\Lambda$。迭代 (2) 可强制这些轨道全部混合，代价为只依 $\beta,|\Lambda|$ 的常数；单腿在任一轨道的源次数至多二。于是 (5) 也成立于 $\bar m_\ell=\mathbb E_\nu[m_\ell\mid r_{\Lambda^c}]$，常数改为 $c_{\beta,\Lambda}>0$。在外部模长边际上，两个偏置律的密度分别为 $u=\bar m_b/M_b,v=\bar m_c/M_c$。因此
$$
 \frac{-\langle QFG\rangle}{M_bM_c}
  \ge c_{\beta,\Lambda}\int uv\,d\nu
  \ge c_{\beta,\Lambda}
       [1-\|\nu_b|_{\Lambda^c}-\nu_c|_{\Lambda^c}\|_{\rm TV}]^2 .        \tag{6}
$$
后一不等式来自 $\int\min(u,v)\le\int\sqrt{uv}\le(\int uv)^{1/2}$。故真剪切若为 $o(M_bM_c)$，仅用任意此类有限邻域外的四角色模长，便可区分两种单腿偏置，等先验最小误判率趋于零。若远窗带正 Yukawa 探测到两个非零法向导数，$M_bM_c\asymp U_R^2/R^2$。定量限制加在相同原 Ising 律的两种模长边际上。

直接用另一副本把 (4) 的共同环境换成独立环境，遇到一个可在单轨道验证的限制。若对八个原独立 Rademacher 自旋作三重 Walsh 变换，八角色以 $\mathbb F_2^3$ 标号，对任意仿射平面 $P$，四个不同角色的四次矩为 $-2/8^3$：只有单点四阶累积量留下，因为二点交叉配对均为零。若能用固定角色变号 $g_\alpha$ 使这些矩同时非负，则每个平面都应有 $\prod_{\alpha\in P}g_\alpha=-1$。两个互补平面表明全空间乘积为 $+1$，而经过同一直线的三个平面的乘积又给全空间乘积 $-1$。因此双镜一次计数测度的正矩规则不能直接加一维，用同一规则证明独立副本比较。

[并行的双反射符号](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/double-reflection.md)、[正剪切核](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/positive-shear-kernel.md)和[中点反射输运](https://github.com/TheorySwampland/ising-model-cache/blob/0493a4221af26dc1d43e3e91373d399f5172f41c/research/critical-3d-ising-stress-renormalization/work/reflection-transport.md)分别处理单侧二阶界、径向应变核与标量导数输运。上式的条件传播量和局部融合都从相同的零源原律取得。
