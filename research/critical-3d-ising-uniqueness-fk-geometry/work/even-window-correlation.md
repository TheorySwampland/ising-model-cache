# 两个偶磁观测的最优协方差界

在原三维临界自由 Ising 态中，用有限组实格点探针组成两个向量 $X=\sum_x s_x\sigma_x$、$Y=\sum_y t_y\sigma_y$。取非负包络 $h_x\ge |s_x|$、$k_y\ge |t_y|$，向量用欧氏范数。写 $A=\sum h_x\sigma_x$、$B=\sum k_y\sigma_y$、$K=\mathbb E AB$。对于在全向量同时翻号下为偶的 $C^2$ 函数 $F,G$，设 Hessian 的算子范数上界为 $L_F,L_G$。在任意格距、任意两窗位置和大小上，
\[
 |\operatorname{Cov}(F(X),G(Y))|
 \ \le\ \tfrac14 L_F L_G\,\operatorname{Cov}(A^2,B^2)
 \ \le\ \tfrac12 L_F L_G\,K^2 .                                              \tag{1}
\]
输入是零场 ferromagnetic FK 正关联、独立公平簇颜色及 Ising 四点 Wick 上盖，均见[基础与原模型设定](../input/foundation.md)。第一界对标量正源的整个函数类是精确的：给定两个窗，在 $L_F,L_G\le1$ 的函数中取 $F(x)=G(x)=x^2/2$ 就得到第一式右端。因此三维临界态中的各阶平滑偶磁观测在两窗之间能有多少关联，可由窗平方的实际协方差统一控制。无需假设两窗分离，且源与符号均可变化。

## 键和颜色各贡献多少

在完整原 FK 簇 $C$ 上置 $v_C=\sum_C s_x,\ w_C=\sum_C t_y,\ a_C=\sum_C h_x,\ b_C=\sum_C k_y$，$Q_h=\sum_Ca_C^2,\ Q_k=\sum_C b_C^2$。给定几何，$X=\sum_C\epsilon_Cv_C,\ Y=\sum_C\epsilon_Cw_C$ 用同一组独立符号。全协方差公式分成条件均值的键协方差及条件颜色协方差的均值。

将两枚簇 $i,j$ 合并，$\overline F=\mathbb E_{\rm col}F(X)$ 的变化是一个二阶混合差，绝对值至多 $L_F a_i a_j$；对这两枚符号求和后，在两向量张出的矩形上积分 Hessian 即得。[单次合并的原分划公式](free-box-screen.md) 同一合并使 $Q_h$ 增加 $2a_i a_j$，故 $L_F Q_h/2\pm\overline F$ 都是原键的递增函数。对 $G$ 同理。将两个相同号或两个相反号的 FKG 不等式相加，得
\[
 |\operatorname{Cov}_{\rm FK}(\overline F,\overline G)|
                 \le (L_F L_G/4)\operatorname{Cov}_{\rm FK}(Q_h,Q_k).
\]

为处理颜色，用相关系数 $\rho\in[0,1]$ 的成对公平符号 $(\epsilon_i,\epsilon_i')$，不同簇的符号对独立。写 $P(\rho)=\mathbb E_{\rm col}[F(X(\epsilon))G(Y(\epsilon'))]$。该式是各坐标相关参数的多重仿射式，再令各参数相同。对某个参数求导，恰把两个函数都替换为该坐标的离散导数 $\partial_i f=[f(+)-f(-)]/2$ 并积分其余坐标。偶性使 $P'(0)=0$。两次导数只能取不同坐标，而 $|\partial_i\partial_jF(X)|\le L_F a_i a_j$。因此
\[
 |P(1)-P(0)|\le \int_0^1(1-\rho)|P''(\rho)|\,d\rho
       \le \tfrac12 L_FL_G \sum_{i\ne j}a_i b_i a_j b_j .
\]
这个和正是 $\operatorname{Cov}_{\rm col}(A^2,B^2)/2$。将键和颜色两项相加即得 (1) 第一界，第二界由 $\mathbb E A^2 B^2\le\mathbb E A^2\mathbb E B^2+2K^2$。证明只涉及与有限窗相交的有限个符号，允许同一格点参与两个窗。截断并使用共同矩界可处理 Schwartz 正包络。

## 空间与尺度

取原方差归一的两个平滑窗，尺度分别为 $R,S$。在同心 $R\le S$ 时，[滑动红外与归一化比较](fk-response-law.md)给 $K\le C (R/S)^{1/2}$。在同尺度、中心相距 $D\ge C R$ 时，$K\le C R/D$。因此对于同一格点自旋样本上的偶磁观测有
\[
 |\operatorname{Cov}(F_R,G_S)|\le C_{F,G} R/S,\qquad
 |\operatorname{Cov}(F_R,T_zG_R)|\le C_{F,G}(R/|z|_\infty)^2 .               \tag{2}
\]
(1) 保留了实际 $K$ 和可能更小的平方窗协方差。给定原键先对颜色平均的两个观测也满足相同上界。在边长 $LR$ 的立方中取整数平移平均，方差至多 $C/L^2$，来自三维中距离平方反比的壳层求和。在同一自旋样本的多个原尺度上，无需另行独立翻色。

举例来说，可在相差很远的两个半径列上，用同一片格图所给的 $\cos(X_R(f))$ 空间平均检验场律差异。若两条场切线不同，翻号对称及矩确定性使某个固定紧支实源的余弦特征函数均值相差 $\delta>0$。将该源在一个边长 $LR$ 的立方中平移，按两均值中点判别，沿两列充分晚时的错判概率均为 $O_f(1/(\delta^2L^2))$。这给出在大但有限空间内辨别两候选律所需的物理尺度；均值是否确实出现分歧仍须在原模型上决定。
