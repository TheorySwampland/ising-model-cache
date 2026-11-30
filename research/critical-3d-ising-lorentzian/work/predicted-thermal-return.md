# 从单侧预测的二次响应接回真实热磁腿

在原三维最近邻临界零场无限自由态，令 \(S_j\) 为时间 \(j\) 的真实层自旋，\(P=e^{-H}\) 为其平稳可逆的一步转移。对横向位点 \(u\) 及 \(n\ge1\)，记 \(m_{u,n}(S_0)=E[\sigma_{n,u}\mid S_0]=(P^n Z_u)(S_0)\)，其中 \(Z_u(s)=s_u\)。这些预测可以依赖整个微观时间零层。它们的二次型可以用同一份原图的两支真磁腿定价；代价是测试函数在 \(n\) 步里的实际时间增量。

## 一个准确的换层比较

取任意有限实矩阵 \(a_{uv}\)。写

\[
 \begin{split}
 Q&=\sum_{uv}a_{uv}\sigma_{n,u}\sigma_{-n,v},\\
 L&=\sum_{uv}a_{uv} Z_u P^{2n} Z_v,\qquad
 N=\sum_{uv}a_{uv} m_{u,n} m_{v,n}.
 \end{split}
\]

其中 \(L,N\) 为原层的函数，\(Z_uP^{2n}Z_v\) 表示逐点乘法 \(Z_u(s)(P^{2n}Z_v)(s)\)。三项均值相同。对任意实 \(F\in L^2(S_0)\)，

\[
 \begin{split}
  \langle F,L-N\rangle
    &=E\!\left[(F(S_n)-F(S_0))
                  \sum_{uv}a_{uv}\sigma_{n,u}m_{v,n}(S_0)\right],\\
 |\langle F,L-N\rangle|
    &\le [2\langle F,(I-P^n)F\rangle\operatorname{Var}Q]^{1/2}.    \tag{1}
\end{split}
\]

第一式以可逆性把 \(\langle FZ_u,P^{2n}Z_v\rangle\) 改作 \(\langle P^n(FZ_u),P^n Z_v\rangle\)。第二因子里的整份和恰为 \(E[Q\mid S_0,S_n]\)，因为给定整层后两侧独立。第一因子的均值为零，故中心化后用条件方差压缩与 Cauchy–Schwarz 即得。这个换元始终保留同一个真实 \(Q\) 的自方差，不用对分开的点对逐项估计条件均值的绝对值。

## 原低能谱的消失

设 \(q(r)=r^{-p}\ell(r)\)、\(1<p<3/2\)、\(\ell\) 正慢变，取原方差归一磁化场高斯的子列。将 \(u,v\) 限于固定倍数的 \(R\) 盘，矩阵 \(a\) 的绝对行和、列和均至多为固定常数。容许

\[
 |u-v|\le R^\kappa,\qquad
     \kappa<\frac{3-2p}{2-p},\qquad
 1\le n\le R^\gamma,\qquad 0\le\gamma<3-2p .                      \tag{2}
\]

令 \(A_R=R^2q(R)\)、\(\Lambda_R=R(I-P)\)。此处 \(\Lambda_R\) 在微观高能处封顶，避免对非光滑零层函数强加高能矩。对于 \(s>p-1\) 有

\[
       \big\|(1+\Lambda_R)^{-s}(L-EL)/A_R\big\|\longrightarrow0 .  \tag{3}
\]

进一步，凡 \(\min(s,1/2)(1-\gamma)>p-1\)，就有

\[
       \big\|(1+\Lambda_R)^{-s}(N-EN)/A_R\big\|\longrightarrow0.   \tag{4}
\]

同样的 (4) 成立于真正条件协方差
\(V=\sum_{uv}a_{uv}\operatorname{Cov}(\sigma_{n,u},\sigma_{n,v}\mid S_0)\)
中心化以后。该项等于 \(P^n(\sum a_{uv}Z_u Z_v)-N\)。

先看一枚固定真能窗 \(RH\le K\)。\(L\) 的反射转移自相关恰由两对真实二自旋的热协方差给出，两枚自旋在同一对内相隔至多 \(2n+R^\kappa\)。取相距 \(R\) 的两个时间包，任一项的跨腿均有宏观正距。由 (2)，每对的分离均小于 \(R^{\kappa'}\) 的固定倍数，其中可取 \(\max(\gamma,\kappa)<\kappa'<(3-2p)/(2-p)\)。两端融合定理使每个这样的原协方差为 \(o(q(R)^2)\)，在几何允许范围一致。按两个系数矩阵求和只付 \(O(R^4)\)，故 \(A_R^{-2}\langle L-EL,P^{\lfloor R\rfloor}(L-EL)\rangle=o(1)\)。用谱正性得固定能窗的向量范数趋零。同一论证适用于 \(n=0\) 的 \(L\)，也即 \(\sum a_{uv}Z_u Z_v\)。[两端同时融合的真实热响应 (1)、(5)](two-ended-thermal-fusion.md) · [热星与两枚远磁腿的原谱比较](thermal-magnetic-spectrum.md)

高能尾需要另一份一致上界。若相隔 \(r\) 个时间格，反射公式中四条候选跨腿的时间距离都至少为 \(r\)。Lebowitz 上界及两数平方和上盖每种配对的乘积。由于行列绝对质量有界，对每一平方的另两个端点求和只花常数。二维磁平方行和满足

\[
 \sum_{z\in\mathbb Z^2} q(\max(r,|z|_\infty))^2
              \le C (1+r)^2 q(\max(1,r))^2,\qquad r\ge0 ,
\]

因为 \(p>1\)。这给反射自相关以 \(C R^2(1+r)^2 q(\max(1,r))^2\) 为上界；对 \(Q\) 的完整普通自方差同样有 \(C R^2\) 上界，因两种跨配对的磁腿至少有原横向距离。给 \(1\le K\le R/2\) 取 \(r=\lfloor R/K\rfloor\)，\(\Lambda_R\le K\) 使 \(P^r\) 在该能窗有共同正下界。Potter 界因而给

\[
   \big\|\mathbf1_{\{\Lambda_R\le K\}}(L-EL)/A_R\big\|
                     \le C_\delta (1+K)^{p-1+\delta}.              \tag{5}
\]

在 \(K\ge R/2\) 改用总自方差和 \((Rq(R))^{-1}\le C_\delta R^{p-1+\delta}\)。固定 \(K\) 时 \(\Lambda_R\le K\) 与真宏观能窗可比。先取其极限，再在其外按倍频用 (5) 几何求和，对 \(\delta<s-(p-1)\) 得 (3)。

利用 (1) 的对偶式，

\[
 \|(1+\Lambda_R)^{-s}(L-N)/A_R\|
       \le \frac{C_s}{Rq(R)}
               \left(\frac nR\right)^{\min(s,1/2)}.                 \tag{6}
\]

这是由于 \(1-P^n\le\min(I,n(I-P))\)，且 \((1+x)^{-s}\min(1,nx/R)^{1/2}\) 的上确界至多 \(C_s(n/R)^{\min(s,1/2)}\)。在 (4) 的指数条件下右边趋零。对 \(V\) 的第一项先用 (3) 在 \(n=0\) 的版本，再用 \(P^n\) 压缩即可。各式可先在有限自由圆柱求证，(1) 只涉及固定格尺度下的原条件核和真实热磁矩；在无限自由态的转移空间同样成立。

## 同真实远磁预测的混合二次响应

现在允许另一个测试本身也来自整层非线性预测。取有限组固定的宏观未来磁源，其时间支撑均在 \(d_0R\) 以外，令 \(h_{j,R}\) 为相应的真实整层预测。若 \(\Psi_R=\psi(h_{1,R},\ldots,h_{m,R})\)，其中 \(\psi\) 为固定 Lipschitz 函数，则对 (2) 中的 \(N,V\)，

\[
       A_R^{-1}\operatorname{Cov}(\Psi_R,N)\to0,\qquad
       A_R^{-1}\operatorname{Cov}(\Psi_R,V)\to0 .                   \tag{7}
\]

还可取固定多项式 \(\psi\)，特别可用两枚不同真实远磁预测的乘积。亦可直接以 \(h_{j,R}=E[\operatorname{clip}_A(Y_{j,R})\mid S_0]\) 作输入，阈值固定。

确实每个 \(h_j=P^{\lfloor dR\rfloor}U_j\)，其中 \(d>0\) 可固定且 \(U_j\) 的 \(L^2\) 范数一致有界。由真实一步谱，对 \(1\le r\le R\) 有 \(\|h_j(S_r)-h_j(S_0)\|_2\le C\sqrt{r/R}\)。Lipschitz 函数保持这一模。对固定多项式，其各输入由原磁多矩 Wick 上盖及条件 Jensen 在每个有限 \(L^a\) 中一致有界。插值再用 Hölder，就得到对任意 \(\eta>0\) 的 \(C_\eta(r/R)^{(1-\eta)/2}\) 模。在 \(\Lambda_R\ge K\)、\(1\le K\le R\) 取 \(r=\max(1,\lfloor R/K\rfloor)\)，\(1-P^r\) 有共同正下界。因此对任意 \(s<1/2\)，倍频求和给

\[
                        \sup_R\|(1+\Lambda_R)^s\Psi_R\|_2<\infty .
\]

取 \((p-1)/(1-\gamma)<s<1/2\)，这正用 \(\gamma<3-2p\)。与 (4) 配对便得 (7)。这里的两份远磁条件均值均在原构型上读取；其乘积的低能费用无需假设这些条件均值本身联合高斯。对只给有限盘的任意有界观测，如果此前已隔有严格正宏观的热时间，同一结论也立即适用。未平滑的整个有限盘查表则须另证其正 Sobolev 预算，不能由原磁场的既有固定测试收敛自动推出。
