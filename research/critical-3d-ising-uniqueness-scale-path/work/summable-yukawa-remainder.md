# 轴谱控制原二点的绝对可和余项与格胞平均

在[有界角向误差](bounded-angular-error.md)的原临界零场、轴谱及转移谱支撑输入下，写
$$
 S(u)=\int\frac{\rho(dy)}{u+y},\qquad A(u)=u[1+S(u)],\qquad
 K(x)=\int\frac{e^{-|x|\sqrt y}}{4\pi|x|}\rho(dy).
$$
$G(z)$ 是原格二点，$g=\widehat G$。锐化后的误差在 $0<|k|\le c$ 和 $R=|z|\ge2+2|\beta|$ 上满足
$$
 |g(k)-S(|k|^2)|\le C A(|k|),\qquad
 |\Delta^\beta(G-K)(z)|\le C_\beta R^{-3-|\beta|}A(1/R).              \tag{1}
$$
$uS(u)$ 非减且在零处的极限为 $\rho(\{0\})$。因此原轴谱没有零质量原子时，(1) 的两项都是此前有界乘子、$R^{-3-|\beta|}$ 误差的小 $o$。若仅有轴谱对数矩条件
$$
                         \int_{[0,1]}\log(1+1/y)\,\rho(dy)<\infty,    \tag{2}
$$
则原格二点减去连续 Yukawa 混合的格胞平均是 $\ell^1(\mathbb Z^3)$ 中的一个**总和严格为零**的核。采用相邻单元尚待独立复核的[伸缩对数红外上盖 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/1b5c6b95a32ef77e3d899b7b02b74aa10fb82838/research/critical-3d-ising-lorentzian/work/stretched-infrared-bound.md)时，(2) 对指定原模型成立，余项绝对值还可乘以 $\exp[c(\log(2+|z|))^\zeta]$ 求和，每个 $0<\zeta<1/3$ 可取某个 $c>0$。仅 (1) 不需要这个额外输入。

## 在复动量条带中保留真正的轴谱

[有界角向估计](bounded-angular-error.md)已经给实轴上 $0\le g(k)\le C+S(|k|^2)$。再次用该稿的原图、面对角折叠图，固定某一轴 $q_l=K_0 e^{X_l}>0$ 为实数、另一轴作复移。由 $q_l=\tan^2(k_l^{\rm chart}/4)$，此实轴的角度到 $2\pi\mathbb Z$ 的距离平方至少为 $c\min(q_l,q_l^{-1})\ge c K_0 e^{-|X_l|}$，$K_0\le1$。在原图这直接下盖真实三维动量模方；在折叠图，该坐标是两原轴坐标的和或差，相差 $(\pi,\pi)$ 的两根别名项也各有同一到原点的距离下盖。因此在两图的实轴可用
$$
               F\le C[1+S(cK_0e^{-|X_l|})]
                     \le C e^{|X_l|}[1+S(K_0)] .
$$
最后一步是正 Stieltjes 核的逐质量比较。相对于原证明，将真实尺度 $1+S(K_0)$ 保留至反演末端。该稿 (4) 的 $K_0^{-1}$ 可逐字换成 $1+S(K_0)$，由小轴 Poisson 核复移的一次逆角界、另一实轴上式和高斯权给出。取整个加权函数的高次幂再开根的共同全纯上界也作同一替换。

在角条带边界 $M_*=c_0/d$，其中平面实半径为 $d$，所需 $K_0\asymp d^2 M_*\asymp d$。模 $4$ 起始的所有非常数角模在固定小复角邻域的总贡献遂至多为 $C[1+S(d)]/M_*\le C A(d)$，包括去折叠角点，且对共同的小复半径圆盘一致。在低动量选含有最大分量的两次转动，两次半径均与 $|k|$ 可比；$A$ 单调且 $A(cu)\le\max(1,c)A(u)$。这里采用[原轴振子总质量及精确 Stieltjes 公式 (2)](../../critical-3d-ising-lorentzian/work/spectral-binder-sum.md)；该输入给有限 $\rho$ 及轴函数 $S(2[1-\cos k])$，亦固定了加法常数。最后轴上 $2(1-\cos\zeta)$ 与 $\zeta^2$ 之差造成至多 $C|k|^2 S(c |k|^2)\le C A(|k|)$ 的误差，这是在实部可比于 $|k|^2$ 的同一复半径圆盘中逐分母计算所得。于是 $E=g-S(|k|^2)$ 的各纯轴导数有 $|\partial_j^b E|\le C_b |k|^{-b}A(|k|)$，实轴上得 (1) 首式。

按[原格差分的高低频反演](pointwise-difference.md)将 $|k|\asymp u$ 的贡献盖为 $C_j A(u)u^{3+|\beta|}\min(1,(Ru)^{-j})$。在 $u\le1/R$ 用单调性，其余用 $A(u)\le Ru A(1/R)$，取 $j>4+|\beta|$ 后两个几何级数即得 (1) 次式。截断以外的高频按所引非零横动量支撑估计作任意阶分部积分，$A(1/R)\ge1/R$ 允许吸收此项。

## 对同一格胞积分后，绝对可和的误差没有接触常数

令 $C=[-1/2,1/2)^3$，定义所有 $z$（包括 $z=0$）的协方差
$$
 \mathcal K(z)=\int_C\int_{z+C}K(y-x)\,dy\,dx,\qquad e(z)=G(z)-\mathcal K(z).
$$
原点的积分有限。对 $R\ge4$，由 $\rho$ 的正性和 $(1+t)^j e^{-t}\le C_j/(1+t^2)$，Yukawa 核的定阶导数满足
$$
 |\nabla^j K(x)|\le C_j R^{-1-j}\int (1+R^2y)^{-1}\rho(dy)
                  \le C_j R^{-1-j}A(1/R)
$$
于 $|x|\asymp R$。格胞平均位移为零，Taylor 二阶余项及 (1) 因而给 $|e(z)|\le C R^{-3}A(1/R)$。径向按二幂壳相加，所付总量至多 $C\sum_{j\ge0}A(2^{-j})$。积分或几何级数计算给 $\sum_{j\ge0}2^{-j}/(2^{-j}+y)\asymp \log(1+1/y)$ 于 $0<y\le1$，$\rho$ 有限即可付掉 $y>1$。这证明 (2) 下的绝对可和性。上述伸缩红外输入意味着 $A(u)\le C_\zeta\exp[-c_\zeta(\log(1/u))^\zeta]$，因 $S(u)$ 正是 $2(1-\cos k)=u$ 处的原轴值。选较小指数常数即得加权绝对可和性。

(2) 也能直接在原临界自旋上判定，等价于单根格轴的磁化率 $\sum_{q\ge1}G(qe_1)<\infty$。由 (1) 两个轴向级数 $\sum_q G(qe_1)$ 与 $\sum_q K(qe_1)$ 之差绝对收敛，无须 (2)。后一正项和等于 $(4\pi)^{-1}\int -\log(1-e^{-\sqrt y})\,\rho(dy)$，其中被积函数在 $y\downarrow0$ 等于 $\frac12\log(1/y)+O(1)$。由此可用一根原格自旋行的可和性支付三维全部方向的可和余项。

为求误差总和，以格胞常数磁源作连续 Fourier 反演。$\mathcal K$ 的格点乘子为
$$
 \widehat{\mathcal K}(k)=\sum_{v\in2\pi\mathbb Z^3}
          |\widehat{1_C}(k+v)|^2 S(|k+v|^2).
$$
这也可先用任意有限格源的双线性型周期化得到，积分由正性控制。由格胞上的 Parseval，$\sum_v|\widehat{1_C}(k+v)|^2=1$。近原点 $|\widehat{1_C}(k)|^2=1+O(|k|^2)$，所以 $v\ne0$ 的总项至多 $C|k|^2$，$v=0$ 与 $S(|k|^2)$ 之差至多 $C |k|^2 S(|k|^2)$。与 (1) 合用给
$$
            |g(k)-\widehat{\mathcal K}(k)|\le C A(|k|).
$$
(2) 排除零质量原子。两者之差在 $k\to0$ 因此趋零，$\ell^1$ Fourier 连续性即给 $\sum_z e(z)=0$。格胞平均固定了原点的补偿量，比较中无需拟合对角常数。

举例，若 $D\subset\mathbb Z^3$ 是任意有限形状、$D^\square=\bigcup_{z\in D}(z+C)$，则
$$
 \left|\operatorname{Var}_0\sum_{x\in D}\sigma_x-
                 \int_{D^\square}\int_{D^\square} K(y-x)\,dy\,dx\right|
 \le \tfrac12\sum_z |e(z)|\,|D\triangle(D+z)| .                      \tag{3}
$$
这是用平移重叠计数和零总和直接相减。对任意边界键数 $|\partial D|=o(|D|)$ 的序列，误差为 $o(|D|)$，允许很多个连通分量。若只假设 $\rho(\{0\})=0$，同一 $o(|D|)$ 仍成立：对有限格源 $w$，令 $\epsilon=\sum_{x,j}|w_{x+e_j}-w_x|^2/\sum_x |w_x|^2$，动量小球 $|k|\le u$ 内用 $C A(u)$、球外用全域有界乘子及离散 Dirichlet 能量，得每单位 $\|w\|_2^2$ 的误差至多 $C[A(u)+\epsilon/u^2]$。取 $w=1_D,u=\epsilon^{1/4}$。原轴谱在不同起始尺度的径向变化和更高阶磁化仍须选择。
