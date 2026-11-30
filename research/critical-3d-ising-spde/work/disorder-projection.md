# 只用有限个磁源模近似完整独立随机外场

2026-11-30，作者推导。对任意固定的独立高斯磁场强度，完整三维 Ising 随机场中测得的宏观磁化矩，可以用有限个零场协方差模计算。每个模保留其实际零场分布；消去其它磁场坐标会产生一个**负二次项**。这个约化适用于严格二点记录，无需假设 \(D_R\to0\)。同时给出在零场样本上计算有限模后验的权重及其范围。[真实随机外场实验](observation-heat.md) · [布朗数据的空间、时间有限模逼近](time-channel.md)

## 对高频外场积分

取 \(X_i=\sqrt{w_i}\sigma_i,\ K=\mu XX^\mathsf T,\ Y=u\cdot X\)，\(|X|^2=\sum_i w_i\) 确定。令 \(P\) 为 \(K\) 的前 \(m\) 个特征方向的正交投影，含 \(u\)，并写 \(Q=I-P\)、\(\tau_P^2={\rm tr}[(QKQ)^2]\)。严格记录上 \(\lim_{m\to\infty}\limsup_R\tau_P=0\)。固定 \(t>0\)、一份独立标准高斯场 \(g\)，对有界观测 \(f\) 或 \(Y\) 的固定次幂，定义
\[
   f_t(g)=\frac{\mu[f e^{\sqrt t\,g\cdot X}]}{\mu e^{\sqrt t\,g\cdot X}},
   \qquad
   f_{t,P}(g)=
     \frac{\mu[f e^{\sqrt t(Pg)\cdot X-t|PX|^2/2}]}
          {\mu e^{\sqrt t(Pg)\cdot X-t|PX|^2/2}} .                    \tag{1}
\]
则在真正未植入的 \(g\) 的分布下，对每个固定 \(p<\infty\)，
\[
             \lim_{m\to\infty}\limsup_R
                         \|f_t(g)-f_{t,P}(g)\|_{L^p}=0.              \tag{2}
\]
有界观测时界取决于上确界，可随格点改变；多项式情形取决于次数和系数。特别可用 (1) 的前两阶矩测 \(V_h={\rm Var}_hY\) 和磁化回归误差。机会在于 \(m\) 随所需精度选择，可以独立于大盒的格点数。

在固定 \(Pg\) 后，将原未归一化的 Gibbs 权对白噪声 \(Qg\) 积分，高斯因子为
\(e^{t|QX|^2/2}=e^{t|X|^2/2}e^{-t|PX|^2/2}\)。常数约去便是 (1) 的后半式。对积分后的未归一化分子、分母取比是否能近似原淬火矩，是 (2) 的内容。

## 无需高斯化的似然误差

写标准白噪声底测度为 \(\gamma\)。令
\(N_{f,t}(g)=\mu[f\exp(\sqrt t\,g\cdot X-t|X|^2/2)]\)，
\(N_{f,t,P}=\mathbb E_\gamma[N_{f,t}\mid Pg]\)，并令 \(L_t=N_{1,t}\)、\(L_{t,P}=N_{1,t,P}\)。对两份独立零场输入写 \(I=X\cdot X'\)、\(I_P=PX\cdot PX'\)。有 \(\|I-I_P\|_2=\tau_P\)；对 \(0\le v<1\)，\(Ee^{vI_P}\le Ee^{vI}\le C_v\)。第一个界由独立副本的逐阶矩张量作正交投影得到，第二个来自严格记录的竖键行列式。白噪声等距及条件投影给
\[
 \|N_{f,t}-N_{f,t,P}\|_2^2
       =E[f f'(e^{tI}-e^{tI_P})]\le C_f \tau_P
                                    \quad(0\le t\le t_{\rm w}<1/4).    \tag{3}
\]
用 \(|e^{ta}-e^{tb}|\le t|a-b|(e^{ta}+e^{tb})\)、Cauchy–Schwarz 和原高阶矩即可。

固定任意 \(T>t\)。在 \(T\) 强度下 \(N_{f,T}\) 相对 \(\gamma\) 有某个与体积无关的 \(L^{1+\delta_T}\) 界，该界只用所有普通外场的 \(\operatorname{Cov}(X\mid g)\) 算子和 Hilbert–Schmidt 上界。投影后的似然也满足该界。两者经高斯 Ornstein–Uhlenbeck 半群 \(\mathsf S_s\) 均精确变为强度 \(Te^{-2s}\) 的相应似然，\(P\) 的条件期望与此半群交换。由 \(L^{1+\delta_T}\) 上维数一致的解析界，在较弱强度 (3) 上的一致收敛延伸到任一固定 \(t\)：对任何 \(|h_R|\le1\) 测 \(\int h_R\mathsf S_s(N_{f,T}-N_{f,T,P})d\gamma\)，用有界正规族与恒等定理；若 \(L^1\) 收敛失败，可在该子列选取差的符号为 \(h_R\) 得到矛盾。因此 \(\|N_{f,t}-N_{f,t,P}\|_1\to0\) 当 \(\tau_P\to0\)，对 \(L_t\) 也成立。这里使用的解析延拓对两种真实似然之差进行。[任意强度的一致可积性与 OU 延拓](strong-observation.md)

还需控制在真正白噪声下的分母。对 \(0\le s\le t\)，在白噪声布朗路径 \(B_s\) 上写 \(m_s=\mu_{B_s\cdot X}X,\ C_s=\operatorname{Cov}_{B_s\cdot X}X\)。确定长度给
\[
 dm_s=C_s\,dB_s-C_s m_s\,ds,\qquad
       d\log L_s=m_s\cdot dB_s-\tfrac12|m_s|^2ds .
\]
由于 \(C_s\ge0,\ \|C_s\|_{\rm op}\le1,\ {\rm tr}C_s^2\le C\)，\(|m_s|^2\) 的漂移至多 \(C\)，鞅括号速率至多 \(4|m_s|^2\)。在首次达到 \(u\) 时停止，给 \(u\ge2Ct\) 时概率至多 \(e^{-u/(32t)}\)。因此 \(\mathbb E_\gamma e^{c_t\int_0^t|m_s|^2ds}\le C_t\)。在 \(\log L_s\) 的负指数上用 Cauchy–Schwarz 和指数鞅，得某个 \(\epsilon_t>0\) 满足
\[
          E_\gamma L_t^{-\epsilon_t}+
                      E_\gamma L_{t,P}^{-\epsilon_t}\le C_t .          \tag{4}
\]
后一个界由条件 Jensen 得到。于是两种分母在 \(\gamma\) 下同时远离零的概率可任意接近一。用前面的 \(L^1\) 误差、似然分子的紧性，两个比值的差在 \(\gamma\) 下趋零依概率。最后，对任一固定 \(r\)，在植入观测律下的 \(\mathbb E|f_t|^r,\mathbb E|f_{t,P}|^r\) 由原输入的相应矩上盖。用 Hölder 与 (4) 从植入律换回白噪声，可保留任意预设的有限阶，只需先取足够高的输入矩。由此得到 (2)。

## 原单层的读数与计算

例如只保留主模时，(1) 的权为 \(\exp[\sqrt t\,(u\cdot g)Y-tY^2/2]\)，而完整的收敛结论要求 \(\tau_P\) 足够小。仅凭主特征值为一，无法省略其它宏观模。对给定 \(m\) 和 \(Pg\)，实际权满足
\[
 0<e^{\sqrt t(Pg)\cdot X-t|PX|^2/2}\le e^{|Pg|^2/2},\qquad
 \mu e^{\sqrt t(Pg)\cdot X-t|PX|^2/2}\ge e^{-t\,{\rm tr}(PK)/2}.
\]
上界由完成平方，下界由 \(\mu X=0\) 的 Jensen 不等式。因而这些比值可在同一批真实零场样本上针对许多 \(Pg\) 计算，固定秩和场值时不用重新平衡每个完整无序环境。研究问题转成这些保留模上是否出现能持续到无界尺度的非高斯响应；(2) 本身也适用于高斯原场候选。
