# 两个原格平移力的乘积和重合接触

取[真实块得分](block-translation-force.md)的原临界自由态、窗单位 $X_R(f)$ 及任意 $1\ll b\ll R$，写 $t=R/b$。两次局部形变作用于同一只磁窗时会产生二阶导数。下面在原格上给两只局部力的乘积规定重合项，并给出即使两只位移支撑重叠也适用的普通范数上界。若两个锚相距超过 $4b$（格上最大范数），双插入逐格就是两个单力的普通乘积。补偿只读取锚点相距 $O(b)$ 内的自旋。它对磁源线性组合、重合及有号系数均用同一组原格算符。

对光滑紧支矢量场 $h,k$，记 $D_h f=\partial_i(h_i f)$，$\mathcal L_h$ 为令每一条磁腿分别取 $D_h$ 的导子。存在有序乘积 $\mathcal J_R(h,k)$ 使对每个固定磁多项式 $P$ 有
$$
 \begin{split}
 \mathbb E[\mathcal J_R(h,k)P(X_R)]&=
          \mathbb E[(\mathcal L_h\mathcal L_k P)(X_R)]
                          +O_{P,h,k}(t^{-2}+R^{-2}),\\
 \|\mathcal J_R(h,k)\|_2&\le C_{h,k}t^{5+o(1)},\qquad
 \mathcal J_R(h,k)-\mathcal J_R(k,h)=J_R([h,k]).                        \tag{1}
 \end{split}
$$
最后一式在每个格距上为真实自旋函数恒等式，$[h,k]=h\cdot\nabla k-k\cdot\nabla h$。$J_R$ 是同一族的一次得分，有 $\|J_R(h)\|_2\le C_h t^{5/2}$。可将 $t$ 取为预定的任意慢发散函数，同时保留全部磁阶的 (1)。此前[有序推前的 Ward 作用](ordered-local-transport.md)用有限区域的概率通道确定了有序响应。这里逐对保留空间分离的原生力乘积，直接给近对的原 Gibbs 多项式和普通二范数预算。

## 一次与二次微分所用的局部槽

取同一篇块得分稿的 $l=\lfloor b/16\rfloor$、环状概率核 $J_b$、中心差分 $k_{b,i}$ 与 $d_{x,i}=\sum_v k_{b,i}(v)\sigma_{x+v}$。差分取核的自变量，移到宏观权后是正导数。写 $\chi_l=\sum_{|y|_\infty\le l}G(y)$，$v_l=l^3\chi_l$，$V_b=b^{-5}\chi_{\lceil 3b\rceil}$。在以 $c$ 为中心、半径 $s$ 的立方上取空间八阶单项式磁化
$$
 Z_\alpha=v_s^{-1/2}\sum_{z\in D_{c,s}}((z-c)/s)^\alpha\sigma_z,\quad
 |\alpha|\le8,\qquad
 \partial_u=\sum_{|\alpha|\le8}u^\alpha\partial_{Z_\alpha}.
$$
这里 $\partial_{0}$ 是常数坐标的导数。$m=m_{k_R}(Z)$ 含磁次数至 $k_R$ 的单项式，$B_\eta=\mathbb E_\eta[mm^t]$，条件取整块外部。以 $c=x,s=l$，置
$$
 F_x=v_l^{-1/2}m^t B_\eta^{-1}\mathbb E_\eta[\partial_0m],
 \quad L_{x,i}=F_xd_{x,i},\quad J_R(h)=R\sum_x h_i(x/R)L_{x,i}.
$$
八阶空间窗替换原四阶窗只改变固定常数。[条件 Fisher 比较](block-translation-force.md)给 $\|\sqrt{v_l} F_x\|_2\le C$ 及其条件二阶矩的固定外部矩界。另由[逆矩界](conditional-block-moment.md)及磁矩界，对每个固定 $k,q$ 有 $\|\sqrt{v_l}F_x\|_q\le C_{k,q}$。以下慢选 $k_R\uparrow\infty$，使对每个固定 $q$ 后一界至多 $t^{o(1)}$。可在第 $k$ 段同时要求 $b$ 大于固定阶逆矩及 Fisher 比较门槛，并令 $t$ 大到使文中至该阶所需的常数都小于 $t^{1/k}$。所有门槛只依赖模型、空间窗和阶数。

## 分离锚点与同一块的二阶校准

当 $|x-y|_\infty>4b$ 时取 $H_{xi,yj}=L_{x,i}L_{y,j}$。余下取 $s=\lceil8b\rceil$，先在中心 $c=x$ 的一只块令
$$
 H^{(c)}_{xi,yj}=
 v_s^{-1}m^t B_\eta^{-1}
      \mathbb E_\eta[d_{x,i}d_{y,j}\,
             \partial_{(x-c)/s}\partial_{(y-c)/s}m].
$$
最终对 $c=x,y$ 作平均，所以 $H_{xi,yj}=H_{yj,xi}$。两个锚重合时此式仍有定义。由原磁 Wick 界 $\|d_{x,i}\|_q\le C_q\sqrt{V_b}$；按条件 Jensen、Hölder、逆矩界，有 $\|H^{(c)}_{xi,yj}\|_q\le C_{k_R,q} V_b/v_s$。两方向系数所在的单位立方固定，可统一于全部 $x,y$。由于 $v_s\asymp v_l$，对所有锚对，包括分离乘积，得到 $\|H_{xi,yj}\|_2\le t^{o(1)} V_b/v_l$。每一项的均值是零，近项因二阶导数杀常数，远项因两个小块条件独立且平滑腿均在两块外。

令 $Q_R(h,k)=R^2\sum_{x,y}h_i(x/R)k_j(y/R)H_{xi,yj}$。对 $P=\prod_{a=1}^n X_R(f_a)$，若是远锚，在两个小块内分别将每个 $f_a$ 替为关于块中心的八阶 Taylor，若是近锚，在校准的同一大块内只做一次。块外保持原测试；所得 $\smash{X'_a}$ 在已给外部时对每只块的坐标是仿射的。Taylor 替换在每个固定 $L^q$ 的误差至多 $C t^{-9}\sqrt{v_l}/A_R$，由绝对权磁配对及固定倍率的 $v_s$ 比较得到。对近项的条件矩阵恒等式，或对远项在两块中各作一次条件分部积分，得
$$
 \mathbb E[H_{xi,yj}\prod_a X'_a]=
 {1\over A_R^2}\sum_{a\ne d}
      f'_a(x/R) f'_d(y/R)\,
         \mathbb E[d_{x,i}d_{y,j}\!\!\prod_{e\ne a,d}X'_e].             \tag{2}
$$
此处近项逐中心计算再平均，撇号表示相应 Taylor 读数。导数取 $\partial_u$ 正是为读出该多项式在所需锚处的值；同一个仿射磁窗的二阶导数严格为零。虽然近项平滑腿可以读取校准块内自旋，(2) 已将两腿放进原条件期望，因而不要求其独立。

将两边恢复原窗，近项 $f'_a(y/R)-f_a(y/R)=O(t^{-9})$，远项的两锚恰在各自中心。对左边用 $\|H\|_2$ 乘测试误差及余腿的平方均值；对右边只用磁矩上界。锚数 $O(R^6)$，再计两次 Ward 单位 $R^2$。三个尺度比为
$$
 R^4\sqrt{V_b/v_l}\le C t^4,\quad
 (R^4/A_R)\sqrt{V_b}\le C t^{5/2},\quad \sqrt{v_l}/A_R\le C.
$$
故左侧总替换误差至多 $C t^{4+5/2-9+o(1)}$，右侧至多 $C t^{5-9}$。在恢复后的右边，两个锚可独立取遍原格。分别将其磁差分移到 $h_i f_a$ 和 $k_j f_d$，平滑测试在各固定阶半范数的误差为 $O(t^{-2}+R^{-2})$。于是 $Q_R$ 恰实现所有选取不同外磁腿的双导数至该误差，包括 $f_a=f_d$ 的情形。

控制普通范数时，先把所有 $H$ 写为原力乘积加只在 $|x-y|_\infty\le4b$ 存在的差。后者有 $O(R^3b^3)$ 个锚对，故其二范数至多 $C R^5b^3(V_b/v_l)t^{o(1)}\le C t^{5+o(1)}$。完整原乘积为 $J_R(h)J_R(k)$。模 $\lceil5b\rceil$ 给同色锚涂色；同色各校准块条件独立，读到的平滑腿在其并的外部。对同色 $M$ 个条件中心项展开四次矩，只有四重命中或两对命中能保留。每项用无条件四阶 Hölder 控制，故同色和的四范数至多 $C\sqrt M\,t^{o(1)}\sqrt{V_b/v_l}$。对颜色求和乘 $R$，得 $\|J_R(h)\|_4\le C_h t^{5/2+o(1)}$。两项合成 $\|Q_R(h,k)\|_2\le C_{h,k}t^{5+o(1)}$。

## 同腿二阶导数的对角分布

取 $d^{(2)}_{x,ij}$ 为在 $J_b$ 上先后作两次格上中心差分再测磁场。它对 $i,j$ 对称，仍在小块外，$\|d^{(2)}_{x,ij}\|_q\le C_q b^{-1}\sqrt{V_b}$。置
$$
 \mathcal J_R(h,k)=Q_R(h,k)+
    R^2\sum_x h_i(x/R)k_j(x/R)F_xd^{(2)}_{x,ij}
                     -J_R((k\cdot\nabla)h).                             \tag{3}
$$
两对角项的普通二范数至多 $C_{h,k}(t^{7/2}+t^{5/2})$，由一次得分的条件中心化颜色估计。对第一项作一次块内分部积分，Taylor 误差至多 $C t^{7/2-9}$，再将两次格差分移到测试后产生 $X_R(\partial_{ij}(h_i k_j f_a))$，余项仍为 $O(t^{-2}+R^{-2})$。减去末项后正是
$$
  D_hD_k f=\partial_{ij}(h_i k_j f)
                  -\partial_i(k_j(\partial_j h_i)f).
$$
这给遗漏的全部同腿项。式 (3) 的前两项严格对称，最后一项取交换差便给 (1)。若两紧支位移有固定正距，则从充分细的网格起 $\mathcal J_R(h,k)=J_R(h)J_R(k)$ 作为自旋函数精确成立。相交时所加的是两插入点的对角及其收缩邻域内的局部项，真空配对在所有格距均为零。对任意紧支光滑的双点张量测试，可以对积测试作 Fourier 分解，幂次费用只用固定阶测试半范数，故同样定义双点的混合分布。原磁矩收敛在同一子列上识别其接触。

(1) 在局部力的乘积层面给出了任意两次平移形变的有序接触和 Lie 括号。每个独立应力点只读取对称应变的构造，还须将一次力的刚体响应移到环层。
