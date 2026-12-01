# 原格局部热浴迫使同一热窗周围出现远时回返

2026-12-01，作者推导。取三维原最近邻临界模型及任一实际保方差链。用 \(\tau_R=\operatorname{Cov}(Y^2,\sum_{e\in Q^+}\sigma_e)/\chi_R\) 记固定正平台内原近邻温导。若尺度 \(R\) 的过去二点包络指数为 \(p'\)，一份固定的窗内磁方差来自质量至少 \(c(1+R\tau_R)^{-p'/2}\) 的单位热窗。因而若原 Binder 缺口 \(d=D_R\to0\)，原温导必须满足 \(R\tau_R\gtrsim d^{-1/p'}\)。所有充分大尺度都可用 \(p'=3\)，这笔温导增益也在原速率一热浴的发散时滞中可读。在严格二点记录，从正平台按磁源权取站和按热窗平方磁权取窗，所得的典型质量相差一个发散因子。对同一只按平方磁权取到的窗，原格局部热浴还迫使其空间近邻由许多热坐标相隔发散距离的低质量窗反复占用。[原保方差链及热窗 (3)–(5)](rotor-forest-step.md) · [两片薄窗的同窗占用 (5)–(7)](rotor-chain-window-lower.md)

## 在原格盒外给定自旋

记 \(a_i=\varphi(i/R)/\sqrt{\operatorname{Var}M_R(\varphi)}\)、\(Y=\sum a_i\sigma_i\)、\(h=\chi_R/R^3\)、\(a_*=\max a_i\)，故 \(a_*\chi_R\asymp\sqrt h\)。取正平台中的固定倍小立方 \(W\)，使略大的立方 \(Q\) 上 \(F_i=\mu(Y\sigma_i)\asymp\sqrt h\)，且 \(X=\sum_{i\in W}a_i\sigma_i\) 方差有正常数下界。令 \(A_W=\sum_{i\in W}a_i\asymp h^{-1/2}\)。每次先在足够大的自由盒保住该源实际方差，再使外盒穷竭。下文的半径取 \(1\le r\le c_0R\)，\(Q\) 留足 \(Cr\) 的余量。所有常数允许依赖固定平台和所用的包络常数。这些平台、磁腿与子源方差在全部充分大尺度均可选定，因为滑动红外给固定 \(0<c<1\) 的 \(\chi_{cR}\gtrsim_c\chi_R\)。[全尺度二点与源的比较](spatial-field-screen.md)

把 \(W\) 划成边长 \(r\) 的小格盒，边缘格盒可与 \(W\) 截交，对每盒 \(B\) 取向外加宽 \(r\) 的整数盒 \(B^+\)。对 \(i\in B\) 写 \(m_i=E(\sigma_i\mid\sigma_{(B^+)^c})\)，其 DLR 条件核只读贴着 \(B^+\) 的一层外边界。\(m_i\) 递增，且 \(|m_i|\le p_r:=m^+_{\rm box}(r)\)，由铁磁单调性在距 \(i\) 为 \(r\) 的盒外一律钉正即可；临界唯一性给 \(p_r\to0\)。有实际均方估计
\[
 \left\|X-\sum_{i\in W}a_i m_i\right\|_2^2\le C\chi_{Cr}/\chi_R
                                                    \le C'\chi_r/\chi_R. \tag{1}
\]
对扩大的盒划固定种颜色，同色盒之间没有原格键，给其共同外部后各自独立；相应内盒之和的条件均值正是上面的和。Ding–Song–Sun 的任意场二点界用零场二点上盖每盒的条件方差，求和至多 \(C\chi_{Cr}\sum a_i^2\)。最后对固定数目的颜色用平方三角不等式。\(Cr\) 换 \(r\) 只用固定倍盒易感率比较。[有外壁的二点上界](https://arxiv.org/abs/2107.09243) · [三维临界自发磁化连续性](https://arxiv.org/abs/1311.1937)

给消元报告 \(L\) 后在链热坐标上用强度一 Poisson 切点分簇，含零传递的不同段分别处理。给这份几何，簇色 \(\xi_C\) 独立公平。记 \(v_C=\sum_{i\in W\cap C}a_i\)，令 \(c_{iC}=E_{\rm 色}[m_i\xi_C]\)。给定其余簇色后只翻一枚 \(\xi_C\)，原边界上读到的自旋服从坐标序，故 \(0\le c_{iC}\le p_r\)；除非 \(C\) 碰到 \(B^+\) 的外边界，该系数为零。对 (1) 作一阶簇色的正交投影，得到
\[
 \epsilon_C=v_C-\sum_{i\in W}a_i c_{iC},\qquad
 E\sum_C\epsilon_C^2\le C\chi_r/\chi_R .                              \tag{2}
\]
所以对每个真实切簇，若其 \(v_C\) 大于自身热浴误差，原格 \(Cr\) 邻域的源质量必须至少为 \((v_C-|\epsilon_C|)/p_r\)。这个发散倍数来自原三维加边磁化。

## 近邻温导控制两只远热窗靠近同一原格点

按单位热长度分箱，分段编号，预定任一相位。\(M_I=\sum_{i:t_i\in I}a_i\)，\(m_I=\sum_{i\in W:t_i\in I}a_i\)。给定 \(L\) 后记 \(T^L_{uv}=\operatorname{Cov}_L(Y^2,\sigma_u\sigma_v)\ge0\)，\(T_{uv}=E T^L_{uv}=\operatorname{Cov}_\mu(Y^2,\sigma_u\sigma_v)\)，后一个等式用逐记录固定的磁方差。在 \(W\) 外留足固定比例的余量取立方 \(Q\)，再略扩成 \(Q^+\)，使这些区域的磁腿 \(F_i\) 均可比于 \(\sqrt h\)。令 \(\tau_R=\chi_R^{-1}\sum_{e\in E(Q^+)}T_e\) 及 \(D_0=d[1+\log_+(1/d)]^2\)。严格记录上已有 \(\tau_R\le C D_0\)。原三根热响应的普通三角不等式给
\[
         \sum_{u,v\in Q:\ |u-v|_\infty\le Cr} T_{uv}
                          \le C' r^4\chi_R \tau_R .                    \tag{3}
\]
确实，沿每条固定坐标路径，\(T_{uv}/(2F_uF_v)\) 受路径上各键的同一比值之和控制。对固定的位移平移路径，每个原键出现至多 \(Cr\) 次，再对 \(O(r^3)\) 个位移求和。这个用法仅需要同一磁源在略大盒的总温导。[原近邻总温导 (1)](fusion-descent.md) · [普通热三角 (A) 与空间路径 (I)](rotor-three-root-response.md)

对 \(0<\eta\le1/2\)，以 \(I^\dagger\) 表示热窗 \(I\) 向两端各延长 \(\eta\) 后的同段区间。若 \(u\) 的热坐标在 \(I^\dagger\) 中，\(v\) 在另一单位窗 \(J\)，且 \(J\) 与 \(I\) 的编号相差至少六或在别段，则
\[
                    T^L_{uv}\ge c\,m_I M_J .                            \tag{4}
\]
在两条近端分别选源点 \(x\in I\cap W,y\in J\)，直接用真实链上两键积的协方差。四枚根同段时两个连接区间 \([x,y],[u,v]\) 的对称差长度至多三，公共部分长至少一；不同段时交叉项是两枚短传递的乘积。余下配对非负。这是既有链边公式对两枚端点各作至多一格热时放宽。[原链局域温导 (7d)–(7e)](rotor-forest-geometry.md)

## 原格盒中的高质量站点比例

独立按 \(a_u/A_W\) 在 \(W\) 抽原站 \(U\)，写 \(H=m_{I(U)}/\sqrt h\)，用 \(\rho(s)=\Pr(H\ge s)\) 同时对原报告和所抽站取概率。对任意 \(s>0\) 和 \(1\le r\le c_0 R\)，有
\[
           \rho(s)^2\le C\left(\frac{\chi_r}{r^3}
                              +\frac{r\tau_R}{s^2}\right).             \tag{5}
\]
给一份真链，标出 \(W\) 中所有属于 \(m_I\ge s\sqrt h\) 的格点。令 \(S_z\) 为物理立方 \(B_r(z)\) 内标出站的数目除以 \(|B_r|\)。在 \(W+B_r(0)\) 中均匀取盒心 \(z\)。每个被标出的站都恰为 \(|B_r|\) 枚盒心收录，又有 \(a_*/A_W\lesssim R^{-3}\)，故 \(\rho(s)\le C E S_z\)。平方展开 \(S_z\)。若两枚标出站 \(u,v\) 同段且热箱编号相差不足六，这一指示至多为 \(e^6G_L(u,v)\)。其余情形由 (4) 得指示至多为 \(C T^L_{uv}/(s^2h)\)。每一对物理间距至多 \(2r\) 的站同时进入的盒心至多有 \(C r^3\) 个。故
\[
 E S_z^2\le\frac{C}{R^3r^3}
     \sum_{\substack{u,v\in W\\|u-v|_\infty\le2r}}
                 [G(u,v)+T_{uv}/(s^2h)],
\]
原二点行和及 (3) 给 (5)。源形状只用了 \(0\le a_i\le a_*\) 及 \(A_W\asymp h^{-1/2}\)。对任何支撑在该平台、满足同样总权且系数至多 \(a_i\) 的固定非负子探针，可把 \(m_I\) 换成它的窗质量，而仍用原 \(Y\) 来保方差和计算 \(T\)。对每个固定热宽 \(0<\ell\le1\) 也成立，只需以同段热距至多六为近，常数允许依赖 \(\ell\)。分箱相位可以给定链后再选。

以下先让外自由盒大到令实际 \(\tau_R\) 及二点充分逼近无限态。亦可从一开始令 \(\lambda_R=\tau_R+C_0/R\)，用充分大的固定 \(C_0\) 吸收有限盒误差和半径截止。设在所取各尺度有某个 \(p'>0\) 使 \(\chi_r/r^3\le C h(R/r)^{p'}\) 于 \(1\le r\le c_0R\)，特别有 \(h R^{p'}\ge c\)。全部尺度可直接用 \(p'=3\)，因为 \(\chi_r\le\chi_R\)。原下界 \(\chi_R\gtrsim R^{4/3}\) 还允许在一串无界的 \(\chi_R/R^\gamma\) 的新记录上取 \(p'=3-\gamma\)，其中 \(0<\gamma<4/3\) 任意固定。严格轴向记录可用 \(\max(1,p_*)<p'<3/2\)。下述尾积分三种情形都适用。记
\[
    \Lambda_R=(R\lambda_R)^{-p'/2},\qquad
    \vartheta=\frac{p'}{2(1+p')}.
\]
对 \(0<s\le\Lambda_R/\sqrt h\)，在 (5) 取 \(r\) 可比于
\((h R^{p'}s^2/\lambda_R)^{1/(1+p')}\)。它至多为 \(1/\lambda_R\le c_0R\)；若它小于一，平凡界 \(\rho\le1\) 已足以得到同一上盖，因为 \(hR^{p'}\ge c\)。从而
\[
 \rho(s)\le C\min\!\left\{1,\
          (h/\Lambda_R^2)^{1/[2(1+p')]}s^{-2\vartheta}\right\}.       \tag{6}
\]
对 \(0<\kappa\le1\) 将这个尾界从零积至 \(\kappa\Lambda_R/\sqrt h\)。因 \(E H\,\mathbf1_{\{H\le b\}}\le\int_0^b\rho(s)\,ds\) 且 \(A_W\sqrt h\asymp1\)，得到
\[
    E\sum_{I:\ m_I\le\kappa\Lambda_R} m_I^2
            \le C\kappa^{1/(1+p')}.                                    \tag{7}
\]
这里右端与 \(R\)、政策及 \(\tau_R\) 无关。[严格记录的过去尺度二点界](interior-response.md) · [无条件易感率记录 (1)](rotor-chain-window-lower.md)

真二点和分箱卷积给 \(E\sum_I m_I^2\ge c_W\operatorname{Var}X\ge c'_W>0\)，且 \(\sum_I m_I^2\le e\) 逐图成立。取固定小 \(\kappa\)，(7) 意味着一份固定正的平方磁权来自 \(m_I\ge\kappa\Lambda_R\) 的热窗。以固定正的原报告概率，至少有一只单位窗拥有这份量级的磁源，其在 \(W\) 中的站数至少为 \(c\,\chi_R\Lambda_R/\sqrt h\)。由 \(\sum m_I^4\lesssim d_L\) 和 \(E d_L=d\)，有
\[
                  d\ge c(1+R\tau_R)^{-p'} .                            \tag{7a}
\]
故在 \(d\to0\) 且满足所用包络的尺度上，真实总温导至少为 \(c(\chi_R/R)d^{-1/p'}\)。只要存在无界尺度满足 \(R\tau_R\) 有界，同一列便有固定正质量的单位热窗和固定的非高斯缺口；此处取 \(p'=3\) 已足够。原三角的纯原格下盖是 \(\tau_R\gtrsim R^{-1}\)。若将本式与 \(\tau_R\lesssim D_0\) 联立，只给一个仍容许 \(d\to0\) 的幂次界；同记录已有更大的单纯 \(R\) 下界。[原热导下界 (5)](rotor-three-root-response.md) · [既有严格记录的纯尺度四阶下界](../../critical-3d-ising-lorentzian/work/tetrahedron-occupation.md)

还可直接用一般的原核衰减率读出站数。红外界给 \(\chi_r/r^3\le C r^{-1}\)；若 \(p_*>1\)，对每个固定 \(1<\alpha<p_*\) 有 \(\chi_r/r^3\le C_\alpha r^{-\alpha}\)。在 (5) 取 \(r\asymp(s^2/\lambda_R)^{1/(1+\alpha)}\)，同样的积分表明
\[
   E\sum_{I:\ m_I\le\kappa\sqrt h\,\lambda_R^{-\alpha/2}}m_I^2
         \le C_\alpha\kappa^{1/(1+\alpha)} .                            \tag{7b}
\]
可取 \(\alpha=1\)。这里所用的最大半径同样至多 \(1/\lambda_R\)。在 \(d\to0\) 的严格二点记录上，\(\lambda_R\lesssim D_0+R^{-1}\to0\)。故以固定正概率一只单位热窗含有至少 \(c\chi_R\lambda_R^{-\alpha/2}\) 个 \(W\) 中的原站。若取 \(\kappa_R\downarrow0\) 充分慢，存在 \(c\kappa_R\chi_R\lambda_R^{-\alpha/2}\) 枚站的单位窗的概率趋一。确实，子源方差集中给 \(K_L(a\mathbf1_W,a\mathbf1_W)-\operatorname{Var}X\to0\) 于均方，分箱卷积下界逐记录有效，故总平方质量以趋一概率有固定正下界。相比之下，对每个固定 \(s>0\)，(5) 取 \(r\to\infty\) 充分慢给 \(\rho(s)\to0\)。按磁源取站，其单位窗的 \(m_I/\sqrt h\) 趋零；按 \(m_I^2\) 取窗，该比值趋于无穷。[真实子源方差的集中与热窗 (3)–(5)](rotor-forest-step.md) · [原临界红外与轴向二点比较](spatial-field-screen.md)

## 对同一枚窗计远处的低质量访问

给定链后，令 \(E_I\) 为 \(I\) 无切点且其两侧长 \(\eta\) 的保护段各有切点。分段端外可独立续空坐标上的 Poisson 点，不增添自旋。每窗的成功率为 \(p_\eta=e^{-1}(1-e^{-\eta})^2\)。同时成功的不同单位窗对应不同切簇，且该簇 \(C(I)\) 含整个 \(I\) 而限在 \(I^\dagger\)。写 \(\mathcal S_{I^\dagger}\) 为该热段中全部原格点。由 (2)，在成功时
\[
  m_I\le|\epsilon_{C(I)}|+
          p_r\sum_{z\in W:\ \operatorname{dist}_\infty(z,\mathcal S_{I^\dagger})\le Cr}a_z .
                                                                         \tag{7c}
\]

给定整数 \(q\ge6\)，称与 \(I\) 的编号相差大于 \(q\) 或属于另一独立链段的窗为远窗。定义 \(B_I\) 为如下实际源质量：
\[
 B_I=\sum_{\substack{z\in W:\operatorname{dist}_\infty(z,\mathcal S_{I^\dagger})\le Cr\\
               J(z)\text{ 是 }I\text{ 的远窗},\ M_{J(z)}\le s\sqrt h}}a_z .
\]
这里 \(J(z)\) 是 \(z\) 的单位热窗，阈值用整枚原源的 \(M_J\)。存在绝对小常数 \(c>0\) 使
\[
 E\sum_I m_I^2\mathbf1_{\{B_I<c m_I/p_r\}}
     \le C p_\eta^{-1}\left[\frac{\chi_r}{\chi_R}
                +p_r\left(1+q+\frac{r^4\tau_R}{s}\right)\right].         \tag{8}
\]
在 (7c) 的邻域中，热坐标近的总质量上盖为 \(V_I=\sum_{|J-I|\le q}M_J\)，同段求和，故 \(\sum_I m_I V_I\le C(2q+1)\) 逐图成立。对远但 \(M_J>s\sqrt h\) 的点，其质量记作 \(H_I\)。给一对 \((I,z)\) 任选 \(u\in\mathcal S_{I^\dagger}\) 为物理邻近见证，由 (4) 得 \(m_I M_{J(z)}\le C T^L_{uz}\)。给 \(u,z\) 只有固定数目的 \(I\) 可以收费；因此
\[
             E\sum_I m_I H_I\le
                    C\frac{a_*}{s\sqrt h}\sum_{|u-z|\le Cr}T_{uz}
                    \le C r^4\tau_R/s .                                   \tag{9}
\]
若 \(B_I<c m_I/p_r\) 且 \(I\) 的切点成功，则由 (7c) 或有 \(|\epsilon_{C(I)}|\ge m_I/4\)，或有 \(p_r(V_I+H_I)\ge m_I/4\)。第一类加总用不同成功簇的 (2)，第二类乘 \(m_I\) 加总用 (9)。给链后成功率为 \(p_\eta\)，而 \(B_I\) 本身只取决于链，得到 (8)。

在 \(d\to0\) 的严格记录可取 \(r_R,q_R\to\infty\)、\(s_R,\eta_R\downarrow0\) 足够慢，使 (8) 右边趋零且 \(s_Rp_{r_R}q_R\to0\)。例如先对固定参数取尺度极限，再依次令 \(p_r\) 支付 \(q/p_\eta\)，做对角选择。于是平方磁权典型的一只单位窗，在其长 \(1+o(1)\) 的热扩窗的原格 \(Cr_R\) 邻域中，有至少 \(c m_I/p_{r_R}\) 的磁源来自远处的低窗。每只低窗只付至多 \(s_R\sqrt h\)；再在每一独立段内贪心去掉相距 \(q_R\) 以内的编号，可留下至少
\[
               \frac{c m_I}{(2q_R+1)s_R\sqrt h\,p_{r_R}}
                                                                         \tag{10}
\]
枚两两热距发散的访问窗。不同独立段的热距视为无穷。这些访问窗的**全部平方磁权**逐图至多 \(s_R\sqrt h\sum_I M_I=O(s_R)\)。有限图总耦合及严格正源下可直接取完整链只有一个独立段；允许零系数的原探针由正源极限得到上面的分段版本。结论对同一只根窗的原格邻域成立，所用访问窗可以在热坐标的任一侧，其命中点也可位于该邻域的不同位置。

若能对某条合法政策、无界严格记录及适当固定 \(r,q,s,\eta\)，证明 \(B_I<c m_I/p_r\) 的窗口仍有固定正的平方权，且超过 (8) 中已知的前两项，则 (8) 直接下盖原 \(d[1+\log_+(1/d)]^2\)。目前能保证的单位热窗磁量见 (7)–(7b)。是否存在一串不加温导条件的尺度，使该磁量有固定正下界，仍未确定。

## 实际原热浴中的时滞测量

记 \(B=\sum_{e\in E(Q^+)}\sigma_e\)，在原临界零场从平衡运行每站速率一的连续时间热浴，令 \(C(t)=\operatorname{Cov}(Y(t)^2,B(0))\)。空间上磁源和测温键可以重叠。在充分大的外自由盒及其极限中，
\[
 |C(t)-C(0)|\le C\min\!\left\{\frac{t}{\sqrt h},\
              t(1+t)^5\left(1+\frac{1+t}{\chi_R}\right)\right\},
 \qquad C(0)=\chi_R\tau_R .                                           \tag{11}
\]
于是当 \(C(0)\) 足够大，任一
\[
 0\le t\le c\max\{C(0)\sqrt h,C(0)^{1/6}\}
       \quad\Longrightarrow\quad C(t)\ge C(0)/2 .                     \tag{12}
\]
固定源下原温导上盖 \(C(0)\le C\chi_R\)，直接由 \(T_{uv}\le2F_uF_v\) 求和，因此 (12) 中采用六次根的时段满足 \(1+t\lesssim\chi_R\)。由 (7a)，若 \(d\to0\)，则 \(C(0)\ge c(\chi_R/R)d^{-1/p'}\)。原临界下界 \(\chi_R\gtrsim R^{4/3}\) 使 (12) 至少允许一个正幂发散的真实热浴时间。保方差链自己的单位热长度只用来证明 (7a)。

为证 (11)，可逆性给 \(C(t)-C(0)=-\int_0^t\mathcal E(Y^2,P_vB)\,dv\)。由 \(\mathcal E(Y^2,Y^2)\lesssim\sum a_i^2\lesssim1/\chi_R\)、\(\mathcal E(B,B)\lesssim R^3\) 立即得第一界。对第二界，写 \(\bar m_i=\mu(\sigma_i\mid\sigma_{i^c})\)，\(\nabla_i g=(g(\sigma^{i,+})-g(\sigma^{i,-}))/2\)。单站热浴的精确交叉 Dirichlet 项是
\[
 \mathcal E_i(Y^2,P_vB)
    =2a_i\,E[(Y-a_i\sigma_i)(1-\bar m_i^2)\nabla_iP_vB].
\]

对任意支撑在 \(i\) 附近半径 \(b\ge1\) 的原格函数 \(g\)，\(\|g\|_\infty\le1\)，有
\[
  |\mu[(Y-a_i\sigma_i)g]|
              \le C\sqrt h\,(b^2+b^3/\chi_R).                          \tag{13}
\]
盒内各源直接付 \(C a_* b^3\)。对盒外各源，把 \(g\) 换成给定盒外自旋后的条件期望，近邻 DLR 使其只读 \(O(b^2)\) 个紧贴盒子的站，且上确界至多为一。对任一函数 \(f\) 与原站 \(x\)，用钉 \(\sigma_x=\pm\) 的单调耦合及逐坐标翻转，得 \(|\mu(\sigma_x f)|\le\tfrac12\sum_j G(x,j)\operatorname{osc}_j f\)。耦合在站 \(j\) 的不同概率恰为 \(G(x,j)\)，此式不要求 \(f\) 递增。在盒外源上求和，再用全空间的 \(\sup_j(Ga)_j\lesssim\sqrt h\) 便得所需的 \(C\sqrt h\, b^2\)。

用图形热浴从一枚键 \(e\) 在时间 \(v\) 反向读取其两个初值的依赖。用全格可能的有序更新路径支配自由盒依赖，令 \(K_e\) 是初始站的允许集合，\(L_e\ge1\) 是其关于 \(e\) 的物理半径。对冻结的热浴噪声，该键读数幅度至多为一，只有 \(i\in K_e\) 才产生 \(\nabla_i\)；此时乘上 \(1-\bar m_i^2\) 后仍由 \(i\) 附近半径 \(2L_e+C\) 的原自旋决定。长度 \(k\) 的指定有序时钟链概率至多 \(v^k/k!\)。用至多 \(2\cdot6^k\) 条路径作并界，得 \(\Pr(L_e\ge j)\le C e^{-c j}\) 于 \(j\ge C(1+v)\)，故 \(E(1+L_e)^m\le C_m(1+v)^m\)。在 (13) 中固定时钟逐键求和，全格平移和三个方向给
\[
 \sum_e E[\mathbf1_{\{i\in K_e\}}(1+L_e)^m]
       \le C E[|K_{e_0}|(1+L_{e_0})^m]\le C_m(1+v)^{m+3}.
\]
第一步可对三个方向各固定一枚代表键，最后一步用三维球体积。现在分别取 \(m=2,3\)，再用 \(\sqrt h\sum_i a_i\lesssim1\)，得到交叉 Dirichlet 绝对值至多 \(C(1+v)^5[1+(1+v)/\chi_R]\)。积分给出 (11)。[原热浴的图形有限传播与同噪声截断](rotor-thermal-tree-spectrum.md) · [已分离热源和键的原热浴读数 (5a)–(5b)](rotor-three-root-response.md)
