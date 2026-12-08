# 确定格网上的单点组、碰撞组与原簇几何

在[固定中心单臂格网](fixed-grid-arm-law.md)的条件下，写 $w=b_Rm^3$，$N=(R/m)^3$，$a_R=Nw^2p_m\to\lambda<\infty$。每个中心 $c$ 的 $I_c$ 检验从它到本胞内边界的原开路。固定一只紧立方窗 $B$，查询其中成功中心在全图中的分划，$n_C$ 为原簇 $C$ 在 $RB$ 内成功中心的数目。称 $n_C=1$ 的组为单点组，$n_C\ge2$ 的组为碰撞组。取 $B$ 内支撑的实光滑探针 $f$，在每个完整原簇上保留两个实际格点量
\[
 u_C(f)=b_R\sum_{x\in C}f(x/R),\qquad
 s_C(f)=w\sum_{c\in C}I_cf(c/R).
\]
沿任一[几何联合切线](deterministic-fk-dust.md)，令 $D$ 是其小质量簇的剩余协方差。先设 $D(h,h)=0$，其中 $h\ge0$ 是在 $B$ 上恒为一的紧支光滑包络。则在原键的同一份实现与相同原簇标签上，
\[
       \mathbb E\sum_C|\mathbf1_{n_C\ge2}s_C(f)-u_C(f)|^2\longrightarrow0.       \tag{1}
\]
因而可在临界抽样强度 $\lambda>0$ 直接丢弃所有单点组，用剩余稀疏中心重建给定原几何的磁场律。可对有限探针同时这样做。对每个探针，正质量头部的稀疏测量按相同物理簇配对；一切有限投影上的最大单簇误差及所有簇对双点型的总和误差均趋零于概率。后者由 (1)、平方和有界及 Cauchy–Schwarz 得到。

## 去掉单中心自项后的正性

设 $v_C=u_C(h)$，$L_\delta=\{C:v_C>\delta\}$，$T_R(\delta)=\mathbb E\sum_{C\notin L_\delta}v_C^2$。若 $H=\sup_R\mathbb E\sum_C v_C^2$，则 $\mathbb E\# L_\delta\le H/\delta^2$。对 $0\le g\le Ah$ 光滑紧支，记
\[
 d_C(g)=w^2\sum_{c\in C}I_c g(c/R)^2,\qquad
 K_g=\sup_R\mathbb E\sum_C s_C(g)^2<\infty .
\]
经中心 $c$ 选择的原簇满足 $\mathbb Ev_{C(c)}=b_R\sum_x h(x/R)G(x-c)\le C_h b_R\chi_R$，对所有涉及的 $c$ 一致。因而
\[
    \mathbb E\sum_{C\in L_\delta}d_C(g)
    \le C_{g,h}\delta^{-1} w^2 N b_R\chi_R\le C_{g,h}w/\delta .                \tag{2}
\]
末步用 $b_R^2R^3\chi_R\asymp1$。有界 $a_R$ 下有 $w\to0$，见[固定格网的对角方差估计](fixed-grid-arm-law.md)。对于两个不同中心，同簇即各自通过胞内臂检验。对于一枚中心和一枚任意格点，只有中心未过检验且二者同胞的配对需要从全密格求积中扣去。因此[该文 (2)、(7) 的实空间求积](fixed-grid-arm-law.md)给
\[
 \mathbb E\sum_C(s_C(g)^2-d_C(g))-\mathbb E\sum_Cu_C(g)^2=o(1),\qquad
 \mathbb E\sum_Cs_C(g)u_C(g)-\mathbb E\sum_Cu_C(g)^2=o(1).
\]
这里二点求积对任何这些固定探针和每个格距成立，未预设几何切线唯一。展开下式、代入这两个差并使用 (2)，便得到
\[
 \begin{split}
 &\mathbb E\sum_{C\in L_\delta}(s_C(g)-u_C(g))^2
    +\mathbb E\sum_{C\notin L_\delta}(s_C(g)^2-d_C(g))\\
 &\hspace{10mm}\le o(1)+C_{g,h}w/\delta+2A\sqrt{K_g T_R(\delta)} .           \tag{3}
 \end{split}
\]
具体地，右边剩余的混合项是 $2\mathbb E\sum_{C\notin L_\delta}s_C(g)u_C(g)$，由 Cauchy–Schwarz 上盖，另有一个非正项 $-\mathbb E\sum_{C\notin L_\delta}u_C(g)^2$。左侧两项均非负，因 $s_C(g)^2-d_C(g)$ 只计异中心同簇有序对。对于符号可能变化且支撑在 $B$ 中的 $f$，第一项可对两个正测试分别应用后相加，例如用 $\|f\|_\infty h+f$ 与 $\|f\|_\infty h$。

在 $L_\delta$ 上，删除单点组的新增平方损失由 $C_f w^2\#L_\delta$ 与原第一项控制。在余簇上，$n_C\ge2$ 蕴含
\[
 |s_C(f)|^2\le\|f\|_\infty^2 w^2 n_C^2
      \le2\|f\|_\infty^2 w^2 n_C(n_C-1)
      \le 2\|f\|_\infty^2(s_C(h)^2-d_C(h)).
\]
这一步虽只用 $B$ 中的稀疏记录，证明可用稍大的光滑包络。故即使剩余协方差不为零，(1) 左侧的上极限也至多
\[
                   C_{f,h,\lambda}\big(\sqrt{D(h,h)}+D(h,h)\big).             \tag{4}
\]
先固定 $\delta$ 送格距到选定切线，再沿连续阈值令 $\delta\downarrow0$；有 $\lim_{\delta\downarrow0}\lim_R T_R(\delta)=D(h,h)$，用平方质量的一致可积性和原簇排序的尾协方差公式。[确定尘协方差](deterministic-fk-dust.md) 当 $D(h,h)=0$，得到 (1)。必要时取支撑更大的 $h$ 给多窗同一分组。比如同一切线若满足 $\log\mathbb E e^{tX(h)}=o(t^2)$，引文 (6) 已给 $D(h,h)=0$。

## 在同一簇着色下识别全部抽样白噪声

仍设此窗 $D(h,h)=0$。条件于原键，令 $\varepsilon_C$ 为各簇的独立公平符号。记 $X_R(f)=\sum_C\varepsilon_Cu_C(f)$、$Y_R(f)=\sum_C\varepsilon_Cs_C(f)$，且 $Z_R(f)=\sum_{n_C=1}\varepsilon_Cs_C(f)$。由 (1) 有
\[
                  \|Y_R(f)-X_R(f)-Z_R(f)\|_2\longrightarrow0.                \tag{5}
\]
对单点组的给定键协方差，所有 $f,g$ 有
\[
       \sum_{n_C=1}s_C(f)s_C(g)\longrightarrow
                \lambda\int_B f g\quad\text{于 }L^1(\phi).                    \tag{6}
\]
只需先取 $f=g$。全体 $\sum_C d_C(f)$ 依[对角量集中式 (4)](fixed-grid-arm-law.md)在均方下趋向上式。删去碰撞组在该和中的份额：对 $L_\delta$ 用 (2)（模取正包络）；对余簇用 $n_C\mathbf1_{n_C\ge2}\le n_C(n_C-1)$，所以其有权贡献由 (3) 的第二项上盖。先送格距再下降阈值即得 (6)，再极化。单点每项绝对值至多 $w\|f\|_\infty\to0$，故给定原键的 $Z_R$ 由独立符号的余弦乘积在各有限投影收敛到强度 $\lambda$ 的确定白噪声律（条件特征函数于 $L^1(\phi)$）。给定键后单点和只用与碰撞组不交的符号。故对任何固定实探针 $f,g$ 有
\[
 \mathbb E_\phi\left|
  \mathbb E_\varepsilon e^{iX_R(g)+i(Y_R(f)-X_R(f))}
    -\mathbb E_\varepsilon e^{iX_R(g)}
                 e^{-\lambda\int f^2/2}\right|\longrightarrow0 .              \tag{7}
\]
把 $X_R(g)$ 换成碰撞组重建和、误差换成 $Z_R(f)$，两处都用 (1)、(5) 及指数函数的一阶 Lipschitz 界；独立后用 (6)，再把第一因子换回即可。因此可以联合任一有界的原键几何观测，且实际承载误差的簇可直接从稀疏记录逐样本识别。对于 $D(h,h)>0$ 的切线，(4) 给上述重建的定量偏差上界，单点组是否承担全部附加噪声仍须另证。
