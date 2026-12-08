# 接线边界的一臂概率与同宽镜像缺口

用入口的格点窗归一 $b_r=(\operatorname{Var}\sum_x f(x/r)\sigma_x)^{-1/2}$，$b_r^2\asymp (r^3\chi_r)^{-1}$，$\chi_r=\sum_{x\in Q_r}G(x)$，$Q_r=[-r,r]^3\cap\mathbb Z^3$。令 $\pi^+(r)$ 为零场时 $Q_r$ 中原点在全正外边界条件下的磁化。等价地，把固定外邻点合为同一有线点，$\pi^+(r)$ 就是原点接到该点的临界 FK 概率。定义其相对于原体平均磁化均方根的比值
\[
                 A_r=\pi^+(r)\sqrt{r^3/\chi_r}.
\]
对每个充分大的原宽有
\[
          d_r\ge c A_r^{-2},\qquad G_\eta(r)\ge c' A_r^{-4}.       \tag{1}
\]
这里 $d_r=3-E X_r^4$，$\eta$ 取[同宽四阶比较](record-scale-pairing.md)对所有晚宽给出的一档固定噪声。特别地，只要 $\liminf A_r<\infty$，就有正常数缺口和同一精度下的正常数读出增益子列。反之，原窗高斯化要求零场有线磁化与原窗均方根的比值至少按 $d_r^{-1/2}$ 发散。该条件要求有限体零场的一臂估计，其在实际模型所取的宽列上是否成立仍待验证。

## 从有限体零场到无限体弱场

写 $m(h)$ 为原无限体均匀场 $h\ge0$ 的磁化，$P(h)$ 为相对零场的每站压强，场已吸收逆温。对任意整数 $\ell\ge1$，
\[
 m(h)\le \pi^+(\ell)+h\chi_\ell,qquad
 P(h)\le h\pi^+(\ell)+\tfrac12 h^2\chi_\ell.                      \tag{2}
\]
事实上按外自旋条件化，铁磁单调性把原点磁化盖在同场的全正边界有限体磁化下。固定外邻点对内站的作用是一组非负边界场。在有限体将均匀场从零加到 $h$，中心磁化的导数是所有内站与中心的截断二点和。逐站 GHS 表明它至多是去掉均匀场与边界场后的自由体零场二点和；再用铁磁键单调性扩到无限体即至多 $\chi_\ell$。积分两次（第二次用 $P'=m$）给 (2)。该有线约定保留了内点至固定外邻点的原耦合。[Griffiths、Hurst 与 Sherman 的磁化凹性](https://doi.org/10.1063/1.1665211)

## 在同一宽改变磁源强度

对任意整数 $L\ge1$、$t>0$，原格满足
\[
 r^3 P(t b_r)\ge c_0 t^2\frac{\chi_{Lr}}{\chi_r}-C_0 t^4 L^9d_r.   \tag{3}
\]
取边长与 $Lr$ 可比的格点立方 $B$，置 $S=b_r\sum_{x\in B}\sigma_x$。立方内层逐点求和给 $E S^2\ge c L^3\chi_{Lr}/\chi_r$。用 $O(L^3)$ 个原正窗的平移盖立方，各点落入至少一个正平台。四阶截断核定号及四槽 Hölder 界给 $-\kappa_4(S)\le C L^{12}d_r$。Lee–Yang 乘积取 $\log(1+u)\ge u-u^2/2$，得 $\log E\exp(tS)\ge t^2 E S^2/2+t^4\kappa_4(S)/24$，对任意实 $t$ 成立。平铺该立方，应用 FKG 与热力学极限，有 $\log E\exp(tS)\le |B|P(t b_r)$；相对零场压强不受平铺大盒外边界选择影响。除以盒数因子 $\asymp L^3$ 得 (3)。

将 (2) 的 $h=t b_r$ 代入 (3) 并除以 $t^2$，存在与半径无关的正常数使
\[
 c_0\frac{\chi_{Lr}}{\chi_r}-C_1\frac{\chi_\ell}{\chi_r}
  \le\frac{r^3 b_r\pi^+(\ell)}t+C_0 L^9d_r t^2 .                  \tag{4}
\]
左端记为 $D$。若 $D>0$，取 $t=2r^3 b_r\pi^+(\ell)/D$，则
\[
            d_r\ge\frac{D^3}{8 C_0 L^9(r^3 b_r\pi^+(\ell))^2}.      \tag{5}
\]
对 $\ell=r$，由[平面删键定理](../../critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)给出的原模型统一增长 $\chi_{Lr}/\chi_r\ge c L^\gamma$（可取平面删键定理提供的一档 $\gamma>1$），可固定 $L$ 使 $D\ge1$。利用 $r^3 b_r\asymp\sqrt{r^3/\chi_r}$ 得 (1) 首式。第二式使用同宽镜像读出的 $G_\eta(r)\ge c_\eta d_r^2$。这里试探场可随宽改变，最终 (1) 的测量和有线边界均在零磁场，$\eta$ 固定。

## 高斯化所需的跨宽一臂

更一般地，对任意整数 $s\ge1$，取 $\ell=sr$、$L=Ms$。统一增长使一个固定整数 $M$ 足以保证 $D\ge c\chi_{sr}/\chi_r$。由 (5) 化简得到
\[
 A_{sr}\sqrt{d_r}\ge c\,s^{-3}\frac{\chi_{sr}}{\chi_r}
                      \ge c' s^{\gamma-3}.                           \tag{6}
\]
故沿 $d_r\to0$ 的原宽，若选整数 $s=s_r$ 使 $s^{3-\gamma}\sqrt{d_r}\to0$，那么 $A_{sr}\to\infty$。若某个较大尺度 $sr$ 已有 $A_{sr}\le B$，则在原宽有 $d_r\ge c B^{-2}s^{-6}(\chi_{sr}/\chi_r)^2$。这一推论逐宽成立。三维 FK 无限体自由一臂与有限体有线一臂在上界方向不可互换；文献对三维这两种一臂的讨论给的是下界，未提供 (1) 所需的有线上界。[van Engelenburg、Garban、Panis 与 Severo，定理 1.12 后的讨论](https://arxiv.org/html/2510.23423v1)

## 无限体自由 FK 一臂的几何下界

同一磁窗规范还给出方向相反的无限体自由一臂估计。写 $\pi^{\rm f}(r)=\phi[0\leftrightarrow\partial Q_r]$。对任意 $n\ge2r$、$B=Q_n$，有绝对常数 $a>0$ 使
\[
 \pi^{\rm f}(r)\ge |B|^{-1/2}
             \big(a\sqrt{\chi_{\lfloor n/2\rfloor}}-\sqrt{\chi_{2r}}\big)_+ . \tag{7}
\]
确实，在原无限体零场 FK 图上独立着色，写 $S=\sum_{x\in B}\sigma_x=S_<+S_\ge$，按过 $x$ 之全簇的格点无穷范数直径小于或至少 $2r$ 分开。记 $V=E S^2$。由 $E S^4\le3V^2$ 和矩插值，$E|S|\ge\sqrt{V/3}$。在半径为 $\lfloor n/2\rfloor$ 的内立方内逐点求和给 $V\ge c |B|\chi_{\lfloor n/2\rfloor}$。独立簇色消掉异簇对，故 $E S_<^2\le |B|\chi_{2r}$。每个对 $S_\ge$ 有贡献的点都在本簇内连到离它至少 $r$ 的点。因此逐图 $|S_\ge|\le H=\sum_{x\in B}\mathbf1_{\{x\leftrightarrow\partial(x+Q_r)\}}$，而 $E H=|B|\pi^{\rm f}(r)$。用 $E|S_\ge|\ge E|S|-E|S_<|$ 即得 (7)。这一步只用原无限体簇的可着色性与磁四阶的 Wick 上盖。

在入口的统一磁化率增长下，选 $n=Lr$，$L$ 为一个足够大的固定整数，使 $|B|\chi_{2r}\le V/2$。于是所有晚宽都有
\[
 \pi^{\rm f}(r)\ge c\sqrt{\chi_r/r^3},\qquad
 \phi\!\left[\frac{H}{|Q_{Lr}|}\ge c\sqrt{\chi_r/r^3}\right]\ge c . \tag{8}
\]
第二项是对原图的概率。事实上条件着色给 $E S_\ge^2=V-E S_<^2\ge V/2$；给图展开四次幂，仅偶次项保留且系数非负，故 $E S_\ge^4\le E S^4\le3V^2$。对 $S_\ge^2$ 用 Paley–Zygmund 并再用 $H\ge|S_\ge|$，得图上概率下界。式 (8) 不要求 Binder 缺口小。若还使用同一平面删键稿与折叠壳推论的 $\chi_r/r^{3/2}\to\infty$，则 $r^{3/4}\pi^{\rm f}(r)\to\infty$。

即使不用统一增长，若仅假定三维临界二点指数存在，$G(x)=|x|^{-(1+\eta)+o(1)}$ 且 $\eta<2$，则 $\chi_n=n^{2-\eta+o(1)}$。在 (7) 取 $n=\lceil r^{1+\epsilon}\rceil$，对每个固定 $\epsilon>0$，正项最终支配减项。再令 $\epsilon\downarrow0$，得到
\[
             \liminf_{r\to\infty}\frac{\log\pi^{\rm f}(r)}{\log r}
                      \ge -(1+\eta)/2 .                             \tag{9}
\]
故在文献定理 1.12 的三维指数存在假设及其使用的 $\eta\le1/2$ 下，自由无限体一臂至少为 $r^{-3/4+o(1)}$；该定理所给的是 $r^{-5/4+o(1)}$。入口端点 $p_*=3/2$ 对应 (9) 的 $\eta=1/2$。此处使用的辅助自旋符号在求图概率时已积分掉。(7)–(9) 给出的自由一臂下界与 (1) 所需的有线一臂上界方向不同。[三维无限体 FK 一臂的原定理及其假设](https://arxiv.org/html/2510.23423v1)

## 分离镜窗的自由一臂与着色记忆

再取原宽方差一分离镜窗 $X,Y$，非负系数为 $a_x,b_y$，各窗系数和均为 $B_r\asymp\sqrt{r^3/\chi_r}$。选固定 $\theta>0$ 使所有充分大 $r$ 上两支撑的格点无穷范数距离至少 $\lceil\theta r\rceil$。写 $c_r=E[XY]$，$U=-\kappa(X,X,Y,Y)$；对同一原无限体键图独立着色两次，令 $v=\operatorname{Cov}(X_0^2,Y_1^2)$，$w=\operatorname{Cov}(X_0Y_0,X_1Y_1)$。则
\[
 U+v+2w\ \ge\
        \frac{2c_r^3}{B_r^2\,\pi^{\rm f}(\lceil\theta r\rceil)^2}.     \tag{10}
\]
为证，逐簇置 $z_C=a_C b_C$。写 $M_a=\sum_{C:z_C>0}a_C$，$M_b=\sum_{C:z_C>0}b_C$。每个计入 $M_a,M_b$ 的站均连到对面支撑，故 $E M_a,E M_b\le B_r\pi^{\rm f}(\lceil\theta r\rceil)$。逐图 $\sum_C\sqrt{z_C}\le\sqrt{M_a M_b}$，再取期望。对键图分布与簇计数的联合积分测度用 Hölder，得
\[
 c_r^3=(E\sum z_C)^3
     \le(E\sum\sqrt{z_C})^2 E\sum z_C^2
     \le(E M_a)(E M_b) E\sum z_C^2.
\]
两次独立着色给 $2 E\sum z_C^2=U+v+2w$，即得 (10)。也可直接保留实测的 $E M_a,E M_b$，无须换成各向的一臂。

特别地，固定 $c_r\ge\delta>0$ 的高斯化宽上 $U\le C d_r\to0$。若 $B_r\pi^{\rm f}(\lceil\theta r\rceil)\le K$，则 $\liminf\max(v,w)\ge 2\delta^3/(3K^2)$，原间隙实验有正的平方或乘积记忆。在前稿的弥散过窗情形 $U+v+2w\to0$，(10) 反过来迫使该归一化自由一臂发散，至少为 $\sqrt{2\delta^3/(U+v+2w)}$。式 (1) 用有限盒有线一臂判定静态缺口；式 (10) 在原无限体自由图上区分同一静态极限所容的两次着色结构。
