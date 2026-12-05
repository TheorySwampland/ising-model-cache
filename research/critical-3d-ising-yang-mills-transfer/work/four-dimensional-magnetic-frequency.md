# 三、四维原磁两点的同一个倍频读数

在维数 $D=3,4$ 的最近邻、精确临界、零场无限自由态，取原磁两点的轴向傅里叶谱 $F_D(k^2)$，其中 $k=2\sin(|p_1|/2)$ 是格动量，横动量从正侧趋于零。记 $H_D(k)=k^2 F_D(k^2)$。固定小 $k_0>0$，从原磁谱定义
$$
 \mathcal B_D(R)=\int_{1/R}^{k_0} k^{D-1}F_D(k^2)^2\,dk,\qquad
 d\pi_{D,R}(k)=\mathcal B_D(R)^{-1}
          \mathbf1_{[1/R,k_0]} k^{D-1}F_D(k^2)^2\,dk .               \tag{1}
$$
这是按轴向原两点平方和 $D$ 维径向体元抽波数。取固定 $\lambda>1$，读同一模型的 $L_\lambda(k)=H_D(k/\lambda)/H_D(k)$。它总在 $[0,1]$。在四维真实临界模型，每个 $R\to\infty$ 都有 $L_\lambda\to1$ 于 $\pi_{4,R}$ 概率。在尚未排除的三维全高斯分支，有一列共同截止，使每个固定 $\lambda>1$ 满足
$$
 \lim_{R\to\infty} E_{\pi_{3,R}} L_\lambda^2=\lambda^{-1}.
                                                                         \tag{2}
$$
特别 $\lambda=2$ 时两维数的极限分别为 $1/2$ 和 $1$。三维在同一倍频实验中必须留下固定份额的实际原谱偏差。这个比较使用两边自己的最近邻临界态。四维高斯极限已有独立定理。[四维边际平凡性，Aizenman–Duminil-Copin](https://annals.math.princeton.edu/2021/194-1/p03)

## 由未取极限的自旋确定轴谱

在 $\beta<\beta_c$，令 $s_j=2(1-\cos p_j)$。固定其余动量，转移矩阵把 $\widehat G_\beta(p)$ 写成 $s_j$ 的正 Stieltjes 积分。因此 $\widehat G_\beta$ 对每个 $s_j$ 递减，$s_j\widehat G_\beta$ 对自己的 $s_j$ 递增。红外界给 $\widehat G_\beta\le C/\sum_j s_j$，对接近临界的温度一致。这些性质可在精确临界取一个规范代表来使用。具体地，热极限的格点 Fourier 系数是实空间 $G_c(x)$；红外上盖在 $D>2$ 可积，所以临界谱有密度。对所有 $s_j>0$ 的紧子集，以上两种单调性还给连续模：逐个改变一个 $s_j$，两点谱之比夹在一和新旧 $s_j$ 的反比之间。故温度极限在这些紧子集唯一，单调性继续成立。保持 $s_1=k^2>0$，让其它各 $s_j$ 同时向零减小，谱密度有唯一有界极限，即 (1) 的 $F_D$。由此 $H_D$ 单调非减、有全程常数上盖。定义没有要求将临界非绝对可和的自旋相关直接逐平面求和。[转移谱 (5.18) 与两种动量单调性，命题 5.3–5.4](https://arxiv.org/html/1912.07973v4#S5.SS3)

两维数都有 $\sum_xG_c(x)^2=\infty$。若 $\mathcal B_D(\infty)$ 有限，将 $\max_i |p_i|$ 的坐标朝轴投影，坐标单调性和原格对称性给 $\widehat G_c(p)\le F_D(2(1-\cos(\max_i|p_i|)))$ 几乎处处。从最大的坐标向另外 $D-1$ 个坐标积分，近原点的平方谱积分至多 $C\mathcal B_D(\infty)$，其它动量由红外界有界。这将由 Plancherel 给 $G_c\in\ell^2$，故 (1) 的规范必须发散。[三、四维临界平方泡发散，Duminil-Copin–Panis 定理 1.8](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem8)

## 倍频及端点项

变量代换直接给
$$
 E_{\pi_{D,R}}L_\lambda^2
  =\lambda^{D-4}\,
   \frac{\displaystyle\int_{1/(\lambda R)}^{k_0/\lambda}
             k^{D-5} H_D(k)^2\,dk}{\mathcal B_D(R)} .                 \tag{3}
$$
四维的积分元在两端都是 $H_4^2\,dk/k$。$H_4$ 有界，挪动两端只花 $C\log\lambda$，除以发散的规范即得 $E L_\lambda^2\to1$。因 $0\le L_\lambda\le1$，还得到任意缺额 $1-L_\lambda$ 的概率趋零。有限组正倍率可同时取，按单调性可在固定紧倍率区间取一致极限。所测轴谱在这些波数上具有纯 $1/k^2$ 的相对倍率律。

在三维剩余边际，原轴磁核给 $F_3(r^{-2})=r^{3/2+o(1)}$。确实[原轴谱与全角的格比较](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md)给傅里叶误差 $O(r)$，在定义轴谱时可沿正横动量取极限。对其共同的径向 Stieltjes 函数 $F$ 有 $F(r^{-2})\asymp u_r$：对每枚非负质量 $t$，一枚格游走 Green $(\mathcal L+t)^{-1}$ 在 $Q_r$ 的行和与 $(t+r^{-2})^{-1}$ 双侧可比。下盖用时长 $c\min(r^2,1/t)$ 内位移留在盒中的正常数率；上盖用 $\Pr(S_s\in Q_r)\le C\min(1,r^3s^{-3/2})$ 并留着 $e^{-ts}$。对 Stieltjes 质量正积分，再用[原格实空间相对比较 (1)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)。于是在此支 $\mathcal B_3(R)=R^{o(1)}$。它同时单调且发散，可选一列 $R_j$ 使 $\mathcal B_3(\lambda R_j)/\mathcal B_3(R_j)\to1$ 对每个固定 $\lambda>1$ 成立。例如 $\log\mathcal B_3(e^{n+m})-\log\mathcal B_3(e^n)$ 对 $n\le N$ 的平均为 $o(1)$，依次对固定正整数 $m$ 选同一对角列即可。高频端挪去的积分有界，代 (3) 即得 (2)。

这一维数差对应厚壳路线中的具体分工。三维按实空间平方泡取样还可把偏差定位到正质量的终止或非局部跳跃；在真格 Markov 参照里，两者都准许一步越过包住原点的厚壳，随后不再返回。在纯无质量 Brownian 参照中，首次到半径 $3/2$ 时起，直到离开以该点为心、半径 $1/4$ 的小球，时间都在 $1<|x|<2$ 中。该退出时间小于 $t$ 的概率至多 $C e^{-c/t}$。这里的连续路径比较解释了无质量扩散如何支付壳的占时；(3) 独立给出原四维磁谱的读数。将归一实占站在三维控制到与正质量或跳跃的薄壳律冲突，仍由原整数电流承担。[三维平方泡的质量混合](marginal-kinetic-matching.md#原平方泡抽取的磁质量) · [同根的实际厚壳与有限剂量误差](incipient-shell-clock.md)
