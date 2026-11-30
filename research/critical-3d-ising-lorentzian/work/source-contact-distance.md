# 四点缺口控制两条原磁腿在同一并图内的近遇距离

取精确临界 SQ 尺度，在含四枚分离磁源 $A,B,C,D$ 和一个分离体窗的固定宽度比自由盒中工作。盒子取得足够大，亦可直接取无限体积自由态。磁源可为非负、非零的光滑圆盘源或体源，分别乘原场规范 $b_R R$ 或 $b_R$，配对 $AB\mid CD$。在体窗内部用一个固定非负光滑密度定义格点概率权 $\pi_y$，其支撑到窗边留有宏观正距离。设 $h=h_R$ 为所选 SQ 尺度的轴向二点基准，满足 $b_R^2R^6h\asymp1$。[尺度定义](ordered-packet-supply.md) · [自由盒内点的磁源势](tetrahedron-occupation.md) · [圆盘源的归一化](separated-retarded-bound.md)

定义
$$
 E_R=h^{-1/2}\sum_y\pi_y\sigma_y,\qquad
 d_R=\max_{T=C,D}\{-\kappa_4(A,B,T,E_R)\}.
$$
$E_R$ 是有固定宏观形状的第五个磁化探针，其归一化与原方差规范之比上下有界。$d_R$ 只用两个四磁源读数。取 $0\le r\le cR$，其中 $c$ 小于体窗所留的宏观余量。令 $B_r(y)$ 为边长 $2r+1$ 的立方格盒，体积 $n_r=(2r+1)^3$，$\chi_{2r}=\sum_{|z|_\infty\le2r}G(z)$。

在原两份独立有源电流的完整并图中，$K_1,K_2$ 分别为两条磁腿所在的分量。定义
$$
 S_r=\frac{{\bf1}_{K_1\ne K_2}}{h^2}
      \sum_y\pi_y{\bf1}_{y\in K_2}\frac{|K_1\cap B_r(y)|}{n_r}.
$$
实际模型在每个充分大 SQ 尺度有
$$
                 E S_r\ge c-C\sqrt{d_R\,\chi_{2r}/(n_r h)} . \tag{1}
$$
若在 $p_*<3/2$ 的严格记录上取包络指数 $p'<3/2$，另有 $\sup_{R,r}E S_r^2<\infty$。所以当 $d_R\chi_{2r}\le c_0 n_r h$ 时，以至少固定正概率，**同一实际并图中的两个互不相交分量**有至少 $cR^3 n_r h^2$ 对格点在内窗相距不超过 $r$。全程只读一红一蓝两份有源电流。

## 在同一个近邻盒内计算删域费用

$K$ 表示独立抽取的 $AB$ 源加真空完整分量，$H'=H\setminus K$。写 $F_T(y)=G_H(T,y)$、$F'_T(y)=G_{H'}(T,y)$（删点处取零）。原 SQ 源预算给 $C_H(A,B),C_H(C,D)\asymp1$，$c\sqrt h\le F_T(y)\le C\sqrt h$ 对内窗及其 $r$ 邻域的四枚磁腿成立。由[同一物理并图的分量分解式 (2)](two-current-occupation.md)，对 $m_r(y)=|K\cap B_r(y)|/n_r$ 有准确等式
$$
       E S_r=\frac1{h^2 C_H(C,D)}
              \sum_y\pi_y E_{Q_{AB}}\big[m_r(y)F'_C(y)F'_D(y)\big]. \tag{2}
$$
第二条磁腿在余图中的磁化二点分母已同分量分解的权消去。若把两枚带撇势换回原势，右边至少为固定的 $c$。确实，一访公式在每枚 $B_r(y)$ 上给 $E m_r(y)\ge c h$。

两访上界对重复格点也成立，故
$$
 E m_r(y)^2\le \frac{Ch}{n_r^2}
           \sum_{x,x'\in B_r(y)}G(x-x')
          \le Ch\,\frac{\chi_{2r}}{n_r}.
$$
各 $\Delta F_T=F_T-F'_T\ge0$，且至多 $C\sqrt h$。由[原磁腿删域恒等式](magnetic-component-deletion.md)，
$$
 \sum_y\pi_y E\Delta F_T(y)=
   \frac{\sqrt h\,[-\kappa_4(A,B,T,E_R)]}{2 C_H(A,B)}
          \le C\sqrt h\,d_R.
$$
在 (2) 中的势积损失至多 $C\sqrt h(\Delta F_C+\Delta F_D)$。对 $y,K$ 的共同测度用 Cauchy–Schwarz，上述两项平方预算给损失至多 $C\sqrt{d_R\chi_{2r}/(n_r h)}$，得到 (1)。这保留了格点距离，包含 $r=0$ 时 $S_0=0$ 所强制的 $d_R\ge c h$。

## 同一记录上近遇的格点对数

对 (2) 的两份 $y,y'$ 报告，用余图蓝分量的两访换源。乘回余图磁腿权以后，它至多为 $ChG(y-y')$；原图上盖同时消除了对 $K$ 的依赖。红分量对 $x,x'$ 的两访亦至多 $ChG(x-x')$。这给
$$
 E S_r^2\le C\sum_{y,y'}\pi_y\pi_{y'}
 \frac{G(y-y')}{h}\,
 \frac1{n_r^2}\sum_{\substack{x\in B_r(y)\\x'\in B_r(y')}}
                  \frac{G(x-x')}{h}.
$$
对两个格核用 Cauchy–Schwarz 并平均盒位移。对任意固定位移差 $|s|_\infty\le2r$，$\sum\pi_y\pi_{y'}G(y-y'+s)^2/h^2$ 在严格记录上一致有界，来自 $\pi_y\le CR^{-3}$ 和放缩径向平方核的局部可积性。这就给二阶矩结论。当 (1) 大于固定正量，Paley–Zygmund 使 $S_r$ 以正常数概率大于正常数。换回原始计数即得题首的格点对数。[严格记录的平方可积估计](overlap-square-screen.md) · [原磁分量的两访公式](tetrahedron-contact.md)

特别地，若 $d_R\to0$，严格记录的包络使 $\chi_{2r}/n_r\le C h(R/(r+1))^{p'}$。选 $r=\lceil K R\,d_R^{1/p'}\rceil$、固定足够大 $K$，最终 $r/R\to0$，匹配上面的正概率下界。此处只用这两个四点读数趋零。若要证明原四点函数有尺度无关的缺口，尚须把已计数的近遇事件与四个原端点同属一簇的概率作定量比较。[两份极限占据的近遇结论](two-current-occupation.md)
