# 三次响应的热记录与首次转折

在同温 Lee–Yang 零点上按三次磁响应抽样：从磁化率权 $\mu(dy)=2\,d\mathfrak n_\beta(y)/(\chi y^2)$ 出发，再按 $y^{-2}$ 大小加权并归一，得到 $\nu$。写
$$
 s=\frac{h_b}{\sqrt M}=\sqrt{\frac{20D}{D_6}},\qquad
 X=s^2/y^2,\qquad E_\nu X=1 .
$$
在任意高温态，真实首次转折满足 $H_1\ge\sqrt{4/15}\,s$（约 $0.5164s$）。证明同时使用零点表示与磁化率关于场平方的完全单调性。在平方边际分支 $p_*=3/2$，存在真实高温趋临界列使
$$
 \liminf \frac{H_1}{s}\ \ge\ \frac{\sqrt{W_*}}4\ >\ \frac12 ,
 \qquad \frac{4-2^{4/3}W_*^{-1/3}}{3W_*}=\frac15,\quad W_*>4 .       \tag{1}
$$
这里 $W_*$ 是上式在 $W>4$ 的唯一解，$\sqrt{W_*}/4\approx0.50168$。该列还对全部固定实场给出下述三次响应曲线。尺度 $s$ 由四、六阶零场响应直接给出，(1) 给出仅由这列温度的三次响应曲线得到的下界；全温度常数见 (2a)。[四、六阶响应与首次转折](first-turn.md)

## 真实三场强比值

置 $Q(h)=[f(2h)-f(4h)]/[f(h)-f(2h)]$，$h=\sqrt u\,s$。把 $t=uX$ 代入原零点公式，
$$
 Q(h)=\frac{E_\nu[w(t)r(t)]}{E_\nu w(t)},\qquad
 w(t)=\frac1{(1+t)(1+4t)},\qquad
 r(t)=\frac{4(1+t)}{1+16t}=\frac14+\frac{15}{4(1+16t)} .
$$
两因子都随 $t$ 下降，故 $E(wr)\ge(Ew)(Er)$。写 $R(W)=E_\nu(1+WX)^{-1}$，得
$$
                    Q(\sqrt u\,s)\ge \frac14+\frac{15}4 R(16u).
                                                                    \tag{2}
$$
Jensen 给 $R(W)\ge(1+W)^{-1}$，故一切 $h<s/2$ 都有 $Q(h)>1$，证明全温度界。使 $R$ 在 $W$ 的某个较大值超过 $1/5$，由其单调性便能一次排除该值以前的所有首降。

## 用实场磁化率的完全单调性改进全温度下界

[同温电流分量分解 (8)](current-deletion.md)给 $z\mapsto m'_\beta(\sqrt z)$ 完全单调，特别是其二阶导数非负。在零点律下，$m'_\beta(\sqrt z)/\chi=E_\mu[(1-z/y^2)/(1+z/y^2)^2]$。对 $z$ 求两次导数，单个频率给 $2y^{-4}(5-z/y^2)/(1+z/y^2)^4$。固定 $h>0$，置 $x=h^2/y^2$，在 $z=32h^2$ 使用非负性，换到三次响应权 $\nu$，得到
$$
 E_\nu G(x)\ge0,\qquad G(x)=\frac{32x(5-32x)}{(1+32x)^4}.
$$
另一方面令 $K(x)=(1-4x)/[(1+x)(1+4x)(1+16x)]$，则 (2) 前的精确公式给 $Q(h)-1=3E_\nu K/E_\nu w$。使用以下对所有 $x\ge0$ 成立的有理不等式，
$$
 x+4K(x)-\tfrac{11}{2}G(x)>\tfrac4{15}.
$$
其精确核验如下。把左端减去右端后乘以 $15(1+x)(1+4x)(1+16x)(1+32x)^4$，所得多项式的系数从常数到八次依次为
$$
 (56,-6341,111771,6105132,24470976,-315064320,115474432,1178599424,1006632960).
$$
用 $P_0=P,P_1=P',P_{j+1}=-\operatorname{rem}(P_{j-1},P_j)$ 作 Sturm 除法，零点右侧的符号依次为 $(+,-,-,+,-,-,-,+,+)$，在正无穷为 $(+,+,+,-,-,-,+,-,+)$。两者均有四次变号，且 $P(0)=56$，故全半轴为正。

现有 $E_\nu x=(h/s)^2$，$0<w\le1$。因此只要 $h/s\le\sqrt{4/15}$，就有
$$
 Q(h)>1+\tfrac34\left(\tfrac4{15}-(h/s)^2\right),
 \qquad H_1\ge\sqrt{4/15}\,s .                                       \tag{2a}
$$
这个正余量覆盖由零开始的整段实场，适用于每个温度。下文的温度选取另给出可随温度扩大场强时的响应下界。

## 对四、六阶响应选取温度

以三次响应 $d=D(\beta)$ 作温度参数。它随耦合不减且在亚临界区间解析，结合其发散即得严格递增。固定场平方 $y$，用
$$
 C_\beta(w)=E_\nu(1+wX)^{-2}
   =-\frac6D\left.\partial_y f_\beta(\sqrt y)\right|_{y=w s^2}.
$$
在固定物理场比较不同温度时，未归一化的 $-\partial_y f_\beta(\sqrt y)$ 随耦合增加。这由相邻温度之差关于 $y$ 完全单调得到，高温耗尽可先对增量取 Laplace 表示再求正点导数。[逐键完全单调性 (7)](free-cube-turn.md)

平方边际分支有 $D=\chi^{4+o(1)}$、$D_6=\chi^{7+o(1)}$。后者下界由 $M\ge1$，上界由六点近远分离估计与 $r=\chi^{2/3+o(1)}$；所有温度幂次均在同一原模型中。[四阶幂次与磁化率权热记录](thermal-sequence.md) · [六点估计 (6)](https://github.com/TheorySwampland/research-atlas-cache/blob/9afd293ac2dfe6829ce45114c19ac8ed98e45f70/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/response-crossover.md)

于是 $\log D_6/\log d\to7/4$。对 $\epsilon_j\downarrow0$，取 $d_j\to\infty$，使本温度的 $D_6/d^{7/4-\epsilon_j}$ 不小于它从固定起点到 $d_j$ 的全部早期值。可这样选，因为每个固定 $\epsilon>0$ 时此比值趋于无穷。对任意固定 $0<b\le1$，较高温度 $d=bd_j$ 满足
$$
 D_6(bd_j)\le b^{7/4-\epsilon_j}D_6(d_j),\qquad
 s(bd_j)^2\ge b^{-3/4+\epsilon_j}s(d_j)^2 .
$$
在物理场 $h=\sqrt w\,s(d_j)$ 使用上述单调性，再对较高温度的 $C$ 用 Jensen，可得
$$
 \liminf_j C_{\beta_j}(w)
 \ \ge\ \sup_{0<b\le1}\frac b{(1+w b^{3/4})^2}
 =\psi(w)=
 \begin{cases}
 (1+w)^{-2},&0\le w\le2,\\[1mm]
 2^{4/3}/(9w^{4/3}),& w\ge2 .
 \end{cases}                                                        \tag{3}
$$
各个固定 $w$ 共用同一列。这是对四阶权保留的场曲线；(3) 在大 $w$ 的幂为 $-4/3$，直接在本温度用 Jensen 只给 $-2$。同一个估计可以直接读取真实二幂差分。因 $D s^2/6=\chi/M$，有
$$
 \frac{D_f(\sqrt u\,s)}{\chi/M}=\int_u^{4u} C_\beta(w)\,dw.
$$
所以每个固定 $u\ge2$ 的下极限至少为 $(2^{4/3}/3)(1-4^{-1/3})u^{-1/3}$。单独对本温度的 $X$ 作 Jensen 仅保证此差分至少为 $3u/[(1+u)(1+4u)]$。

还能让所测场随温度改变。记固定记录起点为 $d_0>0$、$a_j=3/4-\epsilon_j$。在 $1\le w\le(d_j/d_0)^{a_j}$ 取 $b=w^{-1/a_j}$，对应的 $bd_j$ 始终在真实温区，且本温度记录给 $C_{\beta_j}(w)\ge w^{-1/a_j}/4$。因此在整段 $1\le u\le(d_j/d_0)^{a_j}/4$ 同时有
$$
     D_f(\sqrt u\,s)
          \ \ge\ c\,(\chi/M)\,u^{\,1-1/a_j}.
$$
常数对所有充分大的 $j$ 一致。在该列上 $d_j=\chi^{4+o(1)}$，故场平方比上端是 $\chi^{3+o(1)}$，而差分下盖的幂趋于 $-1/3$。

若 $G_c(ne_1)\asymp n^{-3/2}(1+\log n)^a$，$a\ge0$，可在一个随温度扩大的区间去掉这个指数误差。确实，$D$ 的反泡下界与树上界给 $\log D=4\log\chi+O(\log\log\chi)$。又 $z=\chi/u_r\gtrsim(1+\log r)^{-3a/2}$、$u_r\asymp r^{3/2}(1+\log r)^a$，故 $r=\chi^{2/3}(\log\chi)^{O(1)}$。六点上界 $D_6\lesssim r^6\chi^3$（用 $g\le C$ 及 $g^{3/2}(1+\log_+(1/g))^{3/2}\le C$）与 $D_6\ge(10/3)D^2/\chi$ 遂给 $\log D_6=7\log\chi+O(\log\log\chi)$。[正则对数分支的长度界](length-comparison.md) · [六点空间积分上界](intrinsic-response.md)

写 $x=\log d$、$b(x)=\log D_6(\beta(d))$，故在固定大起点 $x_0$ 以后有 $|b(x)-7x/4|\le C_0\log x$。任给充分大的 $L$，置 $\epsilon=4(C_0+1)\log(2L)/L$，在 $[x_0,2L]$ 取 $b(x)-(7/4-\epsilon)x$ 的最大点。终点数值至少 $2L\epsilon-C_0\log(2L)$，而 $x\le L$ 时至多 $L\epsilon+C_0\log(2L)$，所以最大点 $x_j\in[L,2L]$。取间隔增大的 $L$ 就给出上述记录，并有 $\epsilon_j\le C\log x_j/x_j$。因此存在固定 $c,C>0$，使该列上
$$
 \frac{D_f(\sqrt u\,s)}{\chi/M}\ \ge\ c u^{-1/3}
 \qquad\left(1\le u\le
       \exp\!\left[\frac{\log\chi}{C\log\log\chi}\right]\right).      \tag{5}
$$
确实在此区间 $\epsilon_j\log u$ 有界，而 $1/a_j-4/3=O(\epsilon_j)$，且场区间落在上一段的记录范围中。先前的正则对数上界给 $H_1/h_0\le(\log\chi)^{O(1)}$。在此分支上 $s/h_0$ 及其倒数也至多为对数幂，这可直接将上述三、五阶磁化导数界代入 $s^2=20D/D_6$，再用 $h_0^2=\chi/(r^3u_r^2)$ 验证。因而 (5) 覆盖场平方比至少为一的首降区域，也覆盖其后任意固定对数幂倍数的相应场。

## 返回首次转折

因 $R(W)=W^{-1}\int_0^W C_\beta(w)\,dw$，对 (3) 用 Fatou 即得
$$
 \liminf_j R(W)\ge
 \begin{cases}
 (1+W)^{-1},&0\le W\le2,\\[1mm]
 [4-2^{4/3}W^{-1/3}]/(3W),&W\ge2 .
 \end{cases}                                                        \tag{4}
$$
右侧严格下降，在 $W=4$ 为 $(4-2^{2/3})/12>1/5$，且趋于零。因此对每个固定 $4<W<W_*$，(4) 使 $R(W)>1/5$ 于列上所有充分大的指标。再用 (2) 排除 $h\le s\sqrt{W}/4$ 的全部首次转折，最后令 $W\uparrow W_*$，即得 (1)。

同一列上的三次响应权还必须对远端零点给出定量质量。对固定 $K\ge1$，在 $y<Ks$ 上有 $(1+wX)^{-2}\le(1+w/K^2)^{-2}$。在 (3) 取 $w=64K^6$，得
$$
     \liminf_j \nu_{\beta_j}\{y\ge Ks\}
       \ \ge\ \left(\frac{2^{4/3}}{2304}-\frac1{4096}\right)K^{-8}.
$$
这是按四阶响应而非磁化率抽样的尾界。它与 (1) 都以本温度的实际 $s$ 为单位；尚不保证 $H_1/h_0$ 在该列有界。
