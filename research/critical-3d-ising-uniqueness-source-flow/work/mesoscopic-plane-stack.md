# 尖锐磁平面的半相关距离

取原三维最近邻临界自由态。沿一列实宽 $R\to\infty$ 假设
$$
 D_R=RJ_R/\chi_R\to\infty,\qquad
 J_R=\sum_{0\le l\le R}(1+l)G(le_1).
$$
不限制 $\chi_R/R^{3/2}$。记 $b_R=b(1/R)$，固定二维光滑紧支窗 $g\ge0$、$\int g^2=1$。法向取第三轴，令
$$
 S_R(j,f)=b_R R\sum_{u\in\mathbb Z^2}f(u/R)\sigma_{(u,j)},\qquad
 v_R^2=E S_R(0,g)^2,\quad
 c_R(k)=\frac{E[S_R(0,g)S_R(k,g)]}{v_R^2}\quad(k\ge0).
$$
对任一可选体场聚点 $X$ 的收敛列，可进一步抽取，使得存在原格整数 $h_R$ 和概率测度 $\rho$ 于 $[0,\infty]$，满足
$$
 c_g J_R\le h_R\le C_g\chi_R/J_R=o(R),\qquad
 c(0)=1,\quad c(t)=\int e^{-tm}\rho(dm)\ (t>0),\quad c(1)=1/2.       \tag{1}
$$
其中 $e^{-t\infty}=0$ 于 $t>0$。在任意固定宏观中心平面 $x_3=T$，取原格层 $j_R(t)=\lfloor RT\rfloor+\lfloor h_R t\rfloor$，允许任意正负 $t$。对任意固定有限组高度及平面测试，包括 $t=s$，
$$
 \big(X_{1/R},\ (S_R(j_R(t),f)/v_R)_{t,f}\big)
    \Longrightarrow\big(X,\ (W_t(f))_{t,f}\big),\qquad
 E[W_t(f)W_s(l)]=c(|t-s|)\int_{\mathbb R^2}f(x)l(x)\,dx .           \tag{2}
$$
$W$ 是独立于 $X$ 的中心高斯族。不同宏观中心的平行平面或不同坐标法向的堆栈给独立副本。收敛包括所有固定混合矩。(1) 允许质量零处的持久相关和质量无穷处的瞬时方差，此时一般只断言有限维收敛。由[尖锐平面的尺度判据](sharp-plane-scale-criterion.md)，这条发散分支本身已强制原体协方差具有连续统多个聚点。

## 两端之间的原格宽度

[平面方差及接触测度](marginal-variance-and-plane.md)给 $v_R^2\asymp b_R^2R^4J_R\asymp D_R$。以下常数与 $k,R$ 无关。对所有整数 $k\ge1$，
$$
 0\le1-c_R(k)\le C_g k/J_R,\qquad
 0\le c_R(k)\le C_g\chi_R/(k J_R).                               \tag{3}
$$
第一式由两层之差的方差得到。原红外二次型在带号测试上用格 Green 算子上盖。对任一横向动量 $p'$，令 $\lambda(p)=2\sum_{i=1}^3(1-\cos p_i)$，均有
$$
 \int_{-\pi}^\pi\frac{|1-e^{ikp_3}|^2}{\lambda(p',p_3)}
                 \frac{dp_3}{2\pi}\le
 \int_{-\pi}^\pi\Big|\sum_{j=0}^{k-1}e^{ijp_3}\Big|^2\frac{dp_3}{2\pi}=k.
$$
横向 Plancherel 给 $\sum_{u}|g(u/R)|^2=O_g(R^2)$，故差的方差 $2v_R^2(1-c_R(k))\le C_g b_R^2 R^4 k$。第二式用 $q(l)=G(le_1)$ 的 MMS 轴上盖。若 $k\le L=\lceil C_g'R\rceil$，对横向位移求和，$|u|_\infty\le k$ 给至多 $C k^2q(k)\le C\chi_k/k$，外部给 $C\sum_{k<l\le L}l q(l)\le C\chi_L/k$，这里用 $\sum_{l\le L}(1+l)^2 q(l)\le C\chi_L$。MMS 固定倍半径版本给同一估计，只改变常数。每个位移至多 $C_gR^2$ 对。若 $k>L$，平面位移数至多 $C_gR^2$，每项至多 $C\chi_k/k^3\le C_g\chi_R/(R^2 k)$，末步由[滑动红外界](relative-momentum-profile.md)。这证明全高度版本的 (3)。特别在 $k_R=o(J_R)$ 时两层的同窗之差均方趋零（取自身标准化），$k_R J_R/\chi_R\to\infty$ 时两窗的归一相关趋零。换任一固定平滑测试同样成立，第二端用非负包络。

法向的**每一个整数步**都有正谱表示
$$
     c_R(k)=\int_{[0,1]} z^k\,\nu_R(dz),\qquad \nu_R([0,1])=1.    \tag{4}
$$
可先取有限横截面的自由边圆柱，把法向长度送到无穷。单步对称转移矩阵是 $A K A$，$A$ 为半层内能的正对角因子，$K(s,s')=\prod_x\exp(\beta_c s_xs_x')$。每个单自旋二阶矩阵的两个特征值 $2\cosh\beta_c,2\sinh\beta_c$ 均正，故 $K$ 正定。除以 Perron 根即得正自伴收缩。以乘窗算符作用在单位 Perron 向量上，所得向量的谱给 (4)，用零步质量归一。最后扩张横截面；有限端相关按自由态的体积极限收敛（GKS 可交换扩张次序），$[0,1]$ 上概率紧性给无限格的同一表示，包括奇步。由 (3) 在大 $R$ 存在最小整数 $h_R$ 使 $c_R(h_R)\le1/2$。式 (3) 给 (1) 的宽度区间，$J_R\to\infty$ 由 $D_R\to\infty$ 和原临界 $\chi_R\gtrsim R$。相邻两步的降幅
$$
    0\le c_R(k)-c_R(k+1)\le\sup_{0\le z\le1} z^k(1-z)\le1/(k+1)
$$
表明 $c_R(h_R)\to1/2$，且在该尺度取整的一个格距误差消失。令 $m=-h_R\log z$（$z=0$ 给 $m=\infty$），在紧化半轴取推前测度的弱聚点 $\rho$。若 $k_R/h_R\to t>0$，则 $e^{-(k_R/h_R)m}$ 在整个紧化半轴上一致趋近 $e^{-tm}$，故 $c_R(k_R)\to c(t)$，在 $t$ 的每个正紧区间一致。相等的 $t$ 用零步恒等式；同一宏观中心的取整在层差中抵消。

## 不同窗共享同一个时间核

引入非负横向位移测度
$$
 \mu_{R,k}=b_R^2R^4v_R^{-2}\sum_u G((u,k))\delta_{u/R}.
$$
对一切 $k\ge0$ 和每个紧窗，其质量一致有界。事实上横向轴 MMS 上盖及壳计数给 $\sum_{|u|_\infty\le LR} G((u,k))\le C_L J_{LR}\le C'_L J_R$，最后的固定倍比较也直接由 $q$ 单调得到。每个固定环 $0<\delta\le |u|_\infty/R\le L$ 上的质量至多 $C_{\delta,L}/v_R^2$，由 $G((u,k))\le C_{\delta,L}\chi_R/R^3$。因而对任一固定 $f,l$ 有
$$
 \sup_{k\ge0}\Big|\frac{E[S_R(0,f)S_R(k,l)]}{v_R^2}
                         -c_R(k)\int f l\Big|\longrightarrow0.      \tag{5}
$$
两个离散窗的交叉卷积 $R^{-2}\sum_x f(x/R)l((x+u)/R)$ 在紧位移区一致逼近连续交叉卷积。减去 $\int f l$ 倍 $g$ 的自卷积，所得连续函数在位移零处为零。先用连续模控制小圆盘，再在余环使用上述一致消失界，便得 (5)。特别用其他单位 $L^2$ 窗，在同一 $h_R$ 上也读出半相关。

每一层自身的四点缺口趋零，由[平面四端配对支撑的交](marginal-variance-and-plane.md)及平移不变性，这对移动层同样成立。任一有限组移动层的非负测试先用[四槽 Hölder 上界](scale-averaged-fourth-response.md)将混合四点缺口压到各自身缺口，再以四点高斯判据及极化得到联合高斯，带号测试用正窗之差。两个不同宏观高度的平行堆栈在 (3) 的第二端，因 $h_R=o(R)$ 且 $\chi_R/J_R=o(R)$。不同法向及一体一面的交叉包络协方差在平面归一前均为 $O(1)$，位移计数对有界宏观中心一致。故不同堆栈交叉二点消失，且体场无论是否高斯，均由[正关联的 Lipschitz 协方差界](sharp-plane-scale-criterion.md)与整个有限层族渐近独立。对体与各层的有限测试使用共同的 Wick 矩上盖得一致可积，故上述独立性也传到每个固定混合矩。若这种发散列存在，[平面方差与增长指数的等价条件](sharp-plane-scale-criterion.md)已推出三维体场子列不唯一。原模型中是否存在这样的发散列，以及此分支的半宽度谱 $\rho$ 是否唯一，仍未定。

## 原格插值的连续时间收敛

任取 $L_R\to\infty$ 且 $L_R\le C J_R$。在 $t=j/L_R$ 处取 $S_R(\lfloor RT\rfloor+j,f)/v_R$，相邻格时刻用线性插值，记作 $Y_R(t,f)$。对任何紧时间区间、有限组固定测试及 $0<\alpha<1/2$，插值过程在 $C^\alpha$ 中紧；随 $L_R$ 取转移谱聚点后得到 (2) 同形的连续高斯过程，时间核以 $L_R$ 代 $h_R$ 取得。特别地，一旦半相关距离 $h_R=O(J_R)$，(2) 在半相关时间上即升级为这种路径收敛，且 $\rho(\{\infty\})=0$、$\int m\,\rho(dm)<\infty$。在另一端，若 $\chi_R/(h_R J_R)=O(1)$，则 $c(t)\le C/t$，$\rho([0,u])\le C' u$，尤其没有质量零原子。两项附加条件可分别使用。

证明连续性要控制原层差的高阶矩。相隔 $k$ 格的归一化层差是法向 $k$ 排格键的磁梯度和，每排系数为 $b_R R f(u/R)/v_R$（总符号仅关乎取向）。所有键系数平方和至多 $C_f k/J_R$。[Fröhlich–Simon–Spencer 的指数型高斯支配，定理 2.1](https://math.caltech.edu/SimonPapers/65.pdf)给该差的矩母函数上盖 $\exp(C_f z^2 k/J_R)$，适用于所有实 $z$。可在偶周期盒上取极限到唯一临界态。对插值的任意两时刻 $s<t$，两端的非整排权重取区间 $[L_Rs,L_Rt]$ 与各单位段的交长。这些权重在 $[0,1]$ 且平方和至多 $L_R(t-s)$。于是对所有固定 $p\ge2$，
$$
 E|Y_R(t,f)-Y_R(s,f)|^p\le C_{p,f}\big[(L_R/J_R)|t-s|\big]^{p/2}.
$$
原点的一点分布由平面方差界紧。取大 $p$，Kolmogorov 不等式先在稍大的 Hölder 指数上一致控制，再用紧嵌入得所述紧性。任一固定插值点与原下取整值的误差由同一键估计在均方趋零，有限维识别遂用 (4)–(5)。在 $L_R=h_R=O(J_R)$ 时，(3) 还给 $1-c(t)\le C t$。令 $t\downarrow0$ 先排除无穷原子，再对 $(1-e^{-tm})/t$ 用单调收敛得一阶质量矩有限。另一端的谱质量上盖是把 $c(1/u)\le C u$ 限制到 $m\le u$。
