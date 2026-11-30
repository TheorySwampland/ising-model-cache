# 在两张真实平面上扣除无磁的随机场能量

2026-11-30，作者推导。取原三维临界自由态的严格记录，\(u_R^2=\chi_R/R^3\)，\(b_R=V_R^{-1/2}\)，两张相距至少 \(\delta R\) 的平行格面各取一个面积 \(\asymp R^2\) 的固定形状窗 \(A,B\)。选在记录余量内，使两窗间 \(G(i,j)\asymp u_R^2\)，同一窗有 \(G(i,j)\le C u_R^2[R/(1+|i-j|)]^p\)，\(p<3/2\)。以真正的面精度
\[
       a=R^4b_R^2\asymp R/\chi_R,\qquad X_i=\sqrt a\,\sigma_i,
       \quad K_{ij}=aG(i,j),\quad C=K_{AB}
\]
施加普通外场 \(h_i=\sqrt{ta}\,\xi_i\)，\(\xi_i\) 为独立标准正态。每个格点的场趋于零。两面全部同面平方迹可以随尺度增长。下文证明，在双面算子的首个极点以下，真实 iid 外场的双副本配分函数除以两份单面实验后，有严格大于一的有限行列式预测。逼近该极点时，单面制备的体磁化仍有界，双面制备的跨层体磁化相关却发散。对于不加权抽取的独立场，另有全分辨率四阶响应的显式随机极限。[真实单层的面迹条件](surface-prediction.md) · [体精度揭示和面钉的不同归一化](conditioned-noise.md)

## 二维四边循环

把一枚面格点对应到面积 \(R^{-2}\) 的格胞，整个面矩阵 \(K\) 视为 \(L^2(A\sqcup B)\) 上的阶梯算子。二维可积性给 \(\|K\|_{\rm op}\le C_0\)。沿协方差收敛子列，\(K_A,K_B\) 依算子范数收敛到面迹协方差，\(C\) 依 Hilbert–Schmidt 范数收敛到真正的跨面核，\(\|C\|_{\rm HS}\asymp1\)。同面先删去距离 \(\epsilon R\) 的近对，Schur 行和费用 \(O((\epsilon+1/R)^{2-p})\)。其余格胞用最近邻二点的规则壳梯度界和面迹极限识别。跨面始终相隔，格胞核一致有界并有同样的紧性。[真实面迹的格点证明及梯度来源](surface-prediction.md)

以下只需四边循环。以窗中切向坐标差定义
\[
 U_{ij}=R^{-2}\Big(\frac{R}{1+|i'-j'|}\Big)^p
\]
并允许乘覆盖窗口直径的固定常数。它也上盖跨窗 \(K_{ij}\)。对横向间距 \(\le\epsilon R\) 的一条指定边，
\[
 \operatorname{Tr} U^4\le C,\qquad
 \sum_{i,j,k,l:\,|i'-j'|\le\epsilon R} U_{ij}U_{jk}U_{kl}U_{li}
                \le C(\epsilon+R^{-1})^{3/2-p}.                     \tag{1}
\]
在两维带格胞面积的计数测度中，核 \(R^2U\) 的 \(L^{4/3}\) 范数有界，受限的那条边的同一范数为 \(O((\epsilon+R^{-1})^{3/2-p})\)。将两步卷积由 Young 不等式从 \(L^{4/3}\times L^{4/3}\) 送入 \(L^2\)，再配对两条两步路线，给 (1)。横向窗口有界，延零后可在两倍窗口的差集中计数。这个计算允许四枚坐标全部落在同一真实格点。它还给逐点 \((K^4)_{ii}\le C/R^2\)，因为四个 \(L^{4/3}\) 核的卷积有界。将近边限制放入 \(\|K_{\rm near}\|_{\mathcal S_4}^4\) 的迹，(1) 使其一致趋零。离开横向对角后已有 Hilbert–Schmidt 收敛，故 \(K\) 在 Schatten 四范数也收敛。

记 \(q_{ijkl}=-\kappa(X_i,X_j,X_k,X_l)\)。在 \(D_R=3-\mu Y_R^4\to0\) 的这些记录上，
\[
      R^{-4}\sum_{i,j,k,l\in A\cup B}q_{ijkl}\longrightarrow0,
      \qquad \sum_{i,j,k,l\in A\cup B}q_{ijkl}^2\longrightarrow0.    \tag{2}
\]
第一式是对 \(R^{-1}\sum_{i\in A\cup B}X_i\) 的真实单层磁化高斯化，格窗指标可由正的光滑包络覆盖。真实四点核非负。重复标号也满足每一种配对上界 \(q_{ijkl}\le2K_{ij}K_{kl}\)。若有指定近对，将这个配对界与一个交叉配对界相乘，以 (1) 控制 \(q^2\) 在近对的总和。所有横向对都远时，\(q\le C_\epsilon R^{-4}\)，应用第一式即可。两点核本身的同面平方可从近点积累，(2) 的消失使用了连通四点的交叉配对。[原四点换源不等式](vertical-gaussian.md)

## 同一 iid 普通场的双副本配分函数

对 \(S=A,B,A\cup B\)，写 \(Z_S(h)=\mu e^{h\cdot\sigma_S}\)，并在标准正态底测度 \(\gamma_S\) 下置
\[
 L_S(y)=\mu\exp\!\left(\sqrt t\,y\cdot X_S-\tfrac t2 |X_S|^2\right).
\]
\(|X_S|^2=a|S|\) 逐构形恒定。这是原普通磁场配分函数乘一个确定常数。把 \(X_S\) 换成同协方差 \(N(0,K_S)\) 得 \(L_S^{\rm G}\)，包含其实际高斯平方项。写 \(\lambda_*\) 为两面合并的极限 \(K\) 的最大特征值。每个固定 \(0<t<1/\lambda_*\) 都有
\[
 \frac{\mathbb E_\gamma L_S^2}{\det(I-t^2K_S^2)^{-1/2}}\longrightarrow1,
 \qquad
 \frac{\|L_S-L_S^{\rm G}\|_{L^2(\gamma)}}
      {\|L_S^{\rm G}\|_{L^2(\gamma)}}\longrightarrow0.                \tag{3}
\]
单个行列式允许发散。独立正态积分把左边的真实二阶矩化为 \(\mu^{\otimes2}\exp(t X_S^1\cdot X_S^2)\)，两副本只在指定的原面点有铁磁竖键 \(ta\)。

特别地，单面原普通场的完整无磁读数有明确的扣除
\[
 \log\mathbb E_\gamma Z_S(h)^2
  -ta|S|-\tfrac12t^2\operatorname{Tr}K_S^2
     \longrightarrow-\tfrac12\log\det_2(I-t^2K_S^2),
\]
右侧用极限面算子。第二个被扣项至少为 \(c_t(R^2/\chi_R)^2\)，因为同点贡献已有 \(a^2|S|\)。其大小可受临界红外改进影响。四次及以上的循环则由 (1) 一致支付。

证明使用[非负磁源的逐系数 Wick 比较 (3)](vertical-gaussian.md)。给每层的偶矩换成同协方差的 Gaussian Wick 矩，损失至多是一枚四点缺口乘剩余 Wick 配对之和。对其余竖键完整求和，得第一比值不超过一，其距一的差至多
\[
 C t^4\sum_{i,j,k,l\in S}q_{ijkl}
       (M_{ij}M_{kl}+M_{ik}M_{jl}+M_{il}M_{jk}),\qquad
                   M=K_S(I-t^2K_S^2)^{-1}.                          \tag{4}
\]
令 \(r=1-t\|K_S\|_{\rm op}>0\)。有 \(0\le M_{ij}\le C[U_{ij}+r^{-1}R^{-2}]\)，常数对接近首个极点的 \(t\) 仍有界。前两项 \(K,K^3\) 用 \(U^2\le C_1U\) 逐项上盖，把中间点按两距离至少一个不小于端点距的一半分开即可。对于 \(n\ge4\)，两侧各取 \(K^2e_i,K^2e_j\)，由 (1) 后的逐点界得到 \(|(K^n)_{ij}|\le CR^{-2}\|K\|_{\rm op}^{n-4}\)。求其余几何级数。以下先固定 \(t<1/\lambda_*\)。对 (4) 中 \(M_{ij}M_{kl}\)，若 \(ij\) 或 \(kl\) 是近对，用 \(q\le2K_{ik}K_{jl}\) 得 (1) 中含该近边的四边循环。否则二因子至多共 \(C_\epsilon R^{-4}\)，用 (2)。这支付的是完整配分函数的相对误差。第二个比值在标准白噪声 Hermite 展开中计算，\(L_S\) 各原格张量系数非负且逐项不超过 \(L_S^{\rm G}\)，因为是零场真实自旋矩。故平方差之和至多为两平方范数之差。原 Wick 缺口不等式及重复标号由[原始随机电流比较](https://arxiv.org/abs/1912.07973)给出。

令 \(K_A,K_B,C\) 在下面的行列式内表示其连续极限。单窗与双窗在同一个尺度使用同一份真正 iid 场。由 (3) 得
\[
 \frac{\mathbb E_\gamma Z_{A\cup B}(h)^2}
      {(\mathbb E_{\gamma_A}Z_A(h_A)^2)(\mathbb E_{\gamma_B}Z_B(h_B)^2)}
 \longrightarrow
 \prod_{\epsilon=\pm1}
       \det(I-T_\epsilon T_\epsilon^*)^{-1/2},\qquad
 T_\epsilon=t(I+\epsilon tK_A)^{-1/2}C(I+\epsilon tK_B)^{-1/2}.
                                                                         \tag{5}
\]
真实归一化因子 \(e^{ta|S|}\) 恰相消。高斯侧将 \(I-t^2K^2\) 分成 \(I\pm tK\)，分别作二乘二块的 Schur 补。交叉块 Hilbert–Schmidt，故两枚 Fredholm 行列式都有限，\(\|T_\epsilon\|<1\) 在所取窗口一致。非零跨面二点使 (5) 严格大于一。只有物理两副本之间的同面相互作用参加了这项实验，空间上相隔的两面通过原三维自旋传播。

## 有磁源的同场测量

给双副本白场按 \(L_S^2/\mathbb E L_S^2\) 加权，记外场律为 \(\mathsf P_{2,S}\)。它能在原有限图上直接取样。先按竖键 \(ta\) 抽两份上述真实自旋，再独立抽标准正态 \(N\)，置 \(y=\sqrt t(X_S^1+X_S^2)+N\)。给定 \(y\)，两份自旋恰是同一普通场 \(h_i=\sqrt{ta}\,y_i\) 中的两个独立原模型。(3) 和 Schwarz 给
\[
 \big\|\mathsf P_{2,S}-N(0,\Sigma_{2,S})\big\|_{\rm TV}=o(1),\qquad
                       \Sigma_{2,S}=(I+tK_S)(I-tK_S)^{-1}.            \tag{6}
\]
这里比较同样计入了各自面内自能的两种律。分离两面的实际似然为
\[
 \frac{d\mathsf P_{2,A\cup B}}{d(\mathsf P_{2,A}\otimes\mathsf P_{2,B})}
        =\frac{1}{\mathcal D_R}
          \left[\frac{Z_{A\cup B}(h_A+h_B)}
                       {Z_A(h_A) Z_B(h_B)}\right]^2 ,
\]
其中 \(\mathcal D_R\) 是 (5) 左侧。在实际乘积律下，该似然与相应两份高斯相对似然之差依概率趋零。在高斯乘积底测度下，真实分母密度由 (6) 在 \(L^1\) 中趋于一，真实分子密度与高斯分子密度的 \(L^1\) 差也趋零。高斯似然一致紧，由其均值为一即知。取商并转回真实乘积律证明断言。

取有限组固定光滑体磁化 \(Y,Z\)，可分别位于两面以外。写 \(c_Y=\mu(X_SY), c_Z=\mu(X_SZ)\)。对真实加权场，普通单层 Gibbs 读数满足
\[
 \begin{aligned}
 \mu_hY-\sqrt t\, c_Y^\mathsf T(I+tK_S)^{-1}y&\longrightarrow0,\\
 \operatorname{Cov}_{\mu_h}(Y,Z)-
     [\mu(YZ)-t c_Y^\mathsf T(I+tK_S)^{-1}c_Z]&\longrightarrow0
 \end{aligned}                                                        \tag{7}
\]
于 \(\mathsf P_{2,S}\) 的概率。右侧有通常的面迹算子极限。

说明 (7) 所用的磁源控制。可向 (4) 的任一层加固定有界系数的光滑体源，亦可在面坐标 \(X_i\) 上加逐点不超过 \(C/R\) 的有符号源。将固定数量的体磁化作为额外标号，质量取一，面标号质量 \(m_i=R^{-2}\)。\(\mu(X_iY)\le C/R\) 来自原二点行和，故新核除以 \(\sqrt{m_i m_j}\) 后，含体标号的项全都有界。在高斯 Wick 比较中，额外源及其耦合产生的均值在每个标号都是 \(O(\sqrt{m_i})\)，由 \(K\) 的有界行和与收敛几何级数得到。一个四标记项只含至多两项面内分歧收缩 \(M_{ij}\)。若有其中一条近面边，用交叉配对上盖四点缺口，得到含此近边的四边循环。没有第二个配对时，用两个均值之积作有界的第四条边。出现体标号时相应边是在该原子上的有界核。二维 Young 估计或直接求其余有界行和仍使近边费用趋零。远处的费用由四枚正的统一体面包络之混合四点缺口趋零支付，此包络可取体源加 \(R^{-1}\sum_{S}X_i\)。对有符号源用逐幂系数的绝对值上盖。归一后的有磁源配分函数同高斯值的差在固定复源紧集趋零，因为相应正源高斯矩母函数与零源配分函数之比一致有界。这给双层一切所需的固定有源矩比较。[有源 Wick 比较的有限图展开](vertical-gaussian.md)

\(d_Y=(I+tK_S)^{-1}c_Y\) 的坐标绝对值也至多 \(C_t/R\)，因为 \(n\ge2\) 时 \(|(K^nc_Y)_i|\le\|K^2e_i\|\|K\|_{\rm op}^{n-2}\|c_Y\|_2\)。对 (7) 第一行的平方取真实 \(\mathsf P_{2,S}\) 期望，两个条件均值乘积可用两份真副本的 \(Y^1Y^2\)，与 \(y\) 配对用上面的条件正态公式。所有项都是刚控制的体源、\(d_Y\cdot X_S\) 和独立正态的固定阶矩。完全同样地对 \(\mu_h(YZ)\) 减去高斯条件二阶矩取平方，用两副本到四阶的比较。高斯实验中这些平方期望恰为零，因此两条结论成立。特别对 \(Y,Z\) 正源，给定场还可直接运行原[局域格点 Langevin](lattice-langevin.md)，通过其平稳一形式半群的时间积分读取 (7) 第二行。这里不改变给定场的原单层生成元。

## 双面首个极点与跨层的真实时间

两块面窗内及其间的连续二点核在所选记录余量内有严格正下界。正紧算子 \(K\) 的最大特征值 \(\lambda_*\) 因而简单，归一化特征函数 \(v_*>0\)。单张面的两个谱顶均严格小于 \(\lambda_*\)，用单面的正特征函数加另一面上的小正向量作 Rayleigh 商即可。设 \(t_c=1/\lambda_*\)。也可将 (5) 的极限写为
\[
 e^{t^2\|C\|_{\rm HS}^2}
 \left[\frac{\det_2(I-t^2K_A^2)\det_2(I-t^2K_B^2)}
             {\det_2(I-t^2K^2)}\right]^{1/2}.
\]
其中 \(\det_2(I-L)=\prod_j(1-\lambda_j(L))e^{\lambda_j(L)}\)，三枚正则化行列式由 (1) 存在。分子在 \(t_c\) 仍正，分母只有一个简单零点。因此实际双面比值的有序极限以 \((1-t\lambda_*)^{-1/2}\) 的量级发散。

缩放窗口也可用真实等时量确定。令 \(Y_*\) 为覆盖所测体源的固定正体磁化与 \(R^{-1}\sum_{i\in A\cup B}X_i\) 之和，\(d_\Pi=-\kappa_4(Y_*)\to0\)。置 \(\alpha=\min(1/2,1-p/2)>0\)，\(\gamma=(3/2-p)/(3/2+p)>0\)。取有限阵列谱顶 \(\lambda_R\) 以及 \(r_R=1-t_R\lambda_R\downarrow0\)。若 \(r_R/d_\Pi^\alpha\to\infty\)，则 (3) 的相对误差仍趋零，(5) 的真实比值乘 \(\sqrt{r_R}\) 趋于有限严格正数。

具体误差为 \(C[d_\Pi^\gamma+r_R^{-1}d_\Pi^{1-p/2}+r_R^{-2}d_\Pi]\)。两枚 \(U\) 配对的 (4) 先按 \(1+|i'-j'|\le\epsilon R\) 删近边，花 \(C\epsilon^{3/2-p}\)，远边花 \(C\epsilon^{-2p}d_\Pi\)。一枚 \(U\) 配对、另一枚 \(R^{-2}\) 时，交叉上界后先对另两点求和，近边只花 \(C\epsilon^{2-p}\)，远边花 \(C\epsilon^{-p}d_\Pi\)。分别取 \(\epsilon=d_\Pi^{1/(3/2+p)}\) 和 \(\epsilon=d_\Pi^{1/2}\)。若 \(\epsilon R<1\)，按此近边定义费用为零。没有 \(U\) 时用全部正四点质量。对取 \(\sqrt{r_R}\) 倍的固定有界体磁源，耦合高斯的有源均值在面标号处至多 \(C/(R\sqrt{r_R})\)。这是两面的接入向量 \(c_Y\) 经 \(K\) 的预解式所得，使用 \(\|K^2e_i\|\le C/R\)。显式外加的体标号系数为 \(O(\sqrt{r_R})\)。有源 Wick 展开中每对均值于是支付同一个 \(r_R^{-1}\) 因子，含体标号的正四点也由 \(d_\Pi\) 上盖。因此同一误差控制归一化的有源母函数在固定复参数紧集的误差。提取固定阶导数即可。正则化行列式去掉最大特征值后的乘积收敛，由四范数收敛及其余谱顶的固定间隙得到。

对分别位于两面外且与窗有正关联的固定正体源 \(Y,Z\)，在相应真实竖键双层平衡律下，这给出
\[
 r_R\,\operatorname{Cov}_{AB}(Y^1,Z^2)
   \longrightarrow
 \frac{\langle c_Y,v_*\rangle\langle v_*,c_Z\rangle}{2\lambda_*}>0. \tag{7a}
\]
高斯中未缩放的读数正是 \(t_R c_Y^\mathsf T(I-t_R^2K^2)^{-1}c_Z\)。只保留单面的竖键时，同样的 \(t_R\) 仍离单面极点有固定距离，两个体磁化的方差都一致有界。这里跨层磁化属于实际两副本，(7) 的单层热协方差是另一项读数。

在两份制备中分别运行其本身的可逆局域双层 Langevin 扩散。每条竖键可同其他铁磁边一样加入原[格点提升的独立边行](lattice-langevin.md)，其两端自旋仍是原模型。用不同层的格点行分别提升 \(Y,Z\)，两边独立高斯读出噪声在静态交叉协方差中消去。每枚提升的标量梯度能量由 \(C/\chi_R\) 上盖，与 \(r_R\) 无关。谱定理给跨层配对在时差 \(v\) 的改变量至多 \(v\sqrt{\mathcal E(Y^1)\mathcal E(Z^2)}\le Cv/\chi_R\)，这里型作用于相应连续提升。因此对 \(0\le v\le c\chi_R/r_R\) 取充分小固定 \(c>0\)，双面制备的真实跨层时滞协方差仍至少为 \(c'/r_R\)。单面制备由平稳性及其有界方差，对一切时滞一致有界。这是平衡的局域双层演化，区别于冻结同一份普通场后独立运行两个单层过程。

## 在未加权的独立白场中直接读四阶恢复力

在一张真实面 \(S\) 的整份 iid 白方向 \(U_\xi=\sum_{i\in S}\xi_i X_i\) 上，另有一个直接扣去发散确定能量的单样本读数，
\[
 \left.\partial_s^4\log\mu e^{sU_\xi}\right|_{0}
              +6\operatorname{Tr}K_S^2
           =-12:\xi^\mathsf T K_S^2\xi:+o_{L^2(\gamma)}(1).          \tag{7b}
\]
事实上两枚重复根给 \(q_{iikl}=2(K_S)_{ik}(K_S)_{il}\)。四枚带标号白噪声坐标的 Wick 分解有六个单收缩和三个双收缩，剩余误差恰为 \(-\sum q_{ijkl}:\xi_i\xi_j\xi_k\xi_l:\)，平方范数为 \(24\sum q_{ijkl}^2=o(1)\)。在连续白噪声的格胞实现中，\(K_S^2\) 依 Hilbert–Schmidt 范数收敛，故 (7b) 留下方差为 \(288\operatorname{Tr}K_S^4\) 的有限随机极限。这是未加权普通 iid 磁场对单层物理自旋的零强度四阶响应。

第六阶还可识别另一个真实无磁能量。以下暂写 \(K=K_S\)，\(\mathcal P_{\le4}\) 为纯白空间的零至四阶 Wiener 投影。则
\[
 \mathbb E_\xi\kappa_6(U_\xi)=240\operatorname{Tr}K^3,\qquad
 \mathcal P_{\le4}\kappa_6(U_\xi)-240\operatorname{Tr}K^3
                  =360:\xi^\mathsf T K^3\xi:+o_{L^2}(1).            \tag{7c}
\]
首式在每个零场有限图上精确。对 \(\operatorname{Var}_h X_i=a-(\mu_hX_i)^2\) 在零场微分四次，由奇偶性，六点张量的一次收缩为 \(2\sum_{\alpha,i}K_{\alpha i}q_{i,\mathrm{其余三标号}}\)，其 Hilbert–Schmidt 范数至多 \(8\|K\|_{\rm op}\|q\|_{\rm HS}=o(1)\)。更具体地，先对 \(i,i\) 再对 \(j,j\) 的两次收缩为
\[
    8(K^3)_{kl}+4\sum_{ij}K_{ij}q_{ijkl},\qquad
    \kappa_6(X_i,X_i,X_j,X_j,X_k,X_k)=16K_{ij}K_{jk}K_{ki}.
\]
第二式取自第一步尚未求和的重复根公式
\(\kappa_6(X_i,X_i,X_j,X_j,X_k,X_l)=4K_{ij}(K_{ik}K_{jl}+K_{il}K_{jk}+q_{ijkl})\)。对两次收缩中含 \(q\) 的误差，远边 \(K_{ij}\mathbf1_{\rm far}\) 的 Hilbert–Schmidt 范数对固定分辨率有界，与 (2) 配对。近边部分逐项被 \(2K K_{\rm near}K\) 上盖，其 Hilbert–Schmidt 范数至多 \(2\|K\|_{\mathcal S_4}^2\|K_{\rm near}\|_{\rm op}\)，随分辨率趋零。六阶 Wick 分解中一次、两次、三次收缩的重数为 15、45、15，遂得 (7c)。六次白噪声混沌没有并入该投影结论。

因此真实独立外场的双面**平均对数压力**在零强度的首项为
\[
 \mathbb E_\gamma\log\frac{Z_{A\cup B}(h_A+h_B)}{Z_A(h_A)Z_B(h_B)}
 =-\tfrac12t^2\|C\|_{\rm HS}^2
      +t^3\{\operatorname{Tr}(K_A CC^*)+
                          \operatorname{Tr}(K_B C^*C)\}+O_R(t^4).
\]
(7b)、(7c) 的均值给前两个非零系数，矩阵迹的块展开消掉两份可能发散的单面 \(\operatorname{Tr}K^3\)。固定格距用实场八阶导数的有界自旋矩作 Taylor 余项。这个余项尚无尺度一致上界。

仍用两张分隔面。现在 \(\xi,\eta\) 从普通 iid 白噪声抽取，一直使用这个抽样律。置 \(U_\xi=\sum_{i\in A}\xi_iX_i,\ W_\eta=\sum_{j\in B}\eta_jX_j\)。真实普通场的全分辨率四阶读数为
\[
 \begin{split}
 \left.\partial_s^2\partial_v^2
       \log\mu e^{sU_\xi+vW_\eta}\right|_{s=v=0}
  ={}&-2\|C\|_{\rm HS}^2
      -2:\xi^\mathsf T CC^\mathsf T\xi:
      -2:\eta^\mathsf T C^\mathsf T C\eta:
      +o_{L^2(\gamma)}(1).                                           \tag{8}
 \end{split}
\]
矩阵在 (8) 右侧可先用实际有限阵列。冒号表示减掉白噪声均值。确切地，余下项为
\(-\sum_{i,j\in A,k,l\in B}q_{ijkl}:\xi_i\xi_j::\eta_k\eta_l:\)，其平方范数为 \(4\sum q_{ijkl}^2=o(1)\)。两项收缩的系数由硬自旋恒等式 \(q_{iikl}=2K_{ik}K_{il}\) 精确给出，双收缩给第一常数项。由于 \(C\) 在 Hilbert–Schmidt 拓扑收敛，可以用连续面白噪声的格胞平均实现这个随机极限。其均值为 \(-2\|C\|_{\rm HS}^2\)，方差趋于 \(16\operatorname{Tr}[(CC^*)^2]>0\)。不要求同面 \(\operatorname{Tr}K_A^2\) 有界。若去掉这三个明确的物理重复根项后余量均方在严格记录上有正下极限，即足以排除相应的原磁化高斯化。

可用真正带普通场的局域扩散测 (8)。在 \(s,v=\pm e_R\)，例如 \(e_R=R^{-12}\)，以四个实场下的 \(\operatorname{Cov}(U_\xi,W_\eta)\) 作中心混合差分。Taylor 余项在 \(L^2(\gamma)\) 为 \(O(e_R^2\,\mathbb E[(\|U_\xi\|_\infty+\|W_\eta\|_\infty)^{12}]^{1/2})=o(1)\)，由自旋有界及两窗各 \(O(R^2)\) 点可知。每个场在固定的局域 Langevin 提升中取真实平稳响应的一形式时间积分，两处格点源对应的行相距 \(\delta R\)，辅助高斯协方差为零。传播范数至多 \(C\exp[-c\min(R,R^2/v_{\rm phys})]\)，各普通场取同一常数，因为一形式势的近邻行和一致有界。两个行向量范数的乘积有至多多项式的白噪声矩。故可取固定的充分小 \(c_*>0\)，在四个场分别去掉 \(v_{\rm phys}<c_*R^2/\log R\) 的全部物理时间，除以 \(4e_R^2\) 之后误差仍为 \(o_{L^2}(1)\)。这使用的是普通磁场微扰的零幅度导数。[原一形式的空间传播界 (5)](temporal-contact.md)

## 分离面只支付交叉观测信息

另取一份真实自旋，给两面分别接独立布朗信道，\(dO_s^D=X_D\,ds+dW_s^D\)，\(D=A,B\)，各自截止强度为 \(t_A,t_B\)。记联合律及两份真实边际为 \(\mathsf P,\mathsf P_A,\mathsf P_B\)，\(H_{AB}\) 是给定当前两面输出的物理后验交叉协方差。该后验是相应普通场下的原自旋。对各自标准化终值 \(y_D=O^D_{t_D}/\sqrt{t_D}\)，有
\[
 \frac{d\mathsf P}{d(\mathsf P_A\otimes\mathsf P_B)}
  =\frac{Z_{A\cup B}(h_A+h_B)}{Z_A(h_A)Z_B(h_B)},\qquad
 \partial_{t_A}\partial_{t_B} I(O^A;O^B)
       =\tfrac12\mathbb E_{\mathsf P}\|H_{AB}\|_{\rm HS}^2
       \le \tfrac12\|C\|_{\rm HS}^2 .                                \tag{9}
\]
对第一式分别写出相对白噪声的三枚似然，两个确定平方项消去。第二式可先对 \(O^B\) 的观测时间作微分。相对熵的导数是给定 \(O^A\) 与不知 \(O^A\) 时 \(X_B\) 的两份预测均值之差的平方期望的一半。再在给定 \(O^B\) 后逐步揭示 \(O^A\)，条件均值的鞅等距给 \(\partial_{t_A}\) 的平方和。铁磁 FKG 和 Ding–Song–Sun 给每个普通实场下逐项 \(0\le H_{ij}\le K_{ij}\)。[原观测的创新等距](strong-observation.md) · [任意实场协方差上界](https://arxiv.org/abs/2107.09243)

对任意固定正强度，(9) 还有尺度一致的正下界。置 \(S=\sum_{i\in A,j\in B}\mathbb E H_{ij}\)。沿增加 \(t_A\) 的方向，条件协方差的均值漂移给
\[
 -\partial_{t_A}S
 =\sum_{k\in A}\mathbb E\!\left[
        \Big(\sum_{i\in A}H_{ik}\Big)\Big(\sum_{j\in B}H_{kj}\Big)\right]
 \le C_0' S ,
\]
因为同面的真实行和由静态二维可积二点一致控制。对 \(t_B\) 同理。在零强度 \(S\asymp R^2\)，故 \(\mathbb E\|H_{AB}\|_{\rm HS}^2\ge S^2/(|A||B|)\ge c e^{-2C'_0(t_A+t_B)}\)。这无须假设 \(D_R\to0\)。

在高斯化假设下还可判断有限组平滑输出遗漏多少真正的交叉信息。取两面分别逐渐完备的光滑正交模，先固定各保留 \(m\) 个。对应投影的观测律与其熵收敛到同样有限维的加性高斯信道。事实上信号是有限组原平滑面迹，有一致次高斯尾。与标准正态核卷积后密度点态收敛且一致有界。密度对数的负部有 \(C_{m,t}(1+|y|^2)\) 上界，由 Jensen 在一枚上述似然上得到。截断后取极限，再用一致四阶矩去尾，即传递三个微分熵。令 \(m\to\infty\) 后，等强度 \(t\) 的所得交叉信息为
\[
 I_{\rm G}(t)=-\tfrac12\log\det(I-T_+T_+^*),\qquad
 I_{\rm G}(t)=\tfrac12t^2\|C\|_{\rm HS}^2+O(t^3).
\]
有限模极限来自 \(C\) 的 Hilbert–Schmidt 性和有界正预解式的强收敛。若 \(\mathsf R_{m,R}\) 用真实乘积边际抽完整数据，只用这两组有限模的真实联合对乘积的似然作重加权，则熵链式法则与 (9) 给
\[
 \limsup_{m\to\infty}\limsup_R
 H(\mathsf P\Vert \mathsf R_{m,R})
 \le \tfrac12t^2\|C\|_{\rm HS}^2-I_{\rm G}(t)=O(t^3) .              \tag{10}
\]
两个单面内部的完整非高斯分布在 \(\mathsf R_{m,R}\) 中始终按原物理律保留。这支付了任意足够小的固定 \(t\) 下的误差，交叉信息首项是 \(t^2\)。

## 从独立边界场读出平滑源的有限似然

此处的测量在每个固定 \(t>0\) 都可进行。给定真正 iid 白噪声 \(g=(\xi,\eta)\) 在每个面上前 \(m\) 个光滑正交模的值 \(P_m g\)。格点上的模由连续光滑基取样后正交化，每个固定模的系数为 \(O_m(1/R)\)。保持这些值，共用一份原自旋零场律，在其余独立高斯分量上重抽普通面场并平均配分函数。对一个或两个面都有精确有限阵列公式
\[
 \bar L_{S,m}(P_mg)=\mathbb E_\gamma[L_S(g)\mid P_mg]
 =\mu\exp\!\left(\sqrt t\,(P_mg)\cdot X_S-\tfrac t2\|P_mX_S\|^2\right).
\]
右式的二次项来自消去其余真实普通场。左式可直接用施加完整普通场的实验测量。两面各自使用自己的投影，设置
\[
 \Lambda_{R,m}(g)=
       \bar L_{A\cup B,m}(P_mg)/
           [\bar L_{A,m}(P_m\xi)\bar L_{B,m}(P_m\eta)] .
\]
在 **未植入** 的纯白噪声中，沿相应高斯化子列先 \(R\to\infty\)、再 \(m\to\infty\)，\(\log\Lambda_{R,m}\) 有有限的随机极限。记
\[
 M_0=(I+tK_A)\oplus(I+tK_B),\quad M=I+tK_{A\cup B},\quad
 D=M_0^{-1/2}(M-M_0)M_0^{-1/2}
    =\begin{pmatrix}0&T_+\\T_+^*&0\end{pmatrix} .
\]
则极限为
\[
 -\tfrac12\log\det(I-T_+T_+^*)
 +\tfrac12 g^{\mathsf T} M_0^{-1/2}D M_0^{-1/2}g
 -\tfrac12 g^{\mathsf T}M_0^{-1/2}D^2(I+D)^{-1}M_0^{-1/2}g .       \tag{10a}
\]
中间一项是两张独立白噪声之间的 Hilbert–Schmidt 双线性积分，最后一项是正迹类算子的普通白噪声二次型。其方差总和按完整系数计算为 \(\tfrac12\|M_0^{-1}-M^{-1}\|_{\rm HS}^2>0\)。这项真正的双面似然不需要任一单面相对于白噪声有无限维密度。

证明时，对固定 \(m\)，信号的物理 \(P_mX\) 正是有限组平滑面迹。它们联合高斯化，在紧的 \(P_mg\) 上可使上述配分函数收敛，因 \(\exp(\sqrt t\, y\cdot x-t|x|^2/2)\le e^{|y|^2/2}\)。Jensen 和零场二阶矩下盖其对数，故固定 \(m\) 时可在纯白输入的各有限阶矩中取极限。相应高斯对数似然是两个普通有限矩阵行列式之差，加 \(\tfrac12g^\mathsf T(M_{0,m}^{-1}-M_m^{-1})g\)。Schur 补给 (10a) 的行列式。\(I+D\ge(1+tC_0)^{-1}I\)，所以预解式有统一界。在 \(m\to\infty\) 时跨模收敛为 Hilbert–Schmidt，乘有界强收敛的面内预解式仍有相同收敛。\(D^2(I+D)^{-1}\) 于是依迹范数收敛。这给 (10a) 于白噪声 \(L^2\) 的有序极限，也容许一串充分慢的确定 \(m_R\to\infty\)。

同样在分子内平均 \(L_S(g)\mu_hF\)，再除以 \(\bar L_{S,m}\)，即可读 \(F=Y,Z,YZ\) 的有磁结果。对固定 \(m\) 用真实体源与面迹的联合极限，紧集外用一致零场矩截断。再令 \(m\) 增长，条件均值在白噪声中依概率趋于 \(\sqrt t\,c_Y^\mathsf T M^{-1}g\)，相应条件协方差趋于 \(\mu(YZ)-t c_Y^\mathsf T M^{-1}c_Z\)，这里 \(S=A\cup B\)。这些是真正的有磁高模平均，计算协方差时包括不同普通场中条件均值的混合协方差。对于冻结一份场的纯热响应，(7) 给出了相应双副本加权抽样的结论。

还可直接分辨两种短程分辨率。在一个普通场中只施加 \(P_m\xi,P_m\eta\)，其二加二零强度导数于固定 \(m\) 趋零，因为它在有限组平滑面迹上是原连通四阶量。再取 \(m\to\infty\) 仍为零。而实际施加全部 iid 格点分量时，(8) 中的常数和两枚白噪声二次型同时存留。即便在两面相隔正宏观距离时，先平滑普通场再求四阶导数也会漏掉真实的重复根。

## 未植入白场的压力反转

在真正 iid 的 \(y_A=\xi,y_B=\eta\) 中令
\[
 B_R(t)=\tfrac12\log
   \frac{Z_{A\cup B}(\sqrt t\,U_\xi+\sqrt t\,W_\eta)}
        {Z_{A\cup B}(\sqrt t\,U_\xi-\sqrt t\,W_\eta)} ,
\]
这里 \(Z(u)=\mu e^u\) 用线性自旋源作参数。该读数对任一整面的单独反号为奇，给定另一面后的白噪声均值为零。对两组独立正态各用一次 Poincaré，
\[
 \|B_R(t)\|_2\le t\|C\|_{\rm HS},\qquad
 \left\|t^{-1}B_R(t)-\xi^\mathsf T C\eta\right\|_2^2
 \le\mathbb E_\gamma\left\|\tfrac12(H^+_{AB}+H^-_{AB})-C\right\|_{\rm HS}^2 .
                                                                         \tag{11}
\]
实际混合场导数为 \(t(H^+_{ij}+H^-_{ij})/2\)，两枚后验分别用 \(+\eta,-\eta\)。因此 (11) 不含无磁的单面能量。对任一固定 \(t\)，压力反转也等于在 \(s\in[0,\sqrt t],v\in[-\sqrt t,\sqrt t]\) 上对 \(\operatorname{Cov}_{sU_\xi+vW_\eta}(U_\xi,W_\eta)\) 作二重积分的一半。用 (8) 后的传播界，可从这个固定强度 iid 压力实验去掉 \(c_tR^2/\log R\) 之前的全部 Langevin 传播，留下的绝对均方误差趋零。

一个明确的小正强度窗口已有完整的未植入白场极限。设 \(t_R\downarrow0\)，\(t_R^2\operatorname{Tr}K_{A\cup B}^2=o(\log(1/t_R))\)。则
\[
             B_R(t_R)/t_R-\xi^\mathsf T C\eta
                          \longrightarrow0\quad\text{于 }L^2(\gamma). \tag{12}
\]
证明时先在植入律对 (9) 所用的协方差方程取均值。两面依次揭示、利用逐项非负比较，有
\[
 0\le C-\mathbb E_{\mathsf P}H_{AB}
       \le t_R(K_A C+C K_B)
\]
逐项成立。又 \(0\le C_{ij}-H_{ij}\le C_{ij}\)，从而
\(\mathbb E_{\mathsf P}\|C-H_{AB}\|_{\rm HS}^2\le C_1t_R\|C\|_{\rm HS}^2\)。白噪声对植入律的反向熵至多 \(t_R^2\operatorname{Tr}K^2/4\)，由普通场均值的白噪声 Poincaré 和似然 Itô 公式得到。对误差超过任一固定正数的事件，植入概率是 \(O(t_R)\)，二元熵不等式及窗口假设将其传到纯白概率。平方误差有一致确定上界，故 (11) 给 (12)。[白噪声对真实植入律的反向熵证明](random-field-response.md)

对于固定正 \(t\)，(3)–(7) 的抽样权和 (9) 的植入权均明确给出。仅给出原态高斯化，目前不能把 (7) 的典型条件热协方差等式直接搬到未加权的完整 iid 白场。(8)、(11) 和 (12) 是该白场中已有的物理读数。若 (5) 的固定强度比值、(7) 的真实同场跨体源 Langevin 响应，或 (8) 中扣除重复根的均方检验在严格记录上偏离其预测，即可排除对应的原等时高斯化。
