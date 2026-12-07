# 由完整原点簇体积选择窗内磁化与排序

仍取零场、临界、无限体积自由 FK 态。写 $S=|C(0)|,\ T(n)=\mathbb E(S\wedge n),\ p(n)=\mathbb P(S\ge n),\ v_R=(R^3\chi_R)^{1/2},\ a_R=\chi_R/v_R$。先给不含幂律假设的有限格距估计。对任何非负紧支窗 $h$，令 $u_C=b_R\sum_{x\in C}h(x/R),\ N_R(t)=\#\{C:u_C>t\}$。则
\[
 \mathbb E\sum_C\min(u_C^2,t u_C)
    \le b_R^2\|h\|_\infty\sum_x h(x/R)\,T(t/(b_R\|h\|_\infty)).
                                                                            \tag{1}
\]
非零窗的右端为 $O_h(T(C_h t v_R)/\chi_R)$。确实，$u_C\le b_R\|h\|_\infty |C|$，以 $u_C$ 乘这两个上界的较小者，再对窗中每个格点用原律的平移不变性。(1) 同时上盖小簇平方质量和 $t^2\mathbb EN_R(t)$。它允许任意直径的大簇，并能在只有体积观测时使用。

## 用一份原体积观测替代单臂上界

假设 $\chi_R$ 以 $0<d<3$ 正则变化（实际三维指数还受[既有范围](../input/foundation.md)限制）。置 $\alpha=(3-d)/(3+d)$，于是 $\alpha\in(0,1)$。下列三个全尺度条件等价：
\[
 T(v_R)=O(\chi_R),\qquad p(v_R)=O(a_R),\qquad
 p(v_R)\asymp a_R .                                                         \tag{2}
\]
第一个推出第二个，第三个亦推出第二个。用单调广义逆 $r=r(n)$ 反解 $v_r\sim n$（连续插值或固定倍数夹逼），$q(n)=a_{r(n)}$ 以 $-\alpha$ 正则变化，$n q(n)\sim\chi_{r(n)}$。若第二项成立，则 $p(n)\le C q(n)$ 对全程成立，求和给 $T(n)\le C' n q(n)$。这给第一项。取小的固定 $\delta>0$，有 $\limsup_R T(\delta v_R)/\chi_R\le C'\delta^{1-\alpha}$，可使其小于 $1/2$。对 $Y=|C(0)\cap\Lambda_R|$ 就有 $\mathbb E[Y;S\ge\delta v_R]\ge\chi_R/2$。结合 $\mathbb E Y^3\le C\chi_R v_R^2$ 的[原格点四点界](root-volume-growth.md)，Hölder 给 $p(\delta v_R)\ge c a_R$。取另一个固定倍率的半径使其 $\delta v$ 超过 $v_R$，用正则变化和尾的单调性推得第三项。因而在此分支完整簇尾与一个指数为 $-\alpha$ 的正则变化函数两侧可比；此处不推断尾本身的渐近常数。

在 (2) 下，(1) 给每个固定小 $t>0$ 有 $\limsup_R\mathbb E\sum_C\min(u_C^2,t u_C)\le C_h t^{1-\alpha}$。特别地，零质量簇尘不携带任何磁场协方差。旧稿[排序定理 (4)–(5)](one-arm-rank.md)在得到 (5) 后的论证只使用原簇计数浓缩及磁化率比所给的微块下界；因此在本分支，每条原正窗的排序切线亦几乎处处有
\[
 u_{(j)}\asymp j^{-1/(1+\alpha)},\qquad
 \sum_{i>J}u_{(i)}^2\asymp J^{-d/3}
\]
在充分大秩成立，常倍可取确定。这一步不需测量原点簇的延伸半径。

还能直接检验双侧完整体积截断。在 $|f|\le h$ 时，丢去 $|C|\le\epsilon v_R$ 的原磁化，其二阶误差至多 $C_f T(\epsilon v_R)/\chi_R$。丢去 $|C|>Av_R$ 时，绝对一次窗质量的均值至多 $C_f p(Av_R)/a_R$（调一个整数不影响该界）。因此这两项在依次极限中的上界分别为 $C_f\epsilon^{1-\alpha}$ 和 $C_f A^{-\alpha}$。真实场与截断有统一高阶矩，后项亦可经插值控制固定阶矩。

## 完整体积上的两份 Poisson 标记

有一个在有限格距上不必先确定体积或直径的均方近似。在整张原图独立放红、蓝两份站点 Poisson 标记，每色速率 $\lambda=m b_R$。只读所测紧窗中的蓝标记，并且仅在其整个原簇某处有红标记时保留它。令
\[
 Y_{R,m}(f)=\frac1m\sum_{\text{保留蓝标记 }i}\sigma_{x_i} f(x_i/R).
\]
一枚完整有限簇的红命中率为 $1-e^{-\lambda |C|}$。对蓝标记先取条件均值与方差，再对原颜色取均值，由两份标记独立得到准确平方误差
\[
 \begin{split}
 \mathbb E|Y_{R,m}(f)-X_{1/R}(f)|^2
 = b_R^2\,\mathbb E\sum_C\bigg[
       e^{-\lambda |C|}\Big(\sum_{x\in C} f_x\Big)^2+
       \frac{1-e^{-\lambda |C|}}{\lambda}\sum_{x\in C}f_x^2\bigg]
 \le 2 b_R^2\Big(\sum_x f_x^2\Big)T(1/\lambda).                              \tag{3}
 \end{split}
\]
末步用簇内 Cauchy–Schwarz、$S e^{-\lambda S}\le S\wedge(1/\lambda)$ 和 $1-e^{-\lambda S}\le1\wedge(\lambda S)$。对固定窗 $D$，保留蓝标数的均值准确为 $\lambda |RD\cap\mathbb Z^3|\mathbb E(1-e^{-\lambda S})$。在 (2) 下任一固定 $m\ge1$ 遂有
\[
 \limsup_R\mathbb E|Y_{R,m}(f)-X_{1/R}(f)|^2\le C_f m^{-(1-\alpha)},\qquad
 \limsup_R\mathbb E N_{\rm blue}(D)\le C_D m^{1+\alpha}.                       \tag{4}
\]
归一化 $b_R$ 与 $1/v_R$ 两侧固定常倍，固定 $m$ 后的两界用 (2)、$nq(n)$ 的正则变化，常数对 $m$ 一致。每簇只用实际原颜色。这给整个真实磁化的同样本均方逼近，无需辅助模型或对原键律重新加权。(3) 还表明即使不知任何指数，只要 $\lim_{m\to\infty}\limsup_R T(v_R/m)/\chi_R=0$，仍有这一均方近似。在[单窗同簇双标记](paired-mark-window.md)的无条件矩识别中，只要求簇在所测窗口再次命中；这里的全图红标记另给实际原磁化的近似误差。
