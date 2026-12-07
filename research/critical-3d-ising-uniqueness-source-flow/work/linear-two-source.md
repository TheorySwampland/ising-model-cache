# 两枚分离高斯源在线性精度上检出四阶缺口

固定 $g_y(x)=e^{-|x-y|^2/2}$，$g=g_0$，$e=e_1$。取 $D>2$ 及 $\Omega=B(De,1/4)\times B(2De,1/4)$，赋归一化体积。$R$ 是任意实半径，$X_R=X_{1/R}$ 使用[原参考窗归一化](../input/foundation.md)。记
$$
 Q_R(f,k)=E X_R(f)X_R(k),\quad B_R(f_1,f_2,f_3,f_4)=-\kappa_4(X_R(f_1),\ldots,X_R(f_4)),\quad a_R=B_R(g,g,g,g).
$$
重复槽以下写幂。$a_R\asymp d_R=3-E X_R(\psi)^4$，$Q_R(g,g)\asymp1$。两侧比较可由正窗覆盖、平移及四槽 Hölder 得到。下文所有常数允许依赖测区，$a_R$ 可以趋零。对 $F=g_{y_1}+g_{y_2}$ 和实际格键 $J_R(hF)=R\log[m_{hF}(e)/m_{hF}(0)]$，取
$$
 K_R(F)=-8\lim_{h\downarrow0}\frac{J_R(hF)-J_R(hF/2)}{h^2}.
$$
则有 $c,C>0,R_0<\infty$ 使对每个 $R\ge R_0$，
$$
 c a_R\ \le\ \|K_R(F)\|_{L^2(\Omega)}\ \le\ C a_R.                    \tag{1}
$$
下界把此前的[指数模数](two-source-modulus.md)提高至和上界相同的阶。证明在四点趋零的同一批尺度上保留其相对形状。进一步，两个**真实固定磁强**的读数也满足
$$
 c h^2 a_R\le \|J_R(hF)-J_R(hF/2)\|_{L^2(\Omega)}\le C h^2 a_R,
       \qquad 0<h\le h_0,\ R\ge R_0 .                                 \tag{2}
$$
固定小磁强和 $R$ 的量词相互独立。[实磁强余项和固定位置读取](two-strength-response.md)

## 四点趋零时保留标记腿

写 $N_R=R^3 b_R$，并定义
$$
 L_R(F,x)=N_R E[\sigma_0X_R(F(x+\cdot))],\qquad
 T_R(F,x)=-\frac{N_R}{a_R}\kappa_4(\sigma_0,Y_x,Y_x,Y_x),\quad Y_x=X_R(F(x+\cdot)).
$$
正测试的 $B_R$ 逐格非负，且 $B_R(v,v,H,J)\ge0$ 对任意带号 $v$ 和非负 $H,J$ 成立。后一式来自原零场使 $\operatorname{Cov}_h(X_R(H),X_R(J))$ 对任意实场方向取极大，在零处求两次导数即可。由这族半正定形式的 Cauchy–Schwarz 得四槽 Hölder。[Ding–Song–Sun 的协方差比较](https://arxiv.org/abs/2107.09243) · [四槽上界的推导](scale-averaged-fourth-response.md)

在中心和 $x$ 的每个固定复紧集上，平移高斯及其导数由一个正快降包络 $H$ 支配。用参考窗的格平移覆盖 $H$，系数之和一致有界。因此 $B_R(H^4)\le C_H a_R$。要保留裸标记 $\sigma_0$，将各端共同平移至 $\psi=1$ 内的 $\gtrsim R^3$ 枚格点，三个移动窗用更宽的共同包络支配。再用四槽 Hölder 即给 $N_R[-\kappa_4(\sigma_0,X_R(H)^{[3]})]\le C_H a_R$。该证明在任意实平移位置还有一致上盖，可通过整体格移再把宽高斯分块，三个槽允许各自的格块编号；四槽界与平移无关。[原格标记的平移平均](site-saturation.md)

沿任意 $R_i\to\infty$ 可以同时提取协方差切线 $Q$ 和 $B_R/a_R$ 的极限 $\mathcal B$。后者是正的平移不变缓增测度，$\mathcal B(g^4)=1$。具体地，在任一组边长一的宏观格块上，四槽 Hölder 给归一测度的质量统一有界，且常数与四个格块的位置无关。因此局部弱紧性、尾部分块求和和稠密测试均可用；共同格平移逼近任意连续平移。半正定不等式保留在 $\mathcal B$ 上。对 $L_R,T_R$ 的局部一致解析极限 $L,T$，把标记点乘 $R^{-3}k(x)$ 作原格求和，给
$$
 \int k(x)L(F,x)\,dx=Q(F,k),\qquad
 \int k(x)T(F,x)\,dx=\mathcal B(F,F,F,k).                              \tag{3}
$$
这也对带号 Schwartz 测试成立，先截断尾部再用上述块界。连续代表和位置导数由正规族唯一识别。对每个正高斯和，$L$ 在任意实紧位置集严格为正。对原格取真正一步而后取极限，有
$$
 K_R(F)/a_R=R[(T_R/L_R)(F,e/R)-(T_R/L_R)(F,0)]
       \longrightarrow \partial_1(T/L)(F,0).                            \tag{4}
$$
这里先用正的 $a_R$ 归一，再使用位置导数界，格键放大始终保留。式 (4) 亦给 (1) 的上界。

## 在同一张四点测度上比较重合与远离

若 (1) 的下界失败，取上述子列使 (4) 的极限在 $\Omega$ 的平方平均为零。将导数乘以 $L^2$ 后得到中心的实解析恒等式，可从开球乘积延至任意两中心。共同平移与坐标置换给对每个 $F=g_a+g_b$，$T(F,x)/L(F,x)$ 不随观察点 $x$ 变化。在 (3) 中取 $k=F$ 确定常数，遂有
$$
 \mathcal B(F^3,k)=\frac{\mathcal B(F^4)}{Q(F,F)}Q(F,k)                 \tag{5}
$$
对所有带号 $k$ 成立。

取 $A=g$，$B=g_{te}$，$q=Q(A,A)>0$。把两个中心重合，(5) 给
$$
 \mathcal B(A^3,B)=Q(A,B)/q,\qquad \mathcal B(A,B^3)=Q(A,B)/q .
$$
二点的多项式聚类使两者在 $t\to\infty$ 时趋零。更重要的是，归一四点的 $2+2$ 分组也必须趋零。对正 $A,B$，在半正定形式 $(v,w)\mapsto\mathcal B(v,w,A,B)$ 中取 $v=A,w=B$，得到
$$
 0\le\mathcal B(A^2,B^2)\le
       [\mathcal B(A^3,B)\mathcal B(A,B^3)]^{1/2}.
$$
这一推导并未要求除以趋零缺口后的四点仍满足聚类。

再沿 $F_t=A+B$ 连续移动第二窗，用 (5) 中的 $k=\dot F_t$ 求导。$d\mathcal B(F_t^4)/dt=4\mathcal B(F_t^3,\dot F_t)$、$d Q(F_t,F_t)/dt=2Q(F_t,\dot F_t)$ 使 $\mathcal B(F_t^4)/Q(F_t,F_t)^2$ 沿整条路径为常数。其在 $t=0$ 为 $1/q^2$。在 $t\to\infty$ 时，两种混合项的上述上界却给 $1/(2q^2)$。矛盾证得 (1)。特别是恢复线性下界所需的是实际 Ising 四点形式在带号方向的半正定性，只有四端事件的正性无法提供此步。
