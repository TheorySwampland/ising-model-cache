# 一端高斯时两个实际磁源还原另一端的非线性响应

令 $U,V,c,K,J,d_r,d_R$ 如[两尺度有效耦合](cross-scale-source-coupling.md)。对任意固定正剂量 $h,k$，记
$$
 S_U=\frac{\langle V\rangle_{hU}}{hc},\qquad
 S_V=\frac{\langle U\rangle_{kV}}{kc}.
$$
即使 $V$ 的四阶缺口有正常数下界，跨尺度有限剂量实验仍能保留它的非线性。在全部 $R\ge r$ 上一致有
$$
 0\le S_V-\frac K{hkc}\le C_{h,k}d_r^{1/3},\qquad
 0\le S_V-\frac J{hkc}\le C_{h,k}d_r^{1/5}.                         \tag{1}
$$
误差随**内端单独**趋于高斯而消失。对很分离的两窗，更直接的误差分别是 $C_{h,k}(\sqrt{d_r}+c^2)$、$C_{h,k}(\sqrt{d_r}+c)$。若外端趋于高斯而位置分离，亦分别有 $0\le S_U-K/(hkc)\le C_{h,k}(d_R+c^2)$、$0\le S_U-J/(hkc)\le C_{h,k}(d_R+c)$。对外端也可消去分离假设。在所有 $R\ge r$ 上一致有
$
 0\le S_U-\frac K{hkc}\le C_{h,k}d_R^{1/3},\qquad
 0\le S_U-\frac J{hkc}\le C_{h,k}d_R^{1/4}.                         \tag{3}
$
所有读数沿用原场规范和该尺度对实际的 $c$。

## 两源共用一份删根图

在任意有限自由宿主 $H$，取非负窗 $U,V$。按跨窗二点权抽一枚真实磁根，$D$ 为删根后图。设
$$
 q_U(D)=h^{-1}\int_0^h e^{-2[P_H(sU)-P_D(sU)]}\,ds,\qquad
 q_V(D)=k^{-1}\int_0^k e^{-2[P_H(tV)-P_D(tV)]}\,dt .
$$
均介于零与一之间，因正源偶磁矩随域单调。带场协方差的精确删根式沿一个坐标轴积分给 $\mathbb E q_U=S_U,\ \mathbb E q_V=S_V$。若 $c$ 有固定上界，则
$$
 \left|\frac{K}{hkc}-\mathbb E(q_U q_V)\right|\le C_{h,k}c^2,\qquad
 \left|\frac{J}{hkc}-\mathbb E(q_U q_V)\right|\le C_{h,k}c.           \tag{2}
$$
两因子取在同一张随机删根图。这里不要求任何四阶量小，对任意两个非负窗成立。取 $I_G(s,t)=P_G(sU+tV)-P_G(sU)-P_G(tV)$，其中 $G=H,D$，$c_G=\langle UV\rangle_G\le c$。由外场 FKG 及 Ding–Song–Sun 的零背景协方差上盖，矩形积分给 $|I_G(s,\pm t)|\le st c_G$。把正源矩形上的协方差删根被积式拆成两个单源纯因子，再乘 $e^{-2(I_H-I_D)}$。因此积分得 $e^{-4hkc}\mathbb E(q_Uq_V)\le J/(hkc)\le e^{4hkc}\mathbb E(q_Uq_V)$。

为支付对称读数的二次误差，令 $T=\langle\cosh(sU)\cosh(tV)\rangle_G$，$O=\langle\sinh(sU)\sinh(tV)\rangle_G$，$Z=\langle\cosh(sU)\rangle_G\langle\cosh(tV)\rangle_G$。在两枚辅助自旋图上 $O/T=\tanh[(I_G(s,t)-I_G(s,-t))/2]\le st c_G$。另有
$$
 0\le T-Z\le st c_G O .
$$
事实上，对两枚偶数个标号的磁点表 $A,B$，两单独偶矩之积在一份 $A\triangle B$ 源和一份真空电流的并图中占总偶矩的一个比例，即每分量含偶数枚 $B$ 标号的概率。失败的分量至少各含一枚 $A,B$ 标号。对可连接的跨色标号对取并集上盖，再换回该对端点，失败的未归一权至多为 $\sum_{i\in A,j\in B}G(i,j)G((A\triangle B)\triangle\{i\}\triangle\{j\})$。重合的物理站保留各槽标号，$i=j$ 的项按 $G(i,i)=1$。按两 cosh 的级数求和，被抽的两标号留下两个奇数阶矩的双级数，恰得所称上盖。由此 $Z/T=1+O_{h,k}(c_G^2)$。故
$$
 I_G(s,t)+I_G(s,-t)=2\log(T/Z)+\log[1-(O/T)^2]=O_{h,k}(c_G^2).
$$
此步先用于 $hkc_G$ 小，其余可用原 $|I_G|\le hkc_G$。在 $K$ 的对称积分中令 $L_\pm=I_H(s,\pm t)-I_D(s,\pm t)$。两个单源纯因子都为偶函数。$L_\pm=O_{h,k}(c)$ 而 $L_++L_-=O_{h,k}(c^2)$，所以两个校正权的平均为 $1+O_{h,k}(c^2)$。这证明 (2)。取有限支撑和有限域极限后，(2) 所需的标量不等式仍成立，亦可取删根的联合有界读数的子列极限。

两个相互独立的铁磁键可直接核对 (2) 的误差阶和共根条件。每条键连接 $\sigma_i,\tau_i$，键的双曲正切均为 $\lambda\downarrow0$。取 $U=\sum_{i=1}^2a_i\sigma_i,V=\sum_{i=1}^2 b_i\tau_i$，$a_i,b_i>0$。有 $c=\lambda\sum_i a_i b_i$；删根选择第 $i$ 条键的概率 $\rho_i=a_ib_i/\sum a_jb_j$，并删掉其两端。写 $u_i=\tanh(h a_i),v_i=\tanh(k b_i)$，则 $q_U=u_i/(h a_i), q_V=v_i/(k b_i)$。逐键求和给
$$
 K=\sum_i\operatorname{artanh}(\lambda u_i v_i),\qquad
 J=\sum_i\log(1+\lambda u_i v_i).
$$
因此 (2) 中 $K$ 的归一首个余项是严格正的 $\lambda^2$ 项，$J$ 的是严格负的 $\lambda$ 项。取 $a_i=b_i=i$，两单源因子各自在 $i$ 上严格递减，在同一枚根上的协方差严格为正且与 $\lambda$ 无关。这一有限图界定只用铁磁不等式的适用范围；实际临界格上进一步分解两因子需几何信息。

## 一侧退化时保留全部另一侧磁强

由于 $0\le q_U,q_V\le1$，有 $0\le S_V-\mathbb E(q_Uq_V)\le1-S_U$。单源带标记 Lee–Yang 谱给 $1-S_U\le C_h\sqrt{d_r}$，$1-S_V\le C_k d_R$。两侧单源上盖 $K,J\le hkc\min(S_U,S_V)$ 及 (2) 即给包含 $c$ 的估计。要去掉对 $c$ 的依赖，另用四槽 Hölder 和内窗平移覆盖外窗给
$$
 d_R\le C (N_R/N_r)^4 d_r\le C d_r/c^4 .
$$
具体地，将外层平滑参考窗盖以边长 $r$ 的小方块，每方块用内层参考窗的一枚平移或固定有限枚平移上盖，平移权和 $\lesssim (R/r)^3 b_R/b_r=N_R/N_r$；用内正高斯的固定宽度原点方块更为直接，其四阶与 $d_r$ 同阶。四槽非负及四槽 Hölder 给该权和的四次方。[原格四槽覆盖](scale-averaged-fourth-response.md)

[两尺度有效耦合的绝对上界](cross-scale-source-coupling.md)又给两个相对损失 $1-K/(hkc),1-J/(hkc)\le C_{h,k}(\sqrt{d_r}+d_R)$。因此可在 $K$ 的上界中取 $\sqrt{d_r}+\min(c^2,d_r/c^4)$，在 $J$ 中取 $\sqrt{d_r}+\min(c,d_r/c^4)$。分别在 $c=d_r^{1/6},d_r^{1/5}$ 两侧比较，证明 (1)。

对 (3)，采用相邻单元[局部时钟的全尺度换腿式 (8)](../../critical-3d-ising-lorentzian/work/one-clock-four-leg-relay.md)。原式以盒平均量的方差 $g_i\asymp\chi_i/i^3$ 为分母，固定正窗比较后给 $d_r/g_r\le C d_R/g_R$。因 $g_R/g_r\asymp c^2$，有 $d_r\le C d_R/c^2$。代入完整相对损失上盖，并分别与删根所得 $C(d_R+c^2)$、$C(d_R+c)$ 取较小值。故在 $K$ 方向除 $O(d_R)$ 外只须估 $\min(c^2,\sqrt{d_R}/c)$，在 $J$ 方向为 $\min(c,\sqrt{d_R}/c)$。在 $c=d_R^{1/6}$ 或 $c=d_R^{1/4}$ 处分界即得 (3)。这里 (3) 的均匀速度沿用所引换腿输入的证明地位。

因此沿任意两列实半径，只要一端趋于高斯，另端的实际单源非线性便能以同一份两源读数恢复。该非线性是否在所有晚半径上有共同极限仍须由原模型选择。
