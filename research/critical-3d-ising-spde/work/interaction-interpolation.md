# 改变相互作用后的格点随机量子化

2026-11-30，作者推导。在原临界最近邻 Ising 上加一张正相互作用网，取其平衡态后撤去这张网，运行原来的格点 Langevin 扩散。下文给出撤去耦合后的有界非高斯检验与原 Binder 缺口的双边比较。若新增相互作用具有通常 Ising–Kac 标度的强度，同一初态和同一有限程噪声下的两条完整扩散路径可以渐近完全区分。剩余问题是磁化等低频投影的比较。模型和归一化采用[题面](../input/problem.md)。

## 具有共同噪声的扩散

先取有限自由盒，原耦合矩阵取 \(J_{xy}=\beta_c\mathbf1_{x\sim y}\)。沿用格点与键的矩阵 \(Q\)，令 \(B=Q^{\mathsf T}Q\)，其非对角部分为 \(J\)。记 \(C=B+K\)，\(K\) 为对称矩阵。取足够大的固定格点辅助噪声系数，使 \(B,C\) 的谱都在固定区间 \([b_-,b_+]\subset(0,\infty)\)。下文的耦合行和有一致上界。对于仅涉及路径的结论，\(K\) 可以带符号。物理自旋能量中对角线贡献常数。[原局域扩散与矩阵因子](lattice-langevin.md)

用同一个噪声协方差 \(2B\) 定义
\[
 dp_t=[-BC^{-1}p_t+B\tanh p_t]\,dt+\sqrt{2B}\,dW_t,\qquad
 \rho_C(dp)\ \propto\ e^{-p^{\mathsf T}C^{-1}p/2}\prod_i2\cosh p_i\,dp .
 \tag{1}
\]
扩散对 \(\rho_C\) 可逆。给定 \(p\)，各自旋独立且均值为 \(\tanh p_i\)。反过来，先抽相互作用为 \(J+K\) 的物理自旋，再取 \(p=C\sigma+N(0,C)\)，得到同一联合律。两式由平方完成直接给出。\(C=B\) 时，(1) 恰为原局域扩散在 \(p=Q^{\mathsf T}z\) 下的投影，噪声可写成 \(\sqrt2 Q^{\mathsf T}dW^{\rm row}\)。以下两个实验都从 \(\rho_C\) 出发。记 \(P_C\) 为持续运行 (1) 的路径律，\(P_{\rm rel}\) 为时间零将 \(C\) 换回 \(B\) 后的路径律。

两漂移之差精确为 \(KC^{-1}p\)。写 \(G_1=\mathbb E_{J+K}\sigma\sigma^{\mathsf T}\)，在 \([0,T]\) 上有
\[
 \mathcal H(P_C\mid P_{\rm rel})
 =\frac{T}{4}\operatorname{Tr}\!\left[B^{-1}K(C^{-1}+G_1)K\right].
 \tag{2}
\]
Girsanov 公式的二次项为 \(\tfrac14\int_0^T |B^{-1/2}KC^{-1}p_t|^2dt\)。平稳性和条件高斯表示将其期望化成 (2)。在任一有限盒，两漂移全局 Lipschitz 并至多线性增长，先在离开有界球前用 Girsanov，再用两扩散的非爆炸性去掉停止。式中初态熵为零。\(P_{\rm rel}\) 使用真实最近邻漂移，其起点是可指定的增强平衡态。

## 四点函数随耦合的传递

本节要求 \(K_{ij}\ge0\)。设 \(G_t\) 为相互作用 \(J+tK\) 的零场二点函数，\(G=G_0\)，记 \(\mathcal B_t=-\kappa_{4,t}\)、\(\mathcal U_t=\kappa_{6,t}\) 为作用在探针上的多线性形式。两个张量逐元非负，\(\mathcal B_t\) 和 \(G_t\) 逐元单调递增，可包括重根。这些是已有的 Ising 符号及耦合单调性。下文另外处理会变动的方差分母。[Camia–Jiang–Newman 的定理](https://arxiv.org/abs/2207.12247) · [修正后的定理 1 和注 1](https://arxiv.org/html/2611.09151v1)

有限图压力 \(F(h)=\log Z_{J+tK}(h)\) 满足 \(\partial_tF=\frac12\sum K_{ij}(F_{ij}+F_iF_j)\)。在零场取二阶与四阶外场导数，得到
\[
 \begin{aligned}
 \dot G_t(x,y)&=(G_tKG_t)_{xy}
      -\tfrac12\sum_{ij}K_{ij}\mathcal B_t(x,y,i,j),\\
 \partial_t\mathcal B_t(a_1,a_2,a_3,a_4)
     &=\sum_{m=1}^4\mathcal B_t(a_1,\ldots,KG_ta_m,\ldots,a_4)
       -\tfrac12\sum_{ij}K_{ij}\mathcal U_t(i,j,a_1,a_2,a_3,a_4).
 \end{aligned} \tag{3}
\]
槽位中的格点表示单位探针。给每条腿解终值问题 \(\dot a_t=-KG_ta_t,\ a_1=a\ge0\)。反向迭代给 \(a_t\ge0\)，且
\[
 \mathcal B_0(a_0^{\otimes4})-\mathcal B_1(a^{\otimes4})
     =\tfrac12\int_0^1\sum_{ij}K_{ij}\mathcal U_t(i,j,a_t^{\otimes4})\,dt\ \ge0.
 \tag{4}
\]

若原协方差和给定探针满足逐点条件
\[
                           KGa\le q a,\qquad 0\le q<1,                 \tag{5}
\]
则 \(G_t\le G(I-tKG)^{-1}\) 逐元成立。事实上 \(Z_t=G(I-tKG)^{-1}\) 解 \(\dot Z_t=Z_tKZ_t\)，而 \(Z_t-G_t\) 的方程具有非负源项和两侧非负的系数矩阵，可用变常数公式。对有限连通原图及非零 \(a\)，\(Ga\) 处处正，(5) 使 \(K\) 的非零行都在 \(\{a>0\}\) 内。在此处用 \(a\) 的加权上确界范数得 \(\rho(KG)\le q\)，其余行对谱仅添零。于是 \(KG_t\le KG(I-tKG)^{-1}\)。右侧各时刻的矩阵互相交换，反向迭代或直接积分得 \(a_0\le(I-KG)^{-1}a\le a/(1-q)\)。

写 \(V_t=a^{\mathsf T}G_ta,\ D_t=\mathcal B_t(a^{\otimes4})/V_t^2\)。已有的逐元单调性、(4) 及 \(V_0\le V_1\le V_0/(1-q)\) 给出
\[
                  (1-q)^2D_0\ \le D_1\ \le (1-q)^{-4}D_0.            \tag{6}
\]
估计允许任意秩、任意作用距离和任意多条新边。即使限定平移和立方对称的反射正相互作用，也不能普遍把 (6) 替换成 \(D_1\) 的单调性。例如在边长至少 6 的偶数立方环面，从独立自旋起步，探针在原点取 4，在六个最近邻和八个 \((\pm1,\pm1,\pm1)\) 上取 1，其余取零。若全部无序对加同样的 \(t\)，则 \(D'_0=-42/25\)。若只给所有最近邻加 \(t\)，则 \(D'_0=128/75\)。两值来自独立自旋下的单边导数 \(8a_i a_j[V_0(a_i^2+a_j^2)-\sum_x a_x^4]/V_0^3\)。全连接核在每个反射面上的跨面项是两个半区磁化的乘积。例子只检验无条件的归一化单调性。

## 撤去耦合后的磁化读数

取题面 \(a_x=\varphi(x/R)/\sqrt{V_R}\) 及 \(\chi_r=\sum_{|x|_\infty\le r}G(0,x)\)，此处 \(G\) 在 \(\chi_r\) 中取原无限体积值。把 \(K\) 的两个端点都限制在 \(\varphi\ge m>0\) 的一个固定比例立方窗中。若其行和至多 \(\lambda=k/\chi_R\)，则 \(KGa\le C_\varphi k a\)，可取 \(k\) 使 (5) 成立。这来自固定倍尺度的 \(\chi_{cR}\le C_c\chi_R\) 及 \(Ga\le\|\varphi\|_\infty\chi_{cR}/\sqrt{V_R}\) 在该窗的估计。自由盒的原二点函数受无限体积值控制。每个 \(R\) 先穷竭自由盒，下文针对轨迹的统一不等式可取上下极限。[方差和固定倍尺度比较](slow-force-response.md)

若 \(K_{ij}\le C\lambda/\ell^3\)、\(K_{ij}=0\) 于 \(|i-j|_\infty>\ell\)，其中 \(1\le\ell\le C R\)，(2) 给
\[
 \mathcal H(P_C\mid P_{\rm rel})\le C_q T
       \big[\operatorname{Tr}K^2+\operatorname{Tr}(KGK)\big]
     \le C_{q,\varphi}T\,\frac{R^3\chi_{2\ell}}{\chi_R^2\ell^3}.
 \tag{7}
\]
为得第一界，对每个非负列 \(v=Ke_i\) 使用 \(v^{\mathsf T}G_1v\le v^{\mathsf T}G(I-KG)^{-1}v\le v^{\mathsf T}Gv/(1-q)\)。第二个不等式来自对称矩阵 \(G^{1/2}KG^{1/2}\) 的最大特征值不超过 \(q\)。每列在原协方差下的方差至多 \(C\lambda^2\chi_{2\ell}/\ell^3\)，总列数为 \(O(R^3)\)。特别地，\(\ell\asymp R\) 时完整路径的总变差至多 \(C\sqrt{T/\chi_R}\)。在既有的 \(\chi_R\gtrsim R^{3/2}\) 记录上取 \(\ell\asymp R^{1/4}\)，由通常红外界 \(\chi_{2\ell}\le C\ell^2\) 得完整路径的总变差至多 \(C\sqrt{T/\ell}\)。这两项均直接估计释放后的真实路径。

令 \(m_{\rm rel}(h,T)\) 为从 \(P_{\rm rel}\) 的 \(p_T\) 条件抽取物理自旋后 \(\cos(h a\cdot\sigma)\) 的期望，设 \(L_{\rm rel}(T)=m_{\rm rel}(h,T)^4-m_{\rm rel}(2h,T)\)。选固定 \(h>0\) 足够小，仅依赖 \(q\)。写 \(L_C\) 为在 \(\rho_C\) 平衡下的同一读数。则在充分大的自由盒中
\[
 c_{q,h}D_R-o_\Lambda(1)\le L_C\le C_{q,h}D_R+o_\Lambda(1),\qquad
 |L_{\rm rel}(T)-L_C|\le
 C_{q,\varphi}\sqrt{\frac{T R^3\chi_{2\ell}}{\chi_R^2\ell^3}}.        \tag{8}
\]
这里 \(o_\Lambda(1)\) 对每个固定 \(R\) 取极限。为说明第一式，把平衡特征函数记作 \(m(h)\)。正探针的 Lee–Yang 乘积给
\[
 4\log m(h)-\log m(2h)
 =\sum_j\sum_{n\ge2}\frac{4^n-4}{n}(h/\zeta_j)^{2n},
 \quad 2\sum_j\zeta_j^{-2}=V_1,\quad 12\sum_j\zeta_j^{-4}=\mathcal B_1(a^{\otimes4}),
\]
其中 \(\zeta_j\) 是正实特征零点。因 \(V_1\le 1/(1-q)\)，取 \(4h^2\sup\zeta_j^{-2}\le1/4\)，上式与 \(h^4\mathcal B_1(a^{\otimes4})\) 同阶，且 \(m(2h)\) 有统一正下界。结合 (4)–(6) 即得第一式。第二式用 Pinsker 及取条件自旋后的总变差收缩。该检验在任何中心高斯律上为零，完全由有界读数构成。[已有的原磁化 Lee–Yang 乘积](magnetic-tail.md)

在宏观半径 \(\ell\asymp R\) 还有更长的读数时窗。要求 \(K\) 同时半正定、逐元非负，并取足够小的固定 \(k\)。例如可在窗内取 \(K=\lambda\mathbf1_Q\mathbf1_Q^{\mathsf T}/|Q|\)。对满足同样点态上界的任意秩半正定 \(K\)，有
\[
                          |L_{\rm rel}(T)-L_C|\le C_{h,\varphi}T/\chi_R.
 \tag{9}
\]
证明令 \(H=d\rho_C/d\rho_B\)，\(z=B^{-1}p=\sigma+\xi\)，其中在 \(\rho_B\) 下 \(\xi\sim N(0,B^{-1})\) 独立于 \(\sigma\)。由 \(0\preceq B^{-1}-C^{-1}\preceq B^{-1}KB^{-1}\)，得 \(H\le e^{z^{\mathsf T}Kz/2}\)。有 \(\mathbb E_{\rho_B}H^4\le C\)。具体地，\(2z^{\mathsf T}Kz\le4\sigma^{\mathsf T}K\sigma+4\xi^{\mathsf T}K\xi\)，自旋指数逐项由同协方差高斯的 Wick 矩上盖，因其展开系数非负。两次高斯积分的行列式均受控，因 \(\|G^{1/2}KG^{1/2}\|\le q\)、\(\|B^{-1/2}KB^{-1/2}\|\le b_-^{-1}\lambda\) 可取至多 \(1/16\)，而 \(\operatorname{Tr}(KG)=O(1)\)、\(\operatorname{Tr}K=O(\lambda)\) 由 \(\ell\asymp R\) 的点态界直接得到。[Ising 的 Wick 矩上界](https://arxiv.org/abs/1912.07973)

又 \(\nabla\log H=C^{-1}Kz\)。逐行的正探针四阶矩界及独立高斯部分给 \((\mathbb E|Kz|^4)^{1/2}\le C[\operatorname{Tr}(KGK)+\operatorname{Tr}K^2]\le C/\chi_R\)。由 Schwarz，原扩散的能量 \(\mathcal E_B(H,H)=\rho_B[\nabla H^{\mathsf T}B\nabla H]\le C/\chi_R\)。给定 \(p\) 的余弦条件期望 \(F_h(p)=\Re\prod_i[\cos(ha_i)+{\rm i}\tanh(p_i)\sin(ha_i)]\) 满足 \(|\partial_i F_h|\le h a_i\)。因此 \(\mathcal E_B(F_h,F_h)\le C_h\sum_i a_i^2\le C_h/\chi_R\)。对原半群 \(P^B_T\) 用谱定理，\(|\langle H,(P^B_T-I)F_h\rangle_{\rho_B}|\le T\sqrt{\mathcal E_B(H,H)\mathcal E_B(F_h,F_h)}\)。再处理 \(2h\) 即得 (9)。在 \(\chi_R\gtrsim R^{3/2},\ D_R\gtrsim R^{-2/5}(\log(2+R))^{-7/5}\) 的已有记录上，原漂移撤去额外耦合后直至 \(T=R\)，该读数仍保留 \(cD_R\)。幅度下界继承自原模型，随时间的误差界由 (9) 给出。[原尺度和缺口](langevin-response.md)

## 真正 Kac 强度的路径分辨

若 \(K\) 在内窗的行和有固定正下界，作用半径 \(\ell=o(R)\)，则在更小的正平台内 \(KGa/a\ge c\chi_{c'R}\to\infty\)。反向腿的第一次迭代已给 \(a_0\ge a+KGa\)，故通过共同增强模型的 (4) 在此处付出发散倍数。实际路径还有更强的区分。可以直接允许 \(K=C-B\) 带符号，保持前述统一谱界。设 \(H_K=\operatorname{Tr}K^2\)，有
\[
    \|P_C-P_{\rm rel}\|_{\rm TV}
       \ge 1-C_0\big(e^{-c_0 H_K}+e^{-c_0 T H_K}\big).                \tag{10}
\]
给定时刻的平衡自旋，\(X=B^{-1/2}KC^{-1}p\) 为高斯向量，均值可任意，协方差 \(S=B^{-1/2}KC^{-1}KB^{-1/2}\) 满足 \(\operatorname{Tr}S\ge cH_K,\ \|S\|\le C\)。对固定小 \(s>0\)，\(\mathbb E[e^{-s|X|^2}\mid\sigma]\le\det(I+2sS)^{-1/2}\le e^{-cH_K}\)。因而 \(|X|^2<c'H_K\) 的概率至多 \(e^{-c''H_K}\)。由平稳性及 Markov 界，[0,T] 中满足此例外的时间超过一半的概率至多 \(2e^{-c''H_K}\)。在 \(P_C\) 下，\(\log(dP_C/dP_{\rm rel})=M_T+\langle M\rangle_T/2\)，其中 \(\langle M\rangle_T=\tfrac12\int_0^T|X_t|^2dt\)。指数局部鞅的上鞅界给 \(\mathbb P_C(M_T<-\langle M\rangle_T/4,\ \langle M\rangle_T\ge m)\le e^{-m/32}\)。故对适当的 \(c_1>0\)，似然比大于 \(e^{c_1 T H_K}\) 的事件在 \(P_C\) 下概率满足 (10) 右侧，在 \(P_{\rm rel}\) 下至多 \(e^{-c_1 T H_K}\)。调整常数即得 (10)。

在边长 \(\asymp R\) 的周期盒上，具有通常归一化的光滑 Kac 核行和 \(\asymp1\)，每个内点附近 \(O(\ell^3)\) 个系数具有典型大小 \(\ell^{-3}\)。将它加至原作用给 \(H_K\asymp R^3/\ell^3\)。直接用它替换最近邻相互作用，给 \(H_K\asymp R^3\)，因为每个格点的原最近邻键具有固定强度。Grazieschi–Matetski–Weber 的定理 2.3 用 \(\ell=\gamma^{-1}\)、\(R\asymp\gamma^{-4}\)、微观时间倍率 \(\gamma^{-6}\)，在周期域上对满足初态收敛假设的 Kac 自旋 Glauber 动力学证明了重整化的动态 \(\Phi^4_3\) 极限。其温度围绕平均场值调节。式 (10) 比较的是 (1) 中两种物理平衡态的随机量子化，其有限程噪声完全相同。它说明在这项共同噪声比较中，全轨迹在 \(T H_K\to\infty,\ H_K\to\infty\) 时可被分辨。原模型连续场的目标仍取无限体积自由态和精确的最近邻 \(\beta_c\)。将 Kac 动力学的结果迁移过来，尚需控制非线性磁化投影在这一发散代价下的误差，或在 (5) 的弱耦合窗内独立取得 (8) 的尺度一致正下界。[Ising–Kac 的定理 2.3 与尺度 (2.18)](https://link.springer.com/article/10.1007/s00440-024-01316-x)

## 真正 Kac 替换下的低频路径

在上述周期比较中，可利用不改变物理自旋的对角常数，使 \(B\mathbf1=C\mathbf1=b\mathbf1\)，从而 \(K\mathbf1=0\)。记 \(n=|\Lambda|\)、\(u=\mathbf1/\sqrt n\)、\(S_t=u^{\mathsf T}p_t\)、\(m(p)=u^{\mathsf T}\tanh p\)。两扩散给定全构型的投影漂移都等于 \(-S+b\,m(p)\)，投影噪声方差率同为 \(2b\)。设 \(\widehat m_*(t,\omega)\) 为在相应路径律下给定 \(S_{[0,t]}=\omega_{[0,t]}\) 的 \(m(p_t)\) 条件均值。观测过滤中的布朗新息以及一维 Girsanov 给出精确式
\[
 \mathcal H(P_C^S\mid P_{\rm rel}^S)
   =\frac b4\int_0^T\mathbb E_C
      [\,|\widehat m_C(t,S)-\widehat m_{\rm rel}(t,S)|^2\,]\,dt .
 \tag{11}
\]
两初始观测律相同。在任一有限图，预测项有界。具体可先将两条标量路径律各自相对同初态的 \(dS=-Sdt+\sqrt{2b}\,dW\) 写出密度，再取对数比。这样全路径熵中的逐点线性漂移代价已经精确消去，剩下的是两次对真实非线性漂移的历史预测。

任取实单位向量 \(v\)，写 \(E_K=\operatorname{Tr}[K(C^{-1}+G_1)K]\)、\(e_v=v^{\mathsf T}K(C^{-1}+G_1)Kv\)。同一两条实际路径在单个线性读数 \(v^{\mathsf T}p\) 上满足
\[
 \mathcal H(P_C^{v^{\mathsf T}p}\mid P_{\rm rel}^{v^{\mathsf T}p})
       \le c\,[T e_v + T^3 e^{cT} E_K].                               \tag{12}
\]
为证 (12)，让增强平稳扩散 \(p\) 与辅助过程 \(q\) 从同一初态、用同一噪声演化。给 \(q\) 的原漂移 \(b_B(q)=-q+B\tanh q\) 加 \(v\,d_t\)，取 \(d_t=v^{\mathsf T}[b_C(p)-b_B(q)]\)，其中 \(b_C\) 为 (1) 的漂移。则 \(v^{\mathsf T}q=v^{\mathsf T}p\) 始终成立。差 \(\delta=p-q\) 的导数为 \((I-vv^{\mathsf T})[b_B(p)-b_B(q)+KC^{-1}p]\)。原漂移的 Lipschitz 常数统一，且增强平衡下 \(\mathbb E|KC^{-1}p|^2=E_K\)。故 \(\mathbb E|\delta_t|^2\le t^2e^{ct}E_K\)，进而 \(\mathbb E d_t^2\le c(e_v+t^2 e^{ct}E_K)\)。在驱动布朗路径上撤去 \(v\,d_t\) 的熵代价至多 \(\tfrac14(v^{\mathsf T}B^{-1}v)\int_0^T\mathbb E d_t^2dt\)。可在 \((p,q)\) 的有界球内停止，改测度后两过程的联合漂移仍至多线性增长，故可去停止。改测度后的 \(q\) 遵循原最近邻扩散；投影及数据处理给 (12)。

取真正 Kac 核替换最近邻核，保留前述行和匹配和周期域，\(n\asymp R^3\)。由于 \(K\) 的绝对行和一致有界，\(E_K\le Cn\)，由 \(|(K\sigma)_x|\le C\) 和 \(\operatorname{Tr}K^2\le Cn\) 即得。常数模有 \(e_u=0\)。对周期盒内固定非零光滑探针的格点采样，除以其 \(\ell^2\) 范数得到 \(v\)。核对称且行和为零，二阶 Taylor 展开给 \(\|Kv\|_2\le C(\ell/R)^2\)，故 \(e_v\le C(1+n)(\ell/R)^4\)。若选 \(v\) 为 \(B^{-1}\) 作用在该采样上的单位归一化，结论也成立，因为两个平移不变矩阵可交换，且 \(B,B^{-1}\) 的算子范数一致受控。这样可读原扩散的线性磁化坐标 \(a^{\mathsf T}B^{-1}p\)，在原平衡态中它是 \(a\cdot\sigma\) 加独立高斯噪声。

在真正的 \(\ell\asymp R^{1/4}\) 标度有 \(e_v=O(1)\)。例如取微观时钟 \(T=n^{-1/2}\)，(10) 给完整两轨迹的总变差趋于一，(12) 给上述整个标量时间记录的总变差至多 \(C n^{-1/4}\)。此比较从给定的 Kac 平衡态释放并观察有限周期图，已在原始强度下消掉一个发散的全路径代价。时窗收缩，推广到 \(\Phi^4_3\) 宏观时间仍须控制 (11) 中两份非线性漂移的预测误差。
