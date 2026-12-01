# 稀疏近邻热窗、逐键下界与真实松弛

2026-12-01。取精确临界的三维最近邻无限自由态，\(Y=V_R^{-1/2}\sum_x\varphi(x/R)\sigma_x\) 是题面的方差一磁化。写 \(G(x)=\langle\sigma_0\sigma_x\rangle\)、\(\chi_R=\sum_{|x|_\infty\le R}G(x)\)、\(h_R=\chi_R/R^3\)、\(J_R=\chi_R^2/R^3\)、\(B_r=\sum_{|x|_\infty\le r}G(x)^2\)。正平台内每一条原键都承担至少 \(c h_R/(1+B_{CR})\) 的真实温导。反过来，给定一枚平滑平台热窗，每个边长 \(\ell\le R^{1-\eta}\) 的格胞只测一个固定相位的原键，按真实密度校准就可恢复整窗与 \(Y^2\) 的物理热浴交叉谱，任意频带及任何确定松弛时间都可同时使用。若改施同样支持体积的交错温移，其带符号热响应在每个频带中都小于任意预设的 \(R^{-1}\) 幂。[局部泡图下界及证法](thermal-window-slope.md) · [原链窗的正温导判据 (5)、(7a)](rotor-chain-window-return.md)

## 深平台内每条键的下界

令 \(Q\) 是题面正平台内部的一枚固定比例立方，其边缘距正平台外部至少 \(c_0R\)。\(e=\{i,j\}\) 表示无向原近邻键，\(T_e=\operatorname{Cov}(Y^2,\sigma_i\sigma_j)\)。存在依赖于上述固定几何的常数，对所有充分大的整数尺度及所有 \(e\in E(Q)\) 有
\[
              \frac{c}{1+B_{\lceil CR\rceil}}
          \le \frac{T_e}{h_R}\le C .                                  \tag{1}
\]
上界是 Lebowitz 的两条交叉磁腿。为证逐键下界，在半宽 \(\delta R\) 的测试立方 \(\Omega\) 中，以中间半立方的均匀平顶磁源 \(Z\) 作局部泡图实验，权重为 \(b_0\asymp V_R^{-1/2}\)。共同稿给 \(\sum_{e\in E(\Omega)}\operatorname{Cov}(Z^2,\sigma_e)\ge c\chi_R/(1+B_{CR})\)，每条导数均在**未删的原态**中取。自由盒只截住一条比较磁腿，其中用到的常数下盖适用于每个充分大 \(R\)：距自由面 \(L\asymp\delta R\) 的根，在 \(\eta L\) 内求和可保留 \(c\eta^2\chi_L\)，六面反射损失至多 \(C\eta^3\chi_L\)，固定小 \(\eta\) 后用滑动红外给 \(\chi_L\gtrsim_\delta\chi_R\)。此处无需二点新记录。[共同的有限图换源及窗口磁腿](thermal-window-slope.md) · [六面比较 (42)–(54)](https://arxiv.org/html/2011.02814#S3) · [全尺度滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5.SS3)

在原无限态中，这枚居中的立方磁源及热窗有坐标旋转对称性，三个键方向各承担总量的三分之一。给定 \(e_0\in E(Q)\)，把 \(\Omega\) 中与其平行的每条键连同子源一起平移，使被测键落在 \(e_0\)。选 \(\delta\ll c_0\) 及充分小的 \(b_0\)，每次平移后的子源都逐站被原 \(Y\) 的系数上盖。GKS 使 \(\operatorname{Cov}(\sigma_x\sigma_y,\sigma_{e_0})\) 各项非负。以题面磁源代替平移的子源再对 \(\asymp R^3\) 条平行键平均即得 (1)。因此，即使选键处及方向随 \(R\) 任意变化，只要选择是在未删原模型中预定，任意非负权 \(w_e\) 仍满足
\[
 \frac{\operatorname{Cov}(Y^2,\sum_{e\in E(Q)}w_e\sigma_e)}
             {h_R\sum_ew_e}\ge\frac{c}{1+B_{CR}}
             \qquad \Big(\sum_e w_e>0\Big).                           \tag{2}
\]
这也包括与热轨迹独立抽取的掩码，可先给定掩码使用。

式 (2) 确切说明关于 \(R^{-1}\) 的量词。若 \(B_R=o(R)\)，则正平台整个体窗的 \(R\tau_R\) 在每个充分大尺度发散，任何稀疏正加权在除以自己总权后也有同一障碍。在 \(p_*>1\) 分支，取 \(1<p<\min(p_*,3/2)\)。轴向指数定义及 MMS 给 \(B_R\le C_p R^{3-2p}=o(R)\) 于每个充分大整数，故结论不依赖严格记录。在 \(p_*=3/2\) 时更有 \(B_R=R^{o(1)}\)。若使用本单元的全尺度红外改进，应保留该稿的两项原模型输入：以 \(s_j=\chi_{2^j}/2^{2j}\)、\(m_j=2^{-10j}[-\kappa_4(M_{2^j}(\varphi))]\) 记，\(\sum_jm_j<\infty\) 以及对所有大 \(n\) 有 \(\sum_{j\ge n}m_j\le C_*s_n^2\)。该稿的 (2) 随之给某个固定 \(\epsilon>0\) 和每个大 \(r\) 上的 \(G(x)\le C/[r(\log r)^\epsilon]\)，\(|x|_\infty=r\)。分壳得 \(B_R\le C R/(\log R)^{2\epsilon}\)，故在这两项输入下，**所有分支、所有大尺度**都有 \(R\tau_R\ge c(\log R)^{2\epsilon}\)。仅用第一项及该稿的径向容量推论，已有 \(\chi_R/R^2\to0\)，MMS 给 \(r\sup_{|x|=r}G(x)\to0\)，亦足以排除有界子列。只给通常的 \(G(x)\le C/r\) 时，(1) 单独推出的是 \(R\tau_R\ge c\)。[项目红外改进的两个输入 (1) 与结论 (2)](coulomb-rate.md) · [四点相对尾和 (4)](quartic-window.md)

原链窗用的无向代价为 \(\theta_{ij}=T_{ij}/(2F_iF_j)\)，其中 \(F_i=\langle Y\sigma_i\rangle\)。正平台内 \(F_i\asymp\sqrt{h_R}\)，所有点对都满足 \(0\le\theta_{ij}\le1\)。取中央更小的立方中相距 \(r\le cR\) 的两根。任一连接它们的最近邻格路至少有 \(cr\) 步留在 (1) 的平台内，即使格路绕出了平台，离开前也已支付这段长度。因此
\[
 \inf_{\gamma:i\to j}\sum_{e\in\gamma}\theta_e
        \ge \frac{c r}{1+B_{CR}},\qquad
 \frac{\theta_{ij}}{\inf_{\gamma:i\to j}\sum_{e\in\gamma}\theta_e}
        \le \frac{C(1+B_{CR})}{r}.                                    \tag{3}
\]
当 \(r/B_{CR}\to\infty\)，即使最佳绕路也会在普通热三角中损失发散倍数。按正概率混合多条路径或集中到一枚薄切面不会减小这个下盖。直接比较原远根的 \(\theta_{ij}\) 仍可能比路径之和小。另若只用一层物理格点作链窗的磁源，固定原归一化给 \(\operatorname{Var}(\sum_{i\in U}a_i\sigma_i)\le\sum_{i\in U}a_iF_i\le C|U|/R^3\)。厚度 \(o(R)\) 的单层自身不能提供原证明所用的常数磁方差。[普通热三角及其全格使用 (A)、(I)](rotor-three-root-response.md)

## 静态薄窗和不规则抽稀

固定正平台内的 \(\psi\ge0\)，光滑紧支撑且具有非空正平台。固定一个原键方向 \(j\)，写 \(\epsilon_x=\sigma_x\sigma_{x+e_j}\)、\(t(x)=T_{\{x,x+e_j\}}\)。对任意坐标的 \(m\) 阶有限差分，
\[
   \sup_x|\nabla^m t(x)|\le C_{\varphi,m}\,h_RR^{-m},\qquad
   \sup_x|\nabla^m[\psi(x/R)t(x)]|\le C_{\varphi,\psi,m}h_R R^{-m}.
                                                                         \tag{4}
\]
平移原测度，把空间差分移到磁源对的系数 \(a_p a_q\)。差分后的绝对值逐项至多 \(C_m R^{-m} b_p b_q\)，其中 \(b\) 是稍大固定盒上的正平顶包络，仍使用原 \(V_R\)。因 GKS，各项热导均非负。Lebowitz 再将包络热导上盖为 \(2(Gb)_x(Gb)_{x+e_j}\le C h_R\)，即得 (4)。

因此，允许每条键把一份温移从自己搬给隔壁的平行键时，确有题设精度的独立上盖。对满体积平台中任一预定 \(|c_x|\le1\)，原可施加的有符号方向满足
\[
 \frac1{\chi_R}\left|\operatorname{Cov}\!\left(
  Y^2,\sum_x c_x[\epsilon_{x+e_k}-\epsilon_x]\right)\right|
                          \le C/R .                                    \tag{4a}
\]
确实，(4) 把每次搬移的响应差上盖于 \(Ch_R/R\)。取 \(c_x=(-1)^{x_k}\) 可使合成方向的绝对权在整个体平台上都是常量级。另一方面，若 \(c_x\ge0\) 且两端仍在深平台，将每份搬移的两款同号相加后，按总权计算的原响应又满足 (2)。这表明小上盖来自同向原键的局部响应差。

把空间划成边长 \(\ell\) 的整数格胞，每胞任意预定一站 \(z_C\)，令
\(E_\psi=\sum_x\psi(x/R)\epsilon_x\)，
\(E_\psi^{\rm sam}=\ell^3\sum_C\psi(z_C/R)\epsilon_{z_C}\)。
当 \(1\le\ell\le R\) 时，对所有选取方式有
\[
 \chi_R^{-1}\left|\operatorname{Cov}(Y^2,E_\psi^{\rm sam})
                         -\operatorname{Cov}(Y^2,E_\psi)\right|
              \le C\ell/R .                                             \tag{5}
\]
逐胞比较代表点与该胞全部格点即可。原响应由 (2) 从下控为 \(c\chi_R/(1+B_{CR})\)，所以只要 \(\ell(1+B_{CR})/R\to0\)，任意这样的稀疏正探针都保留它的 \(1+o(1)\) 比例。端点的 \(B_{CR}=R^{o(1)}\) 允许每个 \(R^{1-\eta}\) 大胞仅留一个原键，\(\eta>0\) 可任意固定。对单一实数静态读数还可取一枚代表切面：设 \(\psi\) 支撑所在坐标方向共有 \(N\asymp R\) 层，把各层键能乘 \(N\)。整窗读数是这些单层读数的算术平均，相邻两层除以 \(\chi_R\) 后相差至多 \(C/R\)，这是 (4) 在每层的 \(O(R^2)\) 个位置求和所得。从最小层走向最大层，有一层在同一精度内读出整窗平均值。这个选择针对给定静态响应。

## 用周期正温移恢复整份物理热谱

现取齐次临界无限态的平稳速率一热浴 \(P_T=e^{-TH}\)，\(\Phi=Y^2-\mu Y^2\)。对实热键阵列 \(E\) 写
\[
    \nu_E(I)=\langle \Phi,\mathbf1_I(H)(E-\mu E)\rangle_\mu .
\]
这份有限有符号测度的 Laplace 变换是从耦合发生微小温移的 Gibbs 初态撤场后在 \(T\) 读到的磁平方的一阶响应，两时钟均用原站率。令 \(w:\mathbb Z^3\to[0,1]\) 关于每个坐标具有整数周期 \(\ell\)，周期胞平均 \(p>0\)。可只保留一个相位，\(p=\ell^{-3}\)。取
\(E_{\psi,w}=\sum_x w(x)\psi(x/R)\epsilon_x\)。对任意整数 \(m>3\)、\(1\le\ell\le R\)，
\[
 \boxed{\quad
 \frac{\|p^{-1}\nu_{E_{\psi,w}}-\nu_{E_\psi}\|_{\rm TV}}{\chi_R}
 \le C_{\varphi,\psi,m}
       \sqrt{\frac{B_{\lceil CR\rceil}}{J_R}}
                         \left(\frac{\ell}{R}\right)^m .\quad}        \tag{6}
\]
常数不依赖 \(p\) 或周期图样。这里总变差取有符号测度的全变差范数，因而对每个频带、每个真实 \(T\)，以及温度阶跃的乘子 \(1-e^{-TH}\) 都同时成立。本式使用无限齐次态的平移对称。固定实际时滞的读数也可先在自由盒取热力学极限。[真实热浴温度阶跃的测量定义 (1)](thermal-window.md)

为证，先取任一非零格波矢 \(q\in[-\pi,\pi)^3\)，以 \(e^{iq\cdot x}\) 代替 \(w(x)\)。（复数式可分别取实部与虚部。）选坐标 \(k\) 最大化 \(|1-e^{iq_k}|\)，并任取 \(\|b\|_\infty\le1\) 的 Borel 谱乘子 \(b(H)\)。对空间和 \(m\) 次离散分部积分，把差分施于 \(\psi(x/R)\langle\Phi,b(H)\bar\epsilon_x\rangle\)。其中 \(\bar\epsilon_x=\epsilon_x-\mu\epsilon_x\)。若 \(j\) 次差分施于 \(\psi\)，其系数至多 \(C_mR^{-j}\)。另外 \(m-j\) 次施于键信号的平移，因 \(H\) 与全格平移可交换，在内积内等于反向差分 \(\nabla^{m-j}\Phi\)，只多出固定格距平移和单位相位。正源包络与零场四阶 Wick 上界使 \(\|\nabla^aY\|_4\le C_a R^{-a}\)，对 \(Y^2\) 用离散乘积法则遂得 \(\|\nabla^{m-j}\Phi\|_2\le C_mR^{-(m-j)}\)。另一方面，对支撑在固定倍数 \(R\) 盒内的任意实或复 \(v_x\)，
\[
    \left\|\sum_xv_x\bar\epsilon_x\right\|_2
           \le C\|v\|_\infty R^{3/2}\sqrt{B_{\lceil CR\rceil}} .
\]
这由键间 GKS 及 Lebowitz 的两条交叉二点乘积求和得到，重复端点也包括在内。每一乘积项作谱 Schwarz 后即有
\[
 \sup_{\|b\|_\infty\le1}
 \left|\int b(z)\,d\nu_{E_{\psi,\exp(iq\,\cdot)}}(z)\right|
     \le C_m R^{3/2}\sqrt{B_{CR}}\,[R|1-e^{iq_k}|]^{-m}.              \tag{7}
\]
将 \(w\) 在周期胞作有限 Fourier 展开，非负性给每个系数 \(|\widehat w(l)|\le p\)。对 \(l\ne0\) 取居中的周期频率指标，最大坐标满足 \(|1-e^{2\pi i l_k/\ell}|\ge c|l|_\infty/\ell\)。当 \(m>3\) 时 \(\sum_{l\ne0}|l|_\infty^{-m}<\infty\)，相加即得 (6)。总变差控制用的是真正的 \(\Phi\) 与原模型键能，允许时间交叉谱内部变号。

对 (4a) 的任意不规则搬移也有全频结论。记 \(E=\sum c_x\epsilon_x\)，空间平移为 \(\mathcal T\)，\(\nabla=\mathcal T-I\)。对于任意 \(m\ge1\)，直接把 \(\nabla^m\) 由 \(E\) 移到 \(\Phi\)，上面的两个二阶范数界给
\[
        \|\nu_{\nabla^m E}\|_{\rm TV}/\chi_R
               \le C_m R^{-m}\sqrt{B_{CR}/J_R}.                       \tag{7a}
\]
在严格二点上包络指数 \(p'<3/2\) 的记录上 \(B_{CR}\le C J_R\)，故 (4a) 的 \(O(R^{-1})\) 在所有实际时间滤波中同时保留。在 \(p_*=3/2\) 时 \(B_{CR}/J_R=R^{o(1)}\)，空间上连做两次相邻温移差即有 \(R^{-2+o(1)}\) 的全频上界。[严格记录的平方行和](fusion-descent.md) · [端点的真实平方泡](endpoint-bubble.md)

特别地，对任意固定 \(\eta>0\) 和每个 \(N<\infty\)，当 \(\ell\le R^{1-\eta}\) 时，(6) 的右侧至多 \(C_{N,\eta}R^{-N}\)。选取较大的固定 \(m\) 即可，即使使用 \(B_{CR}\le CR^3,\ \chi_R\ge1\) 也已足够。只留一个相位且 \(\ell\asymp R^{1-\eta}\) 时实际读 \(O(R^{3\eta})\) 枚原键，(1) 使总变差误差相对完整静态响应也小于任意指定的逆幂。同一稀疏校准可给迟时信号：对 \(C_R(0)=\operatorname{Cov}(Y^2,E_\psi)\)，真实图形热浴的局部导数证明仍给
\[
 T\le c\max\{C_R(0)\sqrt{h_R},\, C_R(0)^{1/6}\}
     \quad\Longrightarrow\quad
        p^{-1}\operatorname{Cov}(Y(T)^2,E_{\psi,w}(0))\ge C_R(0)/3.    \tag{8}
\]
确实，引用的导数估计对原窗中各条键取绝对值求和，置入有界的非负 \(\psi\) 不增其阶，常数可依赖 \(\psi\)。\(C_R(0)\ge c\chi_R/(1+B_{CR})\to\infty\)，因为 \(G(z)\to0\)、\(\chi_R\to\infty\) 及 \(\chi_{CR}\le C'\chi_R\)。故 (6) 的超代数误差可以在整个时间段内扣除。在 \(p_*=3/2\) 分支，\(C_R(0)\ge R^{3/2-o(1)}\)，(8) 至少允许每个固定 \(\delta>0\) 的 \(T\le R^{3/4-\delta}\)。这里估计平衡期望，单条轨迹的采样方差未被 (6) 衡量。[原热浴逐键时滞估计 (11)–(13)](rotor-chain-window-return.md)

交错温移给出确实小于 \(R^{-1}\) 的空间方向。沿一轴令 \(w_\pm(x)=\mathbf1_{\{x_k\ \mathrm{为偶/奇}\}}\)。两种非负热谱分别经密度 \(1/2\) 校准后均以超代数精度读到完整响应，而真实有符号温移 \(E_{\psi,w_+}-E_{\psi,w_-}\) 与 \(\Phi\) 的全部交叉谱相对 \(\chi_R\) 为 \(O_N(R^{-N})\)。正负耦合变化可取充分小，使每条原键始终铁磁。链窗的 (3)–(5) 将每只远热窗的非负质量用实际无向 \(T_e\) 支付，需要两个棋盘类相加。上述可测的消去发生在两类相减时，其正、负部分在深平台内各自都受 (1)–(2) 的下界制约。
