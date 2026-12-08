# 在同一列二幂宽上逐点检测原奇边的四端配对

设 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，$\chi_R=\sum_{Q_R}G(0,x)$，$h_R=\chi_R/R^3$，$B_R=\sum_{Q_R}G(0,x)^2$。$X,Y$ 是本单元方差归一的正乘积窗与负侧镜像，$c_R=EXY$、$d_R=-\kappa_4(Y)$、$D_R=-\kappa_4(X,Y,Y,Y)$。用 $U(\mathbf x)=-\kappa_4(\sigma_{x_1},\ldots,\sigma_{x_4})/2$ 记四个指定格端的真实接通磁权。

在原临界三维自由态，有同一列二幂宽 $R\to\infty$。对任意预先固定的 $M<\infty$，存在 $k_M>0$ 使
\[
 \inf_{\operatorname{diam}_\infty\mathbf x\le MR}
                 \frac{U(\mathbf x)}{h_R^2}\ge k_M d_R
                 \ge \frac{k'_M}{\log R}.                             \tag{1}
\]
四个格端可以随宽改变，可重合。这列宽与 $M$ 无关，且原磁化率满足 $\chi_R/R^{3/2}\to\infty$。若限定所有六对距离至少 $\rho R$，则任一指定配对的两份原有源电流，其端点分量在并图中接通的概率也统一至少为 $k_{M,\rho}d_R$。只观察两份奇边的对称差时，三个指定配对中至少两个有同阶概率出现四端同分量或原配对改变。在原来的镜像实验中，$D_R\asymp d_R$，可在事先选定的一档足够大的高斯噪声下取得 $G_\eta(R)\gtrsim_\eta(\log R)^{-2}$。这些估计容许 $d_R\to0$。

## 轴向壳的纪录选择

记 $b_n=2^{3n/2}q(2^n)$。由 MMS、壳计数及三维临界泡的下界，
\[
 \frac{B_{2^n}}n\longrightarrow\infty,\qquad
          B_{2^n}\le C\Big(1+\sum_{j=0}^{n} b_j^2\Big).
\]
因此 $b_n$ 的历史纪录趋于无穷，取所有打破此前纪录的 $n$。在 $R=2^n$ 上，$B_R\le C n b_n^2$。对每个 $1\le t\le R$，先按较小二幂作壳上盖，再用 $b_j\le b_n$ 和等比求和，得 $\chi_t\le C t^{3/2}b_n$。反过来，在 $Q_{R/4}$ 上各点的磁二点至少为 $q(R)$，于是
\[
       h_R\asymp q(R),\qquad \frac{\chi_t}{\chi_R}\le C(t/R)^{3/2},
       \qquad d_R\gtrsim\frac{\chi_R^2}{R^3 B_R}\gtrsim 1/n.           \tag{2}
\]
因此同一纪录宽部分享受全内尺度的磁化率上盖及强振幅，不需另挑切线。这里使用[逐壳平方泡估计](../../critical-3d-ising-lorentzian/work/marginal-shell-scale.md)与[原格反泡下界 (2)](../../critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)。

## 从原镜像协方差传向指定远端

以下先在任一宽列证明一条局部比较。只要 $c_R\ge\delta>0$，对每个固定 $a>0$ 都有 $q(\lceil aR\rceil)\ge k_{a,\delta}h_R$。确实，两窗支撑间隔至少 $\gamma R$，由 MMS 每对跨窗二点至多 $q(\lfloor\gamma'R\rfloor)$，其中 $\gamma'>0$ 可根据窗及距离约定选小；两窗系数总和的乘积与 $h_R^{-1}$ 可比。取 $l=\lfloor\gamma'R/2\rfloor$，则 $q(2l)\ge k c_R h_R$，而 $q(l)\le C h_R$ 由 MMS 和定倍缩放得。轴向反射正性给 $q$ 在等距整数轴点上对数凸（也可用轴转移谱），于是对每个固定整数 $j\ge2$ 有
\[
            q(jl)\ge q(2l)^{j-1}/q(l)^{j-2}
                        \ge k_j c_R^{j-1}h_R .                        \tag{3}
\]
取 $jl\ge aR$ 再用单调性。对上述纪录宽也可直接从 $2l=R$、$q(R)\asymp h_R$ 出发，故所有固定倍数的轴下界均成立，且通过 $G(x-y)\ge q(\|x-y\|_1)$ 和正窗积分得到 $c_R\ge\delta_f>0$。

取 $r$ 为 $R$ 的一个固定正比例，使用[指定四端的局部换端式 (2)](../../critical-3d-ising-uniqueness-source-flow/work/pointwise-source-deficit.md)。为明确保留的因子，在离四端的距离都与 $R$ 可比的立方中取均匀概率源 $A$；当全体直径至多 $MR$，可将立方放在沿第一坐标越过最外端的同一侧。取 $m_i=\inf_A G(\cdot,x_i)$、$L=\sup_A GA$，$K=\max_i[\sup_A G(\cdot,x_i)/m_i]$。该换端给
\[
     U(\mathbf x)/h_R^2\ge k_M d_R(1+K)^{-10}
                                     \prod_{i=1}^4 m_i/L .
\]
立方的行和给 $L\le C_M h_R$；各 $\sup_A G(\cdot,x_i)\le C_M h_R$，而 (3) 给 $m_i\ge k_M c_R^{a_M} h_R$，$a_M<\infty$。由此对所有充分大宽实际上有 $U(\mathbf x)/h_R^2\ge k'_M c_R^{A_M}d_R$，其中 $A_M<\infty$。特别在每个 $c_R\ge\delta$ 的宽上均有 (1) 的第一个不等式；纪录宽再用 (2) 即得第二个。该证明用原临界轴二点支付四次换端的长程磁腿。上界方向另有 $D_R\le d_R$，由四槽 Hölder 及镜像。下界将四份真实窗权乘 (1) 并求和，四份总权乘积与 $h_R^{-2}$ 可比，故
\[
              k_{f,\delta}d_R\le D_R\le d_R\qquad(c_R\ge\delta).
                                                                         \tag{4}
\]

## 只看总奇边的配对改变

固定四枚两两分离的标号。用 $w_i$ 记三种真源配对各自的两点乘积，$i=1,2,3$，$U$ 为原四端磁权。由换源，在任何指定配对律下，两份整数电流并图根接通概率恰为 $U/w_i$。分离区的 $w_i\le C_\rho h_R^2$，故 (1) 立即给每一配对的下界。对纯奇边观测需另一步。对两份源奇边 $O_1,O_2$ 取 $F=O_1\triangle O_2$，$E_i$ 是 $F$ 中四端同属一分量，或 $F$ 给出的二加二划分有别于本次指定的配对 $i$。则在至少两种配对上
\[
                   \Pr_i(E_i)\ge U/(2w_i).                            \tag{5}
\]
可让这两种配对随端点而变。按 $w_i/\sum w_j$ 混选则有 $\Pr(E_i)\ge 2U/\sum_i w_i$。

证明取[总奇边收缩的公共参考权 (5)](source-backbone-bridge.md)，一份真空奇边及一份带四标号的奇边，不归一。写 $S$ 为 $F$ 将四标号全并时的参考磁权，$B_j$ 为 $F$ 呈配对 $j$ 时的参考磁权再乘缩图两端的零场两点 $g_*$ 并积分。均非负，且 $U=S+\sum_j B_j$。在原配对 $i$ 下，$w_i\Pr_i(E_i)=S+\sum_{j\ne i} B_j=U-B_i$，因为改变为该配对时，四端全并记录的密度为一，错配记录的密度恰为 $g_*$。至多一项 $B_i$ 超过 $U/2$，求和则得混选界。这里仍在两份独立真源的原律上。对 $X,Y,Y,Y$ 窗积分时，还可附加所有六段距离至少为 $\rho R$ 的对称指标；取 $\rho$ 充分小，原三枚 $Y$ 标号保持置换对称，各自内部可选三块分开的正体积子窗。由 (1) 及正站权，该分离事件和纯奇边异常同时发生的概率至少为 $k_{f,\rho,\delta}d_R$（归一用原 $c_R$）。因此 (4) 的量级有真实的宏观分离记录作贡献。

三个原配对也可在一套明确的分离格端上同时达到这个下界。取格尺度 $r=\lfloor R/4\rfloor$，用 $r(1,1,1),r(1,-1,-1),r(-1,1,-1),r(-1,-1,1)$ 作四个标记。原格的有符号坐标置换中保持此集的对称变换传递作用于三种配对，故三个 $w_i=w$、三个 $B_i$ 相等。每种指定配对都有 $w\Pr_i(E_i)=S+\frac23\sum_j B_j\ge2U/3$。各端也可改用以相应站为中心、使用同一立方对称正剖面的四枚小窗，并以原磁权抽取端点，先在公共参考权中对全体端点求和再作同一对称比较；支撑直径取得足够小保证所有端点仍宏观分离。因此 (1) 在这组固定几何上给每种预定配对同宽的 $c/\log R$ 原奇边概率。

## 一档预定固定噪声

设 $Z=Y+\eta N$，$N$ 独立标准高斯，$a=c_R/(1+\eta^2)$ 为线性回归斜率。与 $Z$ 正交的三次测试可取 $T=Z^3-(EZ^4/EZ^2)Z$，其与 $X$ 的协方差为
\[
            E[(X-aZ)Z^3]=-D_R+a d_R .
\]
由 Wick 上盖 $ET^2\le EZ^6\le15(1+\eta^2)^3$。在 $c_R\ge\delta$ 的宽上先用 (4) 固定 $k=k_{f,\delta}>0$，再预定任何满足 $(1+\eta^2)^{-1}\le k/2$ 的噪声。因此
\[
   G_\eta(R)\ge \frac{k^2 d_R^2}{60(1+\eta^2)^3},\qquad
   G_\eta(R)\le C_{f,\eta}d_R^2 .                                    \tag{6}
\]
上界为[固定噪声回归式 (2)](regression-band.md)。这一档可以在观测整列宽之前固定。它覆盖上述实际纪录宽；在端点的曲率见证宽上，也覆盖[同宽选择](aligned-scale.md)的 $\log^+(1/G_\eta)=o(\sqrt{\log R})$ 结论。纪录宽上的 (1)、(5) 尚允许原四阶及异常配对概率趋零。欲从这条路线得到非高斯子列，需要在无界尺度上将某个分离原四端平均的 $1/\log R$ 下界提高到正常数。
