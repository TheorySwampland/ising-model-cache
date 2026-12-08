# 一次漂移收敛而振幅发散的正谱

固定 $1<p<3/2$、$0<\varepsilon<1$，写 $g=3-p$、$g_2=3-2p$、$c=3g_2/g^2$。对实数 $b$ 取有限正谱
$$
 d\rho_b(m)=\mathbf1_{0<m<e^{-2}}m^{p-2}
 (\log(1/m))^b\big[1+\varepsilon(\log(1/m))^{-1/2}
                       \cos(\log(1/m))\big]dm ,
 \qquad q_b(r)=\frac1{4\pi r}\int e^{-rm}d\rho_b(m).
$$
以此径向核定义[连续球参与比及漂移恒等式 (4)–(5)](participation-amplitude.md)中的 $f(t)=q_b(t^{1/3})$、$F(t)=\int_0^t f$、$U(t)=\int_0^t f^2$、$C(u)=F(e^{3u})^2/[e^{3u}U(e^{3u})]$。下面选定 $b=k>0$ 使
$$
  C(u)\to c,\qquad \int_{u_0}^\infty(C(u)-c)du\ \text{收敛},
  \qquad q_k(r)\sim\frac{\Gamma(p-1)}{4\pi}r^{-p}(\log r)^k .        \tag{1}
$$
这是正 Yukawa 混合的检验例；其适用对象是径向正谱类。三维原 Ising 谱是否产生这样的振荡仍未知。

令 $A=\Gamma(p-1)/(4\pi)$、$z=\varepsilon\Gamma(p-1-i)/\Gamma(p-1)$。换元 $v=e^u m$ 给
$$
 q_b(e^u)= A e^{-pu}u^b
   [1+u^{-1/2}\operatorname{Re}(z e^{iu})+O(u^{-1})].
$$
在 $|\log v|\le u/2$ 将 $(1-\log v/u)^b$ 换成一的误差至多 $C_b|\log v|/u$，振荡相位保留 $v^{-i}$。此对数矩在 $v^{p-2}e^{-v}dv$ 下有限。$v<e^{-u/2}$ 的积分指数小，另一端 $v>e^{u/2}$ 由 Laplace 指数支付；原截断保证 $u-\log v\ge2$。

在 $F,U$ 的球积分中，对数半径的小端贡献指数小。将上式与其平方分别以径向体积元积分，归一于各自的主项 $(3A/g)e^{gu}u^b$、$(3A^2/g_2)e^{g_2u}u^{2b}$；振荡系数由 $z$ 变为 $zg/(g+i)$ 和 $2z g_2/(g_2+i)$。这是把距上端为 $v\ge0$ 的振荡项沿 $g e^{-gv}dv$ 或 $g_2e^{-g_2v}dv$ 积分。故
$$
 \begin{split}
 C(u)-c &= u^{-1/2}\operatorname{Re}(d_1 e^{iu})+O(u^{-1}),\\
 C'(u) &= u^{-1/2}\operatorname{Re}(i d_1 e^{iu})+O(u^{-1}),\\
 d_1&=2cz\left[\frac{g}{g+i}-\frac{g_2}{g_2+i}\right]\ne0 .
 \end{split}
$$
导数式可直接代入 $(\log C)'=2\partial_u\log F(e^{3u})-3-\partial_u\log U(e^{3u})$，用积分上端的 $3e^{3u}q_b(e^u)$ 和 $3e^{3u}q_b(e^u)^2$，无须微分余项。

写 $Y(c)=(1+\sqrt{1-c})^{-1}$、$d(c)=2\sqrt{1-c}$。漂移恒等式中非负函数的二阶展开为
$$
 P_c(c+x,w)=A_{20}x^2+A_{02}w^2+O((|x|+|w|)^3),\quad
 A_{20}=3Y''(c)/2,\quad A_{02}=1/[3c\,d(c)^3].
$$
因 $w=0$ 时原平方项恒为零，此处无混合二次项。置 $k=(A_{20}+A_{02})|d_1|^2/2>0$，它与 $b$ 无关。代入上面两个振荡展开，$P_c(C,C')$ 为 $k/u$、频率二的三角函数除以 $u$ 及 $O(u^{-3/2})$ 三项之和。于是 $\int_{u_0}^u P_c(C,C')=k\log u+\mathrm{const}+o(1)$。而 $\log[e^{pu}q_b(e^u)]=b\log u+\log A+o(1)$。球积分的连续恒等式 (5) 遂给
$$
 3Y'(c)\int_{u_0}^u(C-c)=(b-k)\log u+\mathrm{const}+o(1).
$$
取 $b=k$ 即得 (1)。同时 $\int[(C-c)^2+(C')^2]du$ 发散，正二次漂移恰产生这个发散的慢变振幅。
