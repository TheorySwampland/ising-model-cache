# 原均匀正场的轴向转移谱重建整个宏观涨落场

取题设最近邻临界模型，在整张格上施均匀场 $H>0$。记 $C_H(z)=\langle\sigma_0;\sigma_z\rangle_H$，$\chi(H)=\sum_z C_H(z)$，结构因子取 $\widehat C_H(k)=\sum_z C_H(z)e^{-ik\cdot z}$。对每个 $0<\alpha<1$ 都有不依赖 $H$ 的格点估计
$$
 \big|\widehat C_H(k)-\widehat C_H(|k|e_1)\big|
      \le C_\alpha\chi(H)|k|^\alpha,\qquad 0<|k|\le c.               \tag{1}
$$
这里的误差用真实带场总磁化率计价，故在 $H\downarrow0$ 与动量趋零的速度任意时都可使用。

设 $r^3P_{\rm lat}(b_r)\le K$，$H=h b_r$，$h$ 在固定正内紧区间，令 $n/r=L\to\infty$。将[实际轴向转移谱 (2)](field-transfer-mass.md)中按磁化率加权的测度 $r^3 b_r^2\,d\mu_H(\lambda)$ 依
$$
                   m=2n\sinh(\lambda/2)
$$
推前到 $[0,\infty]$，写作 $\eta_{r,n}$，其总质量 $r^3b_r^2\chi(H)\le C$。取 $Z(f)=L^{-3/2}b_r\sum_x f(x/n)(\sigma_x-E_H\sigma_x)$。对实紧支光滑窗，
$$
 \operatorname{Cov}(Z(f),Z(g))=
 \int\frac{d^3p}{(2\pi)^3}\,\overline{\widehat f(p)}\widehat g(p)
       \int_{[0,\infty]}\frac{m^2}{m^2+|p|^2}\,d\eta_{r,n}(m)
     +O_{f,g,K,h,\alpha}(n^{-\alpha}).                               \tag{2}
$$
因而在任何 $\eta_{r_i,n_i}\Rightarrow\eta$ 的原格子列，全部固定窗的中心化场及混合矩趋于同一高斯场。其位移协方差恰为
$$
  \eta(\{\infty\})\,\delta_0(dx)+
       \int_{(0,\infty)}\frac{m^2 e^{-m|x|}}{4\pi |x|}
                                   \,d\eta(m)\,d^3x .                  \tag{3}
$$
$m=0$ 处的谱重逃出该盒宽，$m=\infty$ 处给白噪声，其余分量逐质量给三维 Yukawa 核。白噪声强度在所有这些极限中有共同的正下界。特别地，原均匀场的非白宏观涨落有完整的 Euclidean 对称、所有平面反射正性和明确的广义自由场谱。下文的角向估计针对真实带场的结构因子。

## 原格与偶子格上的角向估计

写 $F=\widehat C_H/\chi(H)$。由 FKG、普通协方差正定性和正场磁化率可和，$0\le F\le1$ 于整个实动量环面，且 $F$ 连续。固定第三动量 $v$，在原图 $(k_1,k_2)$ 和面对角图 $(k_1+k_2,k_1-k_2)$ 中，后者的实密度为 $F_{\rm e}=(F(k_1,k_2,v)+F(k_1+\pi,k_2+\pi,v))/2$。两张图在固定剩余实动量时，各轴纤维都是正的圆周 Poisson 核混合。具体在原坐标，顶点面反射来自给定面自旋后的镜像独立，键面反射来自穿面矩阵 $(e^{\beta_c ab})_{a,b=\pm1}$ 的正定性；均匀场分入反射两侧，中心化观测可以直接代入反射二次型。在偶子格上，对角顶点面在折叠坐标中同时给整数与半整数反射。两种 Hankel 矩阵的正性给 $a_j=\int_{[0,1]}u^{|j|}d\nu(u)$；因磁化率有限，单轴纤维连续，无 $u=1$ 的零频原子。横向 Fourier 局域化先给几乎所有纤维，在穿孔的实法向上，由 $F$ 的连续性及正核的局部正规族延至每个横向实动量。[原格与对角子格的谱构造 (3)–(4)](../../critical-3d-ising-lorentzian/work/lattice-magnetic-cone.md)

在一张图中用 $q=\tan^2(k_j/4)$ 作单轴变量，取包含该实角的符号支。每个 Poisson 核关于复 $q$ 正比于 $(1+q)^2/[(q+a)(q+a^{-1})]$，$a>0$；常数项单列。若 $|\arg q|\le\pi-\delta$，实参考 $|q|$ 的正核比较使模至多为 $C\delta^{-2}$。在 $|q|\le1/2$ 时，因一个根参数至少为一，只需 $C\delta^{-1}$。这两式均已用实密度的全局上界一，故不损失任何逆动量因子。

固定整数 $b\ge2$，令 $q_j=K e^{X_j}$，$0<K\le1$。以 $G$ 表示当前图中的 $F$ 或 $F_{\rm e}$，对实 $(X_1,X_2)$ 把 $G^b$ 乘 $e^{-X_1^2-X_2^2}$。单独将一个 $X_j$ 平移 $i\theta$，其二维 $L^2$ 范数在 $|\theta|=\pi-\delta$ 至多
$$
          C_b\delta^{-b}+C_{b,N}K^N\delta^{-2b}\qquad(N\ge1).
$$
所移轴的 $|q_j|>1/2$ 只在 $X_j>\log(1/(2K))$，该处高斯支付任意指定的 $K$ 幂。在两根轴的正负方向分别作 Fourier 轮廓平移及 Plancherel，给二维 Fourier 变换乘 $e^{(\pi-\delta)\max(|\xi_1|,|\xi_2|)}$ 后同一 $L^2$ 上界。在 $|\operatorname{Im}X_1|+|\operatorname{Im}X_2|\le\pi-2\delta$ 处作反演，额外代价为 $\|e^{-\delta\max |\xi_j|}\|_2=C/\delta$。同理对 $G$ 本身作延拓，两份解析函数在实开集相等于相应幂次，故可在延拓后取模的 $b$ 次根。当 $|q_j|/K$ 在固定正内紧区间时，解去高斯因子即给
$$
       |G|\le C_b\delta^{-1-1/b}
               +C_{b,N}K^{N/b}\delta^{-2-1/b}.                       \tag{4}
$$
对幂 $b$ 作延拓使二维 Fourier 反演所付的余量降低为 $1/b$。此处两个坐标共用同一个复解析代表。

在实转动圆上写 $(k_1,k_2)=d(\cos z,\sin z)$，$M=e^{2|\operatorname{Im}z|}$。取 $M_*=c_0/d$，$c_0$ 为充分小的绝对常数。为明确两张图的适用范围，按实角选择原轴或转过 $\pi/4$ 的坐标，使两方向余弦的绝对值均有固定正下界。在 $M\ge2$，对应两个复分量的模均 $\asymp d\sqrt M$，两分量平方的幅角绝对值之和至多 $\pi-c/M$：两个分量幅角的正切绝对值之积为 $\tanh^2(\operatorname{Im} z)$，这两项在选中的图内可比。以 $q_j$ 代平方引起 $O(d^2M)$ 的幅角变化。$M\le M_*$ 时该变化小于 $c/(2M)$。在 $M$ 有界时同样有固定解析余量。折入的角点 $F(k_1+\pi,k_2+\pi,v)$ 在本两变量的共同固定复邻域中有界，在原图对 $q_j$ 位于一的邻域用 (4) 即得。因此由两倍 $F_{\rm e}$ 减去角点，恢复同一个 $F$。两张图在相交的实角扇区相合，解析唯一性把它们接至整个条带 $M\le M_*$。[格点余角与条带的详细构造](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md)

在条带两边界取 $K\asymp d^2 M_*$、$\delta\asymp1/M_*$，用 $N\ge 2b$ 吸收 (4) 的第二项，得 $|F|\le C_b M_*^{1+1/b}$。立方格的轴交换及符号对称使角函数具有周期 $\pi/2$。沿两边界移动 Fourier 轮廓，频率 $4j\ne0$ 的系数至多 $C_b M_*^{1+1/b-2|j|}$。求和即得同一圆上任意两实点的差至多 $C_b d^{1-1/b}$。将一个最大坐标先与另一坐标转到一根轴，再与第三坐标转到最终坐标轴，两步 $d$ 均与 $|k|$ 可比。令 $1-1/b\ge\alpha$ 得 (1)。

## 从原转移谱到全部磁窗

归一协方差严格等于 $r^3 b_r^2\sum_{z} C_H(z)n^{-3}\sum_x f(x/n)g((x+z)/n)$，内和的 Riemann 误差在 $z$ 上一致为 $O_{f,g}(n^{-1})$。连续卷积 Fourier 反演后出现 $r^3 b_r^2\widehat C_H(p/n)$。在 $|p|\le c n$ 用 (1) 换至轴上，大频率尾由两窗的快速衰减支付。轴上精确乘子由[转移谱公式 (2)](field-transfer-mass.md)给出，把其中 $4n^2\sin^2(|p|/(2n))$ 换为 $|p|^2$ 的绝对乘子误差至多 $C|p|^2/n^2$，一致于所有质量。对 $p$ 积分即得 (2)。在 $p\ne0$，极限乘子在 $m=0,\infty$ 分别连续取 $0,1$，故弱收敛和支配收敛给所有平滑窗极限。用[中心化均匀场的全阶展开 (1)](uniform-field-fluctuation.md)传至高斯联合律及全部混合矩；有限格距在任意固定特征频率的余项为 $O(L^{-3/2}+n^{-\alpha})$。协方差在 $L^2$ 上有统一算子上盖，由此可逼近锐盒（格和边界层误差取 $i\to\infty$ 后再缩层）。固定任意 $s>0$，在同一均匀场用边长 $\lfloor sn\rfloor$ 的单位盒方差下界，即原[局部中心极限 (3)](uniform-field-fluctuation.md)。以该盒的体积为分母，它给 $c\le\int\prod_j(1-|x_j|/s)_+\,d\Gamma(x)$，$\Gamma$ 为 (3)。令 $s\downarrow0$ 得 $\eta(\{\infty\})=\Gamma(\{0\})\ge c$。

因此在**同一批内半径**上，若有一列 $n/r\to\infty$ 在 $c/n\le\lambda\le C/n$ 的原转移质量中保有正量归一磁化率，则可实现连续统种不同的非白高斯场。取共同子列使 $\eta$ 收敛；这时 $B=\eta((0,\infty))>0$。依次改取 $\lfloor s n\rfloor$，$s>0$，只把有限质量乘以 $s$。每个 $p\ne0$ 的谱密度严格随 $s$ 增加；任一非零实光滑窗的方差也严格增加。$s\downarrow0$ 和 $s\uparrow\infty$ 的端点分别是强度 $\eta(\{\infty\})$ 和 $\eta(\{\infty\})+B$ 的白噪声，可用足够慢趋于零或无穷的 $s_i$ 在原格对角实现，仍令 $s_i n_i/r_i\to\infty$。这些全空间高斯律彼此奇异：谱密度有界且绝对连续，故窗平移间协方差趋零；用 Wick 即得平方窗读数的空间平均在 $L^2$ 趋于其方差，对每一对律可取共同几乎处处收敛子列区分它们。反过来任一非白聚点必在某个这样的原转移质量区间保有正量，由 (2)–(3) 得到。是否实际有这种质量集中，及此信息如何在不同零场起点间选择同一律，仍待判定。
