# 自然尺度圆扩散的三阶磁化恢复力

2026-11-30，作者推导。在原最近邻临界 Ising 的光滑圆扩散中，正弦三次方恰能从一阶磁腿与三阶 Hermite 的物理时间斜率中消去全部同站四阶接触。把硬自旋的三阶多项式逐站化简后，还有更精确的闭合。扣去一枚由单点自由删域决定的线性反项，任何光滑的单站加法测试都有严格为零的瞬时 Dirichlet 配对。两份三阶测试之间剩余的能量则等于各单点删域中**真实磁化平方的方差**的正加权和。这给出原 Binder 的零时间测量。若改为按各站自己的二次变差取样，整份未来磁化有另一个精确公式，在对数时钟上出现可求值的独立高斯噪声。[圆表示、端口配矩与物理扩散](rotor-spin-diffusion.md)

## 一次分部积分与三次圆谐波

取原有限自由图，\(\mu\) 为原零场自旋律。用圆扩散的平衡律 \(\pi\)，写 \(\sigma_i=\operatorname{sgn}\sin(2\pi w_i)\)、\(X_i=A\sin(2\pi w_i)\)、\(A=\pi/2\)、\(k=4\pi^2\)。用 \(H=-\sum_i c_i\partial_i^2\) 表示物理正生成元，\({\cal E}(f,g)=\langle Hf,g\rangle_\pi\)。记 \(m_2=A^2/2,\ m_4=3A^4/8\)，这是均匀圆相位的第二、四矩。源 \(a\ge0\) 按 \(Y=\sum_i a_i\sigma_i\)、\(\mu Y^2=1\) 归一，\(Z=\sum_i a_iX_i,\ v=\pi Z^2\)，\(D=3-\mu Y^4\)。记 \(Y_{-i}=\sum_{j\ne i}a_j\sigma_j,\ v_i=\mu_{-i}Y_{-i}^2,\ \ell_i=1-v_i,\ r_i=\pi c_i\)，其中 \(-i\) 指真实自由删点图。统一椭圆性给 \(r_i\asymp1\)。

因为 \(\pi c_i\) 撤去了 \(i\) 的所有入射边因子，在任意可积 \(f\) 上有
\[
 \pi[c_i f(w)]=r_i\int_0^1 E_{\pi_{-i}} f(u,w_{-i})\,du .             \tag{1}
\]
这同时校准恢复力 \(HX_i=kc_iX_i\) 及瞬时噪声系数 \(c_i(\partial_iX_i)^2=k c_i(A^2-X_i^2)\)。从 \(\langle H(b\cdot X),Z^3-3vZ\rangle\) 直接沿每枚 \(i\) 用 (1)，删域中软方差为 \(v_i+(m_2-1)\sum_{j\ne i}a_j^2\)，故
\[
 -\frac1k{\cal E}(b\cdot X,Z^3-3vZ)
   =3m_2\sum_i r_i b_i a_i(\ell_i-a_i^2)
                   +(3m_2^2-m_4)\sum_i r_i b_i a_i^3 .               \tag{2}
\]
由 GKS，\(\ell_i\ge a_i^2+2a_i\sum_{j\ne i}a_jG_{ij}\)。因此 \(b\ge0\) 时右边两项均非负。在 (1) 中给 \(Z^3-3vZ\) 求一次导数，也可从乘性噪声一侧得到同一式子。

取第三谐波 \(X_i^{(3)}=3A\sin(6\pi w_i)\)，以及
\[
 P_i=(9X_i-X_i^{(3)})/8=\tfrac32 A\sin^3(2\pi w_i),\qquad
 H P_i=9k c_i(P_i-X_i).
\]
两种磁腿在给定全部符号后均值仍是 \(\sigma_i\)。在均匀圆上 \(\int X^{(3)}X=0\)、\(\int X^{(3)}X^3=-m_4\)。结合 \(3m_2^2-m_4=m_4\) 得到完全消去同站接触的原物理斜率
\[
 -{\cal E}(b\cdot P,Z^3-3vZ)
             =\tfrac{27}{8}k m_2\sum_i r_i b_i a_i(\ell_i-a_i^2).
                                                                         \tag{3}
\]
这里 \(P_i\) 在符号交界面上导数也为零。由端口对一、三次矩的匹配，\(P_i-X_i\) 在给定全部外部连续相位后均值为零。其实际系数 \(c_i(P_i-X_i)\) 的平稳 Poisson 原函数却是 \(P_i/(9k)\)，与原磁化有长程二点。

## 精确的硬三阶测试

对多线性函数 \(p(\sigma)\)，\(p^X\) 表示把各 \(\sigma_i\) 换成 \(X_i\)，先在硬立方体上使用 \(\sigma_i^2=1\) 化简。令 \(p(\sigma)=Y^3-3Y\)，即
\[
 p^X=6\sum_{i<j<l}a_ia_ja_l X_iX_jX_l
          +\sum_i(3a_i\|a\|_2^2-2a_i^3-3a_i)X_i .
\]
添加第二种光滑磁腿
\[
 \Gamma_i=m_2^{-1}X_i+(1-m_2^{-1})X_i^{(3)} .
\]
它在每个符号半圆的均值为该符号，\(\Gamma_iX_i\) 的半圆均值为一。后者是 \(X_i\) 的至多四次偶多项式，端口已有的四阶配矩足够。在任意两份多线性函数上逐站展开，因此有
\[
       \langle f^\Gamma,g^X\rangle_\pi=E_\mu[fg],\qquad
       \langle a\cdot\Gamma,p^X\rangle_\pi=-D .                       \tag{4}
\]
所有重合站点也已纳入。对 Dirichlet 型还可逐站利用 (1) 及 \(\int\Gamma'X'=k\int\Gamma X=k\)。令 \(\partial_i^{\rm d} f=[f(\sigma_i=+1)-f(\sigma_i=-1)]/2\)，精确有
\[
 {\cal E}(f^\Gamma,g^X)
       =k\sum_i r_i\,E_{\mu_{-i}}
              [(\partial_i^{\rm d} f)(\partial_i^{\rm d} g)] .          \tag{5}
\]
两侧都是有限图上的真实读数。圆上 \({\cal E}(f^\Gamma,g^X)\) 可由 \(-\partial_t\langle e^{-tH}f^\Gamma,g^X\rangle|_{0+}\) 得到。右侧使用删域自由态，不需要给其余站点施加随机磁场。

式 (5) 还识别了一个真正的原硬自旋动力学。写 \(h_i=\sum_j J_{ij}\sigma_j\)、\(d_i^J=\prod_{e\ni i}\cosh J_e\)，令 \(H_{\exp}\) 为每次只翻一枚自旋、翻转率
\[
        k_i(\sigma)=\tfrac12 k c_0 d_i^J e^{-\sigma_i h_i}
\]
的可逆正生成元。则对**全部布尔读数**有
\[
       \langle f^\Gamma,Hg^X\rangle_\pi
                      =\langle f,H_{\exp}g\rangle_\mu .                \tag{5a}
\]
确实，由原符号测度的入射因子及其配分函数归一，\(r_i\,d\mu_{-i}=c_0 d_i^J(\cosh h_i)^{-1}\,d\mu^{\rm marg}_{-i}\)，右端边际取自未删图。给定其余自旋，在硬翻转 Dirichlet 型中条件平均 \(2k_i(\sigma)\)，正得 \(k c_0 d_i^J/\cosh h_i\)。这也等价于以速率 \(k c_0 d_i^J\cosh h_i\) 按原条件 Gibbs 核重抽。

二阶时间导数已经可以辨别两种动力学。在只有一条耦合 \(J>0\) 原边 \(ij\) 的自由图上令 \(\theta=\tanh J\)。硬方程是 \(H_{\exp}\sigma_i=k c_0(\sigma_i-\theta\sigma_j)/(1-\theta^2)\)。由 (1) 的两站版本及实际 \(H\Gamma_j\) 可算得
\[
 \begin{split}
 \langle H_{\exp}\sigma_j,H_{\exp}\sigma_i\rangle_\mu
     &=-k^2c_0^2\theta/(1-\theta^2),\\
 \langle H\Gamma_j,HX_i\rangle_\pi
     &=k^2c_0^2\iint
       \frac{X_i[\,m_2^{-1} X_j+9(1-m_2^{-1})X_j^{(3)}\,]}
                  {1+\theta H_{i,e}(w_i)H_{j,e}(w_j)}\,dw_i\,dw_j .
 \end{split}                                                          \tag{5b}
\]
取构造中允许的精确配矩平滑端口，其变化区间长度趋零，则 \(H_{i,e}\to\sigma_i\) 于 Haar 测度下依概率。分母有统一正下界，第二式趋于第一式的 \(9-8/m_2\) 倍。因 \(m_2=\pi^2/8>1\)，取足够小而严格正的变化区间即得不相等，可固定 \(J=\beta_c\)。这两种物理时钟在布尔观测上的精确识别限于 (5a) 的初始斜率。

特别地，\(\partial_i^{\rm d}p=3a_i(Y_{-i}^2-1)+a_i^3\)。置 \(A_i=a_i(a_i^2-3\ell_i)\)，并令 \(p_\perp(\sigma)=p(\sigma)-\sum_i A_i\sigma_i\)。则
\[
 \begin{split}
 {\cal E}\big(\textstyle\sum_i f_i(w_i),\,p_\perp^X\big)&=0
                      &&\text{对任意光滑单站函数 } f_i,\\
 {\cal E}(f^\Gamma,p_\perp^X)
    &=3k\sum_i r_i a_i\operatorname{Cov}_{\mu_{-i}}
                           (\partial_i^{\rm d}f,Y_{-i}^2).
 \end{split}                                                          \tag{6}
\]
第一行把积分分部的本站因子写作 \(\int f_i'X'\)，其余因子正好是 \(E_{\mu_{-i}}\partial_i^{\rm d}p_\perp=0\)。因此选择更高谐波、带符号的单站测试或另一种共同面迹也不能在这一瞬时配对中留下额外单站部分。未减反项时，对 \(b_i\ge0,\ \sum_i r_i a_i b_i>0\) 有
\[
 \frac{-{\cal E}(b\cdot\Gamma,p^X)}{{\cal E}(b\cdot\Gamma,Z)}
  =\frac{\sum_i r_i b_i a_i(3\ell_i-a_i^2)}{\sum_i r_i b_i a_i}
  \le 3\max_{a_i>0}\ell_i .                                           \tag{7}
\]
在方差归一的体探针，右端是 \(O_\varphi(\chi_R/R^3)\)。具体地，删去本站对方差的损失至多为 \(2a_iF_i+a_i^2+C\sum_{e\ni i}\operatorname{Cov}_{\mu}(Y^2,\sigma_e)\)，\(F=Ga\)。可先把本站源撤去，再沿至多六条键恢复耦合；两源电流不相交权为非负，真空配分比由有限能量控制。对删掉本站源的温导用逐项 GKS 上盖于完整 \(Y\) 的温导。每条热键再用两条交叉磁腿的 Lebowitz 上界及 \(\|Ga\|_\infty\le C_\varphi\sqrt{\chi_R/R^3}\)。这给 (7) 的体积一致上界。[单站删点和原热键温导的比较](palm-thermal-saturation.md) · [体源的二点归一](source-geometry.md)

三个相异站点 \(i,j,l\) 提供下一项真实响应。对 \(f=\sigma_i\sigma_j\sigma_l\)，(6) 的三项都是非负的删域热键协方差，所测两站不必相邻。对整份三阶测试取 \(f=p_\perp\)，得
\[
 \frac{{\cal E}(p_\perp^\Gamma,p_\perp^X)}
             {9k\sum_i r_i a_i^2}
    =\frac{\sum_i r_i a_i^2\operatorname{Var}_{\mu_{-i}}(Y_{-i}^2)}
             {\sum_i r_i a_i^2}
    =\frac{\sum_i r_i a_i^2(2v_i^2-d_i)}{\sum_i r_i a_i^2},
 \quad d_i=3v_i^2-E_{\mu_{-i}}Y_{-i}^4 .                              \tag{8}
\]
这是一项双线性测量，但按 (5) 其当前值非负。由零场负四点核的单调性及原始四阶矩的 GKS 单调性，\(0\le D-d_i\le3(1-v_i^2)\le6\ell_i\)。故从二减去 (8) 与 \(D\) 只差 \(O_\varphi(\chi_R/R^3)\)。给定无界尺度，若该归一化实测能量与二有固定正的差距即证明原 Binder 正子列。式 (8) 也说明在高斯化假设下能量可以趋向二，已知单站分部积分本身没有排除这个值。

## 按每站的真实二次变差读取

在同一份物理轨迹上令 \(U_i(t)=\int_0^t c_i(w_s)\,ds,\ \tau_i(u)=\inf\{t:U_i(t)>u\}\)。所有读数时刻在确定的 \([u/c_+,u/c_-]\) 内。给定完整初态，\((w_i(\tau_i(u)))_i\) 的整族过程恰为从相应初相位出发的**独立圆布朗运动**，每站生成元为 \(\partial^2\)。证明可直接取实提升。对各站有界阶梯函数 \(g_i\) 支撑于 \([0,U]\)，在同一个物理滤过中取 \(\sum_i\int g_i(U_i(t))\,d\widetilde w_i(t)\)，积分至 \(U/c_-\)。因各站交叉变差为零，其终端括号恰为确定数 \(2\sum_i\int_0^U g_i(r)^2\,dr\)。有界括号的复指数鞅在给定初态后给该高斯特征函数；所有阶梯函数遂识别整个条件布朗律。这是正交连续鞅分别按其括号变时的 Knight 定理在本模型中的情形。[Knight 定理的陈述及指数鞅证明](https://www.stat.berkeley.edu/users/pitman/asym.pdf#page=41)

记 \(Z(u)=\sum_i a_i X_i(w_i(\tau_i(u)))\)、\(\rho=e^{-ku}\)、\(\epsilon_R=\|a\|_2\)。对任意初态，
\[
       E[Z(u)\mid w(0)]=\rho Z(0),\qquad
       \|Z(u)-\rho Z(0)\|_p\le C_p\epsilon_R\quad(p<\infty).          \tag{9}
\]
最后一步用条件独立和各站中心化有界，平衡时其方差精确为 \(m_2(1-\rho^2)\epsilon_R^2\)。具体地单站二次条件矩为 \(m_2+\rho^4(X_i(0)^2-m_2)\)，一次条件矩为 \(\rho X_i(0)\)。

在任意有限图的真实平衡轨迹，还可直接从**一份异步未来快照**恢复原四点。令 \(D_u\) 是单站从均匀正半圆初态出发、运行圆布朗时长 \(u\) 后的 \(X\) 值。它可为负。其前四个原矩依次为
\[
 \rho,\qquad m_2,\qquad A^2(9\rho-\rho^9)/12,\qquad m_4 .
\]
由于圆热半群将 \(\sin^p\) 送为本身次数以内、同奇偶性的正弦变量多项式，端口的等阶配矩逐站适用。故给定初始硬符号后，全部至四阶的未来混合矩与 \((\sigma_i D_{u,i})\) 相同，其中 \(D_{u,i}\) 独立同分布并独立于符号。按条件均值 \(\rho Y\) 和确定条件方差展开，得到
\[
 \begin{split}
    \operatorname{Var}Z(u)&=\rho^2+(m_2-\rho^2)\epsilon_R^2,\\
    \kappa_4(Z(u))&=-\rho^4D+4\rho\,\kappa_3(D_u)\sum_i a_i^3F_i
                             +\kappa_4(D_u)\sum_i a_i^4 .
 \end{split}                                                          \tag{10}
\]
两个接触误差均由已知单站矩和原二点确定。等时的原谐波式是 \(u=0\) 时的情形。

题面体探针有 \(\epsilon_R\asymp\chi_R^{-1/2}\)、\(\max_i |a_i|/\epsilon_R=O(R^{-3/2})\)。设 \(u_R\to\infty\)，\(\rho_R/\epsilon_R\to\alpha\in[0,\infty)\)。在原磁化趋于 \(\Phi(\varphi)\) 的子列上，按 (9) 的条件独立三角阵列中心极限定理，
\[
 \frac{Z(u_R)}{\sqrt{\operatorname{Var}Z(u_R)}}\
    \Longrightarrow\
       \frac{\alpha\Phi(\varphi)+\sqrt{m_2}\,N}
                    {\sqrt{\alpha^2+m_2}},\qquad
             N\sim N(0,1)\ \text{独立于初始场}.                       \tag{11}
\]
条件方差除以 \(\epsilon_R^2\) 后与 \(m_2\) 的差一致为 \(O(\rho_R^2)\)，各中心化单站项有界，因此条件特征函数一致趋于同一高斯特征函数。原平衡下 \(Z(0)-Y\) 的平方范数为 \(O(\epsilon_R^2)\)。若 \(\rho_R/\epsilon_R\to\infty\)，(9) 则给方差归一后的 \(Z(u_R)\) 与原磁化在 \(L^2\) 中趋同。第四矩在这三种情况下都可由 (10) 传递；例如有限 \(\alpha\) 时，\(\kappa_3(D_u)=O(\rho)\)、\(\sum a_i^3F_i\le\|a\|_\infty^2\)、\(\sum a_i^4\le\|a\|_\infty^2\epsilon_R^2\)，两个归一化余项均趋零。

因此异步仪器的交叉时间为 \(u=(\log\chi_R)/(8\pi^2)+O(1)\)。在共同物理时间 \(t=O(\log\chi_R)\)，可逆谱界却给 \(E|Z_{\rm phys}(t)-Z_{\rm phys}(0)|^2\le2t{\cal E}(Z,Z)=O(\log\chi_R/\chi_R)\)，因为 \({\cal E}(Z,Z)=km_2\sum_i r_i a_i^2\)。按自然时钟将乘性噪声完全化成独立布朗运动时，(11) 的高斯部分来自各站不同的采样时刻。它可以同任意初始磁化极限共存。原三维硬端的非高斯下界仍需控制 (8) 的删域四点，或物理同步动力学中的多站响应。
