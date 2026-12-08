# 分离紧支磁窗的任意光滑位移接触

固定[任一实际磁子列](../input/foundation.md)。预设有限个闭球 $B_1,\ldots,B_m$，它们沿同一轴的投影区间依次严格分离。在每个球上任选一个包络 $\chi_r\in C_c^\infty(\mathbb R^3)$，其支撑为 $B_r$，在球内严格为正。每球可空置，或放入一只普通的紧支光滑磁窗
$$
 f_r=\chi_r F_r .
$$
允许的 $F_r$ 是下文定义在球上的准解析函数，包括常数、任意多项式、在闭球邻域实解析的函数及所列 Denjoy–Carleman 类。因此仅选 $F_r=1$ 即可测量任意预设的此类光滑包络，改变 $F_r$ 可在同一实验中改变磁窗形状。

存在同一列中心化、实、偶、对称、物理读取半径趋零的原自旋张量。对任一实占子集 $I$、上述任意磁窗和普通 $g\in C_c^\infty(\mathrm{Sym}^2)$，其单插入混合矩在原子列上收敛。对任意普通 $h\in C_c^\infty(\mathbb R^3;\mathbb R^3)$，极限满足
$$
 t^I(\operatorname{sym}\nabla h;\mathbf f)
 =\int_{\prod_{r\in I} B_r}
       \sum_{r\in I} h_j(y_r)\partial_{y_{r,j}}s_I(\mathbf y)
                 \prod_{r\in I} f_r(y_r)\,d\mathbf y .                    \tag{1}
$$
这里 $s_I$ 为真实分离磁矩。位移可在球内部任意弯曲或仅支于球内，全部张量测试也有同一混合分布极限。模板依赖既定球与包络，独立于占用方式、磁窗形状和应力测试。球数 $m$ 可为任意预设的有限数。

## 沿球内整条线段补回位移

沿用[移动磁根的有限阶构造](moving-magnetic-jet-contact.md)的球外曲线，固定边界锚点 $a_r\in\partial B_r$。对实占球令 $p_j^r=\partial_{y_{r,j}}s_I$，空球取零。用已制备的球外路径对称张量 $F_{\rm out}^I$。其在应变上的端点作用为
$$
 \sum_{r\in I}p_j^r[h_j(a_r)-d_i\omega_{ij}(a_r)],
 \qquad d=a_r-y_r,\quad \omega_{ij}=(\partial_i h_j-\partial_j h_i)/2 ,
$$
其中每个求和项使用自己的 $d$。此张量对各球整积中的根位置一致制备，端点在求积时从球外趋近。对一般 $g$，取整段泛函
$$
 L_j(g;y,a)=\int_0^1\big[-d_i g_{ij}(y+t d)
       +t d_i d_b(\partial_i g_{bj}-\partial_j g_{bi})(y+t d)\big]dt ,
 \qquad d=a-y .                                                        \tag{2}
$$
微分恒等式 $\partial_b\omega_{ij}=\partial_i g_{bj}-\partial_j g_{bi}$ 在 $g=\operatorname{sym}\nabla h$ 时成立。沿线段积分并在锚点作一次分部积分，得 $L_j=h_j(y)-h_j(a)+d_i\omega_{ij}(a)$，对任意光滑位移成立。将 $F_{\rm out}^I(g)+\sum_r p_j^r L_j(g;y_r,a_r)$ 配到所有外窗的积即为目标，对 $g$ 只取至多一阶导数，且满足 (1)。旧的有限根处导数公式在这里由整段积分取代；需要在每个实际线段位置上制备相应的原格读数。

## 在段上一只小球内读出同一磁窗的远点值

为说明统一的磁窗范围，令 $M_0=1$、$M_k=\prod_{i=1}^k i\log(e+i)$，并令
$$
 \|F\|_{A,B}^2=\sum_{k\ge0}(A^k M_k)^{-2}
                \sum_{|\alpha|=k}\|\partial^\alpha F\|_{H^2(B^\circ)}^2 .
 \tag{3}
$$
取所有在某个有限 $A\ge1$ 时此量有限的实函数。固定 $A$ 的空间是 Hilbert 空间：弱导数相容性在 Sobolev 分布极限下闭合，带权平方和给出完备性。球上的 Sobolev 嵌入控制每个导数的闭球一致范数。对单位方向 $v$，$k$ 次方向导数至多 $C_B(\sqrt3 A)^k M_k\|F\|_{A,B}$。$\sum M_{k-1}/M_k=\infty$，由一维 Denjoy–Carleman 定理，若 $F$ 在一个内开球为零，则在整个球中为零。该空间也包含任一在闭球上有统一准解析导数界 $C D^kM_k$ 的光滑函数，只需增大 $A$ 以吸收两次 Sobolev 导数和多重指标数目。[准解析唯一性及有关定理出处](quasianalytic-magnetic-ward.md)

任给 $O_1\Subset B^\circ$ 非空，在 (3) 的对偶中，$\{F\mapsto\chi(w)F(w):w\in O_1\}$ 的实线性包范数稠密。一个湮灭它的 Hilbert 向量在 $O_1$ 为零，因 $\chi$ 在此为正，再用上一段。特别地对任一 $y_0\in B^\circ$，可任选精度用有限和 $\sum_w c_w f(w)$ 逼近 $f(y_0)$，误差在 (3) 单位球上一致。系数可以依赖 $A,y_0,O_1,\chi$ 及精度。这一局部读数只须在实占球自身作外推；其它磁球与制备点相离。

## 用单点条件槽同其它磁根配对

对 (2) 及 $y_r$ 的磁窗积分作有限求积，取 $y_0\in B_r^\circ$ 与 $0<t_0<1$，段上测量点为 $x=(1-t_0)y_0+t_0 a_r\in B_r^\circ$。在固定精度以及 $g$ 的 $C^2$ 预算、各磁窗的 (3) 预算下，真实 $p_j^r$ 与其位置导数在各闭球积上一致有界，(2) 的求积误差因而对其余根配置一致。边界与端点为积分零测集，可用只含内点的求积。每个节点要测的是 $g(x)$ 或 $\nabla g(x)$ 乘以
$$
 f_r(y_0)\int p_j^r(y_0,\mathbf y_{I\setminus r})
                         \prod_{i\in I\setminus r} f_i(y_i)\,d\mathbf y_{I\setminus r}.
 \tag{4}
$$

在 $x$ 的任意 $\epsilon$ 邻域与 $B_r^\circ$ 的交中选两只闭包分离的小球 $O_1,O_2$。在 $O_2$ 内由[逐根分解及其导数结论](separated-magnetic-word-factorization.md)制备奇的原自旋多项式 $V_R$，使其对其它球中任意占用方式、所有连续移动点磁根的读数一致逼近 $p_j^r(y_0,\mathbf y_{I\setminus r})$。这同[固定一根后的制备](moving-magnetic-jet-contact.md)相同：在稍大有序球上对真实矩作平移差商，再将第 $r$ 根定在 $y_0$；其余各根仍在原来的独立单根乘积闭包中。制备球只需与其余源球相离。对没有其它根的配置，奇性给所需零值。

在 $O_1$ 选取上一节的 $w,c_w$，用
$$
 \sum_w c_w A_R d_{[Rw]} V_R,\qquad
 d_z=\frac{\sigma_z-m_z}{1-m_z^2},\qquad
 m_z=\tanh\!\big(\beta_c\sum_{u\sim z}\sigma_u\big).
 \tag{5}
$$
充分细格时 $V_R$ 漏读每个所用中心。若第 $r$ 球实占，对中心自旋的精确条件半差给
$$
 \mathbb E\!\left[A_R d_z V_R\prod_{i\in I}X_R(f_i)\right]
        = f_r(z/R)\,\mathbb E\!\left[V_R\prod_{i\in I\setminus r}X_R(f_i)\right].
$$
若空置则严格为零，因为其它外窗也漏读该中心。这允许第 $r$ 个磁窗的支撑包括 $V_R$。有限阶段用 (3) 的一阶导数界通过舍入；$V_R$ 的误差可在选定所有 $c_w$ 后取得足够小。式 (5) 逐格中心化且自旋偶。把它以 $x$ 处的窄光滑单位核或其带分部积分符号的一阶导数测量，便实现 (4) 所需的两个应力测试；其读数物理半径至多 $C\epsilon+O(1/R)$。

汇合各球、各张量分量、有限求积项及球外端点张量。第 $N$ 档取 (3) 中 $A=N$，让半径与整档误差趋零。每档的磁窗单位球在 $C^1$ 中相对紧，原格有限阶段的舍入、磁窗积分、应力磨光以及球外制备可对这些预算同时实现；球外部分也可直接使用已得的移动点核一致校准。应力测试在所用固定紧域的 $C^2$ 单位球上有共同的 $C^1$ 连续模。沿给定磁子列延后各档切换即可。任一固定磁窗从某档起都有有界的 (3) 范数，所有占用模式及任意紧支光滑应力测试遂共用同一列。实际外根分处不同球，白噪声对原磁矩的外根互配在此几何下为零。

张量的段内部分依赖各球的包络及锚点。若把 $F_r$ 放宽到可在 $O_1$ 完全消失而在 $y_0$ 非零的普通光滑函数，局部点值外推会直接失效。多个可重叠磁根放在同一球内时，(5) 的唯一命中公式也需要新的处理；一般紧支重叠磁窗及内禀应力仍须独立构造。
