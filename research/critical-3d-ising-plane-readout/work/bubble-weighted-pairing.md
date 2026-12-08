# 按原格平方泡抽宽时的四端下界

记 $R_n=2^n$，$q(r)=G(0,r e_1)$，$S_n=1+\sum_{x\in Q_{R_n}} G(0,x)^2$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。在 $1\le n\le N$ 上取概率
\[
  \omega_N(n)=\frac{\log(S_{n+1}/S_n)}{\Lambda_N},\qquad
  \Lambda_N=\log(S_{N+1}/S_1),\qquad J_N=\Lambda_N/\log(N+2).
\]
所选宽是贡献该增量的壳的内半径。$\Lambda_N\gtrsim\log(N+2)$ 于充分大的 $N$，因为真实临界平方泡 $S_N/N\to\infty$。[原模型的平方泡增长](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)

令 $d_R=3-E X_R^4$、$c_R=E[X_R\theta X_R]$，$X_R$ 是单元方差的固定正窗。对 $U=-\kappa_4/2$、$h_R=\chi_R/R^3$ 写
\[
 A_R(M)=\inf_{\operatorname{diam}_\infty\{x_1,x_2,x_3,x_4\}\le MR}
                           U(x_1,x_2,x_3,x_4)/h_R^2 .
\]
给定有限 $M$、$0<\xi<1/2$ 和 $0<\epsilon<1$，存在正数 $a,K$，使所有充分大的 $N$ 上，以 $\omega_N$ 概率至少 $1-\epsilon$ 同时有
\[
 \begin{gathered}
 c_{R_n}\ge a,\quad A_{R_n}(M)\ge a d_{R_n},\quad
 (n+1)d_{R_n}\ge a J_N,\\
 G(0,x)\le K h_{R_n} (R_n/(1+|x|_\infty))^{3/2+\xi}
      \quad (|x|_\infty\le R_n).
 \end{gathered}                                                        \tag{1}
\]
从而逐点的逆对数下界覆盖原平方泡增长量中任意预定的比例。若某些截止有 $J_N\to\infty$，这些截止的典型宽还能超过任一固定系数的逆对数下界。同宽的 $D_R=-\kappa_4(X_R,\theta X_R,\theta X_R,\theta X_R)$ 满足 $D_R\ge a' d_R$，一档预先选定的足够大固定噪声使 $G_\eta(R_n)\ge k[J_N/(n+1)]^2$。常数可依赖容许丢弃的比例、原窗和 $M$。[局部四端换端和单档噪声估计](record-scale-pairing.md)

## 保留真实壳增量

设 $b_n=R_n^{3/2}q(R_n)$、$T_n=1+\sum_{j=0}^n b_j^2$。有 $S_n\asymp T_n$、$0\le S_{n+1}-S_n\le C b_n^2$。上盖用 $G(0,x)\le q(|x|_\infty)$，也可沿最大坐标方向在两层之间用转移正性及切向平移的酉性得到。下盖依 $G(0,x)\ge q(|x|_1)$，在 $R_j/8\le |x|_\infty\le R_j/4$ 各取常比例的格站；这些二幂子壳有界重叠。小尺度计入常数。特别地
\[
 \sum_{j=0}^N b_j^2/S_j\le C\log(eT_N)\le C'\Lambda_N
\]
于充分大截止成立，使用 $(T_j-T_{j-1})/T_j\le\log(T_j/T_{j-1})$。

取 $L_n=\max_{0\le j\le n}2^{-\xi(n-j)}b_j/b_n\ge1$。由 $\log(S_{n+1}/S_n)\le C b_n^2/S_n$、
$S_n\ge S_j$，有
\[
 E_{\omega_N}L_n^2\le\frac C{\Lambda_N}
  \sum_{j\le n\le N}2^{-2\xi(n-j)}\frac{b_j^2}{S_n}
       \le C_\xi.                                                      \tag{2}
\]
真实反泡下界给 $d_{R_n}\ge c\chi_{R_n}^2/(R_n^3 S_n)\ge c' b_n^2/S_n$；最后一步从盒内 $G\ge q(R_n)$ 的常比例格站得到。因此
\[
 E_{\omega_N}\frac{J_N}{(n+1)d_{R_n}}\le C .                          \tag{3}
\]
(2)、(3) 对应两个非负随机量，Markov 不等式使它们同时受控。固定初始宽段的抽中概率趋零。保留的宽上，$b_j\le C 2^{\xi(n-j)} b_n$ 给 (1) 的内区二点上盖，以及 $h_R\le C q(R)$。下盖总有 $h_R\ge c q(R)$。对 $q(R/2)/q(R)$ 用同一 $j=n-1$ 界，再以轴上对数凸性传至每个固定倍数，就有 $q(\lceil M'R\rceil)\ge c_{M'} h_R$。这蕴含 $c_R\ge a$，也支付[指定端点换端](record-scale-pairing.md)所需的全部远磁腿。由此得 (1)。

## 同一抽宽上的多条不同簇

(1) 的内区指数严格小于二。把原两点除以 $h_R$、格距取 $1/R$，其对体窗的协方差在所保留的宽上可取子极限。任何这样的切线均无白接触项，且在 $0<r\le1$ 的径向核满足
\[
             c/r\le K(r)\le C_\epsilon r^{-3/2-\xi}.                  \tag{4}
\]
上界及接触消失可对二点上盖逐壳积分。分离正窗的归一化相关有统一下界，使任一极限的 Yukawa 质量谱有非零有限质量分量；在固定距离的轴下界同样可在一对相隔的小体窗上积分，从而得到一致的有限质量贡献。$rK(r)$ 是正测度的 Laplace 变换并随 $r$ 递减，得下界。两个正侧切向测试移至同一深度时，(4) 的局部二维可积性给同一均方平面迹。

在固定单位切向方片中取深度和厚度均与 $s$ 同阶的两块镜像薄层，令 $N_{R,s}$ 为原图中同时触及两层的不同 FK 簇数。用[薄层变差与真实跨窗簇数的估计](distinct-layer-cluster.md)，任意 $0<b<1/2$ 有
\[
    \lim_{s\downarrow0}\limsup_{N\to\infty}
      \sum_{n=1}^N\omega_N(n)\,
              \Pr_{\rm FK}\{N_{R_n,s}\le s^{-b}\}=0 .                \tag{5}
\]
先取 $\xi<1/2-b$，并以 (1) 舍去至多 $\epsilon$ 的真壳权。对保留宽列取协方差子极限；(4) 的常数在这些子列上一致。对固定 $s$ 和 $j=\lfloor s^{-b}\rfloor$，薄层判据给所有这些子列的概率上极限至多为 $C_\epsilon[(j+1)s^{1/2-\xi}]^{1/2}$。固定的早期宽权重趋零，故此式也界住所保留部分的加权上极限。先令 $s\downarrow0$，再令 $\epsilon\downarrow0$ 证明 (5)。结论计数不同的整簇；各自连接两层的开路允许经过方片之外。式 (1) 与 (5) 均允许四阶缺口沿所选宽趋零。

原格单层还可直接让层距和宽度同时变化，并要求各簇的开路留在棱柱内。[上下格面间的有限尺度估计](lattice-face-crossing.md)
