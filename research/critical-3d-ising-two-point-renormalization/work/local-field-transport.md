# 六邻热浴、硬多数票与中性缺陷的远场振幅

在三维最近邻单位耦合零场自由态，每枚探针只查看中心的六枚真邻居。随机选票使用与自旋及其他探针独立的随机数。以下概率对原自旋与选票共同取样。两类探针分别放大原磁振幅和消去磁单极子。后者在同一轴上每一大尺度都有正响应，并可用一次或两次硬条件反演原振幅。

## 六邻居上的实际选票

以 $P$ 表示六邻居算术平均。对 $j=1,3,5$，在六邻中均匀不放回抽 $j$ 枚，取其多数符号，以 $M_{j,x}$ 记给定自旋后的平均票（$M_{1,x}=(P\sigma)_x$）。写 $t_i=\tanh(i\beta)$。最近邻 Gibbs 条件均值精确满足
$$
 m_x=E(\sigma_x\mid\sigma_{\ne x})=c_1 M_{1,x}+c_3 M_{3,x}+c_5 M_{5,x},
 \quad c_1=3(t_6-t_4),\quad c_3=\tfrac52(2t_4-t_2-t_6),\quad
 c_5=(t_6-4t_4+5t_2)/2 .                                            \tag{1}
$$
按负邻居数 $0,1,2,3$ 代入即可；其余由自旋翻转得到。$c_3>0$ 来自严格凹性，置 $z=t_2$ 则 $c_5=8z^5/[(1+z^2)(1+3z^2)]>0$。三者之和为 $t_6<1$，余下概率用一枚独立公平票。$0<c_1\le3/4$，因为 $t_6-t_4\le2\beta\operatorname{sech}^2(4\beta)$ 且 $\cosh^2 u\ge 1+u^2\ge2u$。这样得到二值热浴票 $V_x$，实际给定邻域后的均值正是 $m_x$。

另记 $B=c_3+c_5$，$U_x$ 为以概率 $c_3/B,c_5/B$ 取三票或五票多数的真二值观测。在临界点，写 $G(x)=\langle\sigma_0\sigma_x\rangle$。对不接触的星邻域，条件化分别给
$$
 B\langle U_0\sigma_x\rangle=(I-c_1P)G(x),\qquad
 B^2\langle U_0U_x\rangle=(I-c_1P)^2G(x).                            \tag{2}
$$
因而对所有方向，$\langle U_0\sigma_x\rangle/G(x)=K+O(|x|^{-1})$、$\langle U_0U_x\rangle/G(x)=K^2+O(|x|^{-1})$，其中 $K=(1-c_1)/B>1$。为证，用原格加性梯度 $|G(x+e)-G(x)|\le Cq(\lfloor c|x|\rfloor)/|x|$、$q(r)=G(re_1)$。仓内原滑动增长、MMS 与固定倍率比较给 $q(r)\asymp\chi_r/r^3$，亦使 $q(\lfloor c|x|\rfloor)\le C'G(x)$。因此 (2) 的每一固定近邻移动误差都只占 $O(|x|^{-1})$。这个有限距离结论不要求 $G$ 已经正则变化。单票硬条件 $U_0=+$ 在外点产生的实际磁化就是 $\langle U_0\sigma_x\rangle$。[加性格点梯度](https://arxiv.org/html/1912.07973v4#S5.SS5) · [原格滑动增长与轴向比较](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

## 两个互不接触的硬缺陷

固定轴 $e=e_1$。在 $x$ 投一枚公平选择币；一半概率读随机轴向邻居 $x\pm e$ 的自旋，一半概率读热浴票 $V_x$ 的反号，以 $Z_x$ 记最后的二值结果。只需在已选的局部票上硬条件 $Z_x=+$。各选法的通过率在零场都是 $1/2$，无需按未知磁量重新加权。设 $P_e$ 为 $\pm e$ 的平均，则对只含远部自旋与独立随机数、且不读 $\sigma_x$ 的 $Y$，
$$
 2\langle Z_xY\rangle
     =\tfrac12\langle(\sigma_{x+e}+\sigma_{x-e})Y\rangle
                      -\langle\sigma_xY\rangle .                       \tag{3}
$$
条件期望的最后一步只消去中心 $x$。一枚探针的所有实际选票均位于邻居，中心本身无需读出。

对 $n\ge4$，在同一真实温度记 $q_\beta(n)=G_\beta(0,ne)$，取 $\Delta f(j)=f(j+1)-f(j)$。在真自旋与随机化的联合律中有
$$
 \begin{split}
 H_2(n)&=E[\sigma_0\mid Z_{ne}=+]=\tfrac14\Delta^2q_\beta(n-1),\\
 H_4(n)&=4\Pr(Z_0=+,Z_{ne}=+)-1
       =E[Z_0\mid Z_{ne}=+]=\tfrac1{16}\Delta^4q_\beta(n-2).
 \end{split}                                                          \tag{4}
$$
两枚探针的星不交，所以可先后使用 (3)。两个条件概率中的基准 $1/2$ 是精确值。由原轴正转移 $q_\beta(j)=\int_{[0,1]}t^j\,d\mu_\beta(t)$，两项余差都严格正（临界或严格正的亚临界温度）。相互作用的符号来自轴向谱正性；在非轴向并未声称相同符号。

在临界原模型，$k=2,4$ 时每个充分大的半径都有
$$
          H_k(n)\asymp n^{-k}q(n).                                    \tag{5}
$$
具体地，仓内滑动红外与 $q(r)\asymp\chi_r/r^3$ 给 $q(Mn)\le C q(n)/M$ 及 $q(\lfloor n/2\rfloor)\le C'q(n)$。取固定整数 $M$ 使首式小于 $q(n)/2$。在按 $t^n$ 倾斜并归一的正谱上，$E[1-t^{(M-1)n}]\ge1/2$。因 $1-t^{(M-1)n}\le\min(1,(M-1)n(1-t))$，必有固定正质量落在 $1-t\ge c/n$。在 (4) 对这个区间积分即得下盖。上盖用 $t^{n-k/2}(1-t)^k\le C_k n^{-k}t^{\lfloor n/2\rfloor}$。这也给任一固定正阶轴差的相应双侧界。[原轴正转移](https://arxiv.org/html/1912.07973v4#S5.SS3) · [原格磁量滑动红外](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

故 $p_*=\liminf[-\log H_k(n)]/\log n-k$。若沿一列有 $H_k(n)\ge n^{-k-3/2+\delta}$，便有 $p_*\le3/2-\delta$。另外由仓内全尺度振幅下盖，某固定 $\sigma>0$ 使 $n^{k+3/2} H_k(n)/[\log\log n]^\sigma\to\infty$。这里 $H_k$ 是一次实际硬缺陷的磁化或两个互不接触缺陷的真实联合概率余差。[全尺度磁振幅及其仓内依赖](../../critical-3d-ising-uniqueness-source-flow/work/all-scale-marginal-amplitude.md)

## 同一暖温钟的精度与固定振幅

对每个整数 $n$ 选实际易感率 $\chi(\beta_n)=n^7$ 的温度；每次都按该温度系数 (1) 投票。将 (4) 的输出分别记为 $H_{k,\beta_n}$ 与 $H_{k,c}$。无需把温钟随差分阶 $k=2,4$ 再推近临界点，就有
$$
 \left|\frac{H_{k,\beta_n}(n)}{H_{k,c}(n)}-1\right|
               \le C_k n^{-1/[4(k+1)]}.                               \tag{6}
$$
全格温差的绝对上盖为 $Cn^{-7/4}$，相对于 $q(n)\ge c n^{-3/2}$ 只占 $O(n^{-1/4})$。为避免在 $k$ 次精细差分中丢掉这个精度，令 $j=n-k/2$、$l=\lfloor n^{1-1/[4(k+1)]}\rfloor$。在任一同温轴谱上，步长 $l$ 的 $k$ 阶差除以 $l^k$，其与单步 $k$ 阶差的绝对误差至多 $C_k l n^{-k-1}q(n)$。这是因为
$$
 0\le(1-t)^k-l^{-k}(1-t^l)^k\le C_k l(1-t)^{k+1},
$$
且在 $t^j$ 下用上述转移上盖及 $q_\beta(\lfloor n/2\rfloor)\le q(\lfloor n/2\rfloor)$。两温的粗差商相差至多 $C_k n^{-1/4}q(n)/l^k$。合并并除以 (5) 的下盖即得 (6)。[真实热钟的全格绝对误差 (2)](thermal-secant.md)

对任意候选 $1\le p\le3/2$、$0<A<\infty$，用上述暖温或直接用临界温度，$k=2,4$ 中每一个都分别有
$$
 G_c(0,ne)\sim A n^{-p}
 \quad\Longleftrightarrow\quad
 n^{p+k}H_k(n)\longrightarrow 2^{-k}A\,p(p+1)\cdots(p+k-1).          \tag{7}
$$
为证，正谱使 $(-1)^j\Delta^j q(n)$ 对每个 $j$ 非负、非增，并趋零。当 $q(n)\sim A n^{-p}$，在 $[n,(1+u)n]$ 与 $[(1-u)n,n]$ 作差商并令 $u\downarrow0$，由差分的单调性求出一阶的常数 $pA$。逐阶应用即得正向。反向把每阶非负差分从当前整数逐项加至无穷，依次除掉 $p+k-1,\ldots,p$，两侧的固定平移不动常数。(6) 将同一结论送回真实暖温。仓内正则轴向角向反演再给相同欧氏振幅的方向一致性。原模型是否满足 (7) 中任一正有限极限，仍待证明。[正则轴向二点与角向反演](../../critical-3d-ising-lorentzian/work/endpoint-axial-window.md)
