# 球方差靠近白噪声时的原尺度界

沿用原临界自由态与归一化窗。设 $A(R)=R^{-3}\operatorname{Var}\sum_{|x|\le R}\sigma_x$、$D(R)=[A(2R)+A(3R)]/[2A(R)]$。记 $H_R=\sum_zG(z)e^{-|z|^2/R^2}$，以 $G(z)e^{-|z|^2/R^2}/H_R$ 为概率，定义
$$
 m_R=E_R(|z|/R),\qquad h_R=E_R(|z|^2/R^2),\qquad b_R=b(1/R).
$$
两个量都是原模型位移的矩。以下结论不使用定量角向估计或探索性的严格异常幂界。需要的严格增长为 $H_R/R^{4/3}\to\infty$。[严格增长的原稿](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md)

## 第一位移矩及其两个尺度端点

对所有充分大的实数 $R$，
$$
 D(R)-1\asymp m_R,\qquad m_R^2\le h_R\le C m_R,\qquad
 R\,m_R^3h_R\longrightarrow\infty .                                  \tag{1}
$$
特别地 $R^{1/4}(D(R)-1)\to\infty$。结合已有热权二阶矩的 $R^{2/5}h_R\to\infty$，(1) 追踪两个在同一格距读取的量。

为证第一式，以 $K(v)=(1-3v/2+v^3/2)\mathbf1_{[0,1]}(v)$ 记球交叠核。由[球格点计数 (3)](ball-variance.md)，$D(R)-1$ 等于下式乘上下有常数界的正因子，加 $O(R^{-1})$：
$$
 H_R^{-1}\sum_z G(z)\,[K(|z|/(4R))+K(|z|/(6R))-2K(|z|/(2R))].
$$
方括号非负，在 $|z|\le R$ 上与 $|z|/R$ 可比，在支撑 $|z|\le6R$ 上以 $C|z|/R$ 为上界。内球承载各个固定正阶热矩的一份固定比例。确切地，$q(k)=G(ke_1)$ 非增，$q(|z|_1)\le G(z)\le q(|z|_\infty)$。在 $|z|>cR$ 用 $q(\lfloor cR/\sqrt3\rfloor)$ 作上界，向内取一个 $\ell^1$ 壳，位移与 $R$ 同阶且 $G(z)$ 至少为同一轴值，即可支付外面的加权和。相同估计适用于 $|z|\le6R$ 上的多项式权。由 $H_R\to\infty$ 及任何固定格点球的质量有限，$Rm_R\to\infty$，故上述计数误差可吸收。Jensen 给 $m_R^2\le h_R$，内球 $|z|/R\le1$ 及外壳比较给 $h_R\le C m_R$。[MMS 格点单调性，命题 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)

取 $R_-=C_0 Rm_R$ 与 $R_+=R/\sqrt{h_R}$，其中 $C_0>2$ 固定。当 $m_R$ 小时，Markov 界给至少一半热权质量落在 $|z|\le C_0 Rm_R$，所以 $H_{R_-}\asymp H_R$。在其他尺度，$m_R,h_R$ 距零有固定下界且一致有上界，以上均为固定倍比较。$R_-\to\infty$。正向比较 $H_{R_+}\asymp H_R$ 来自[轴向 Stieltjes 输运 (4)–(5)](axial-heat-comparison.md)。因此
$$
 (R/\sqrt{h_R})^{4/3}=o(H_R),\qquad H_R\le C(Rm_R)^2 .                \tag{2}
$$
第二式只用求和红外上界 $H_t\le Ct^2$。消去 $H_R$ 即得 (1)。若记录上有 $m_R=R^{-\gamma+o(1)}$, $h_R=R^{-\delta+o(1)}$，则 $\gamma\le\delta\le2\gamma$。令 $p_\pm$ 为 $\log H_R/\log R$ 的下、上极限，相同两端比较还给
$$
       p_-(1+\delta/2)\le p_+(1-\gamma).
$$

## 确切格距之间的输运

若 $s\ge1$，有
$$
 m_{sR}\le C\min\{1,\ m_R/s+s^2 h_R\}.                                 \tag{3}
$$
在 $|z|\le R$ 内，变动热权的代价至多常数，位移权重缩小 $s$ 倍。在 $|z|>R$ 上，
$$
 (|z|/(sR))e^{-|z|^2/(sR)^2}
 \le C\,[e^{-|z|^2/(2sR)^2}-e^{-|z|^2/R^2}].
$$
该标量不等式来自 $|z|/R>1$、$2s\ge2$，并把一次多项式吸收到较宽的高斯中。若 $s^2h_R\le1$，积分已知的 $h_{vR}\le C v^2 h_R$，用 $\partial_{\log R}\log H_R=2h_R$，得到 $H_{2sR}-H_R\le Cs^2 h_R H_R$。其余情况由 $m_{sR}\le C$。反向若 $0<s\le1$，热权额外倾斜随 $|z|$ 递减，故 $m_{sR}\le m_R/s$。这些不等式与 (1) 一起可直接在两端改用原球观测量 $D-1$。

例如在 $h_R/m_R\to0$ 的一列原半径上，取实际半径 $S=R(m_R/h_R)^{1/3}$，则
$$
 \frac{D(S)-1}{D(R)-1}\le C(h_R/m_R)^{1/3}\longrightarrow0 .           \tag{4}
$$
这个分支本身已迫使白噪声与既有非零无接触切线共存，因为 $m_R^2\le h_R$。式 (4) 还在更晚的指定半径给出严格变小的可观测量。模型是否进入该分支未定。

## 同尺度的四点代价

记 $B_R=3-E X_{1/R}(\psi)^4$。对实际 Ising 源，原窗及任一固定紧支光滑源的非高斯误差满足
$$
 B_R\le C_\psi m_R h_R,\qquad
 \big|E e^{it X_{1/R}(f)}
       - e^{-t^2\operatorname{Var} X_{1/R}(f)/2}\big|
          \le C_{f,t}m_R h_R .                                         \tag{5}
$$
同样适用于每个固定偶阶混合矩与其按真实协方差配对的表达之差。证明沿用[四源电流界与生成树积分 (2)–(5)](white-endpoint.md)。写 $\mu=R^{-3}\,\mathrm{count}$ 于 $R^{-1}\mathbb Z^3$，$p(y)=R^3G(Ry)\mathbf1_{|y|\le L}/H_R$，其中 $L$ 由源的支撑直径固定。该证明给出的非高斯代价为 $C_f(\int p^{2/3}d\mu)^3$。取 $W(y)=1+|y|/m_R+|y|^2/h_R$，有 $\int pW\,d\mu\le C_L$，故 Hölder 给出 $(\int p^{2/3})^3\le C_L\int W^{-2}d\mu$。在连续径向积分中，按 $r=m_R$ 与 $r=h_R/m_R$ 切开。三个区间的贡献分别以 $C m_R^3$、$C m_R^2(h_R/m_R)$、$C h_R^2/(h_R/m_R)$ 控制。$m_R^2\le h_R$。格点版径向和对单调权函数至多为对应的常数倍积分加 $C R^{-3}$，后者由 $Rm_R\to\infty$ 吸收。固定 $\psi$ 的重校准使用 $b_R^{-2}\asymp R^3H_R$，于是得到 (5)。

因此相对于实际二点配对的误差是 $O((D(R)-1)h_R)$。对一对晚格距，比较两个原源的完整特征函数时，两端按 (5) 付出的误差相加，中间只余该源的原方差差。若两端都趋近白噪声，这也区分了方差形状的偏移和四阶以上的修正。
