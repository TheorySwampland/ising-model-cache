# 一条类时磁腿与一条类空磁腿的格上延迟读数

在正 Coulomb 振幅 $A>0$ 的分支，近端取一对等时格点自旋，格距可趋于无穷，远端取两枚宏观分离的等时磁化盘。存在固定的正实时间开区间，使原态 Wick 减除后的延迟交换子在其上有严格为正的极限密度。两条跨组磁腿中的一条严格类时，另一条严格类空。

写格点为 $(n,x)\in\mathbb Z\times\mathbb Z^2$。采用临界无限自由态、正转移 $e^{-H}$、真空 $\Omega$ 和原宏观生成元 $D_R=RH$。正振幅分支的二点输入是

$$
 R G(\lfloor Rv\rfloor)\longrightarrow A/|v|_2\qquad(v\ne0),
$$

在避开原点的紧集上一致。原三维分布二点极限给出右侧密度，格点加性梯度 $O((1+|x|)^{-2})$ 将其提升至该一致收敛。[临界 Coulomb 规范的二点与场极限](https://github.com/TheorySwampland/ising-model/blob/4883f0d3f1b64008e0508f7b00e6ae777f3d5955/research/critical-3d-ising-conformal-limit-3/work/classical-field-limit.md) · [临界格点梯度，命题 5.9](https://arxiv.org/html/1912.07973v4#S5.SS5)

取 $f,g,h\in C_c^\infty(\mathbb R^2)$ 非负非零，支撑在三个互异小盘。选有界正时间开区间 $I$，使 $x,y,z$ 分别在这三枚支撑、$s\in\bar I$ 时，均有 $|x-y|_2<s<|x-z|_2$，两侧留固定余量。取非零格点位移 $u_R$，允许 $|u_R|\to\infty$。记 $\sigma_x$ 为时间零层的自旋算符，定义

$$
 \begin{aligned}
 A_R(g)&=R^{-3/2}\sum_y g(y/R)\sigma_y,\\
 F_R&=R^{-1}\sum_x f(x/R)\big(\sigma_x\sigma_{x+u_R}-G((0,u_R))\big),\\
 B_R&=A_R(g)A_R(h)-\omega(A_R(g)A_R(h)).
 \end{aligned}
$$

令 $W_R^{\rm pair}(s)$ 为 $\omega(B_R(s)F_R)$ 的两项跨组 Wick 配对，使用同一原态和次序的实际二点。实时间读数为

$$
 \mathcal R_R(s)=\frac{1}{2i}\omega([B_R(s),F_R])
                                        -\operatorname{Im} W_R^{\rm pair}(s).
$$

若 $|u_R|=R^{o(1)}$，对每枚 $0\le\varphi\in C_c^\infty(I)$、$\varphi\ne0$ 有

$$
 \lim_{R\to\infty}\int\varphi(s)\mathcal R_R(s)\,ds
   =2A^2\int\frac{\varphi(s) f(x)g(y)h(z)\,ds\,d^2x\,d^2y\,d^2z}
   {\sqrt{s^2-|x-y|_2^2}\sqrt{|x-z|_2^2-s^2}}>0. \tag{1}
$$

亦可令 $1\le|u_R|\le R^\alpha$，固定 $0<\alpha<1$。此时 (1) 两侧之差的绝对值的上极限至多 $C_{f,g,h,\varphi}[1+\log(1/\alpha)]^{-1/4}$。因而对每组指定盘和时间测试，取充分小的**固定正幂次** $\alpha$，即使两格点相距 $\lfloor R^\alpha\rfloor$，相同实时间读数仍有严格正下极限。

## 原偶向量在有界能区的质量

令 $Y_R=F_R\Omega$、$Z_R=B_R\Omega$。红外界在二维切片局部可积，由磁化四矩的 Wick 上界得 $\|Z_R\|\le C$。完整热核 $\langle Y_R,e^{-nH}Y_R\rangle$ 是两个实际双自旋的中心化协方差之和，带系数 $R^{-2}f(x/R)f(y/R)$。对 $n/R\to t>0$，每对的近根距为 $|u_R|$，跨组距离均至少 $tR/2$。真实两配对的避让界将每项上盖于两条 Wick 交叉积乘 $o(1)$，统一于 $x,y$，当 $|u_R|=R^{o(1)}$。若仅知 $|u_R|\le R^\alpha$，相对因子的上极限至多 $C[1+\log(1/\alpha)]^{-1/2}$，常数对每个先固定的 $t$ 相同。[一条原磁腿的加权径向估计，式 (5)](native-ray-recurrence.md)

须控制高能，因为时间零融合向量的方差可随格点数增长。对任意 $1\le L\le R$，取整数 $n=\lceil R/L\rceil$。谱正性给 $\|{\bf1}_{[0,L]}(D_R)Y_R\|^2\le e^2\langle Y_R,e^{-nH}Y_R\rangle$。普通 Lebowitz 界和二维逐壳求和给

$$
 \langle Y_R,e^{-nH}Y_R\rangle
 \le C\sup_{u\in\mathbb Z^2}\sum_{|z|\le CR}
            [(1+n)^2+|z+u|^2]^{-1}
 \le C[1+\log(1+R/(1+n))].
$$

移位上界由径向递减核的层集给出。$L>R$ 时取 $n=0$ 得同一谱质量上盖 $C[1+\log(2+L)]$。另一方面对每个固定 $L\ge1$，先用真实避让再取 $R\to\infty$，该质量在 $|u_R|=R^{o(1)}$ 时趋零。幂次版本的上极限则至多 $C[1+\log(2+L)]\,[1+\log(1/\alpha)]^{-1/2}$。

物理交叉谱 $\langle Z_R,P_{D_R}(dE)Y_R\rangle$ 为实有符号测度。在每个二进能区的总变差受该区两侧谱质量平方根之积上盖。任意 $C_c^\infty$ 时间测试的 Fourier 变换快降，于是高能尾一致可积。有限能区的质量估计证明完整物理四点的虚部测试在 $|u_R|=R^{o(1)}$ 时趋零；在固定幂次版本中，其绝对值的上极限至多 $C_{f,g,h,\varphi}[1+\log(1/\alpha)]^{-1/4}$。这是全部原正能谱的结论。[原时间切片和实时间谱的构造](separated-retarded-bound.md)

## 两项原二点配对的实时间极限

写 $v_x=\sigma_x\Omega$。取两份相同原 Hilbert 空间的张量积，生成元 $D_R\otimes1+1\otimes D_R$。近向量为 $R^{-1}\sum_x f(x/R)v_x\otimes v_{x+u_R}$，远向量为 $A_R(g)\Omega\otimes A_R(h)\Omega+A_R(h)\Omega\otimes A_R(g)\Omega$。两者的交叉谱正好产生 $W_R^{\rm pair}$。远向量范数一致有界，近向量的对角热核是两个实际二点的乘积和，故有上节相同的 $C[1+\log(2+L)]$ 累积谱质量上界。

记这份交叉谱为 $\nu_R$。每个固定 $t>0$，取 $n/R\to t$ 的整数层，按两项跨组配对和紧集一致的二点极限作黎曼求和。对全部上述位移 $u_R=o(R)$，有

$$
 \int e^{-tE}d\nu_R(E)\longrightarrow
 2A^2\int\frac{f(x)g(y)h(z)\,d^2x\,d^2y\,d^2z}
 {\sqrt{|x-y|_2^2+t^2}\sqrt{|x-z|_2^2+t^2}}. \tag{2}
$$

$n/R$ 与 $t$ 的差由 $|n/R-t|E e^{-tE/2}$ 和同一谱增长界支付。该界也给局部弱紧性以及对快降能量测试的一致尾控制。(2) 的全体正 $t$ 由 Laplace 唯一性确定每个子极限，因而确定每个光滑紧支撑实时间测试。将右侧的 $t$ 延拓到 $\varepsilon+is$，平方根取正实轴上的正支。因 $I$ 离全部光锥有固定余量，在该区间令 $\varepsilon\downarrow0$ 可在积分内进行。第一根的倒数趋 $-i/\sqrt{s^2-|x-y|_2^2}$，第二根的倒数趋正的 $1/\sqrt{|x-z|_2^2-s^2}$。用实时间 Wick 减号，得到 (1)。

远端的两枚盘和时间窗均预先固定。近端两枚原二值自旋在格上可彼此远离，在宏观坐标中仍趋于同一点，且共同乘同一 $f(x/R)$ 求和。这项非零信号确定了单份原偶观测与匹配 Wick 配对的差异。宏观四个独立磁化测试上的非高斯性仍未解决。
