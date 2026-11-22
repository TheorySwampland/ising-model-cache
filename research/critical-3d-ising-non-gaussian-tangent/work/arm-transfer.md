# 跨尺度单臂传递

**结论。** 在自由 FK 态，两个相隔宏观距离的局部单臂若能以固定概率合并，便足以支付[环带单臂](annular-arm.md)的自由侧估计。反之，只保留少数出口再用自由外域作下比较，无法见到涨落量级的簇。两个结论将所需的「自相似」定位为条件连通几何，而非二点纯幂或全场的自相似极限。wired/free 放大仍是单独的问题。

## 宏观合并推出自由侧上界

设 \(\phi\) 是原始的无限体积临界自由 FK 态。令 \(A_x(R)\) 为 \(x\) 在局部盒 \(x+B_R\) 中连到该盒边界的事件，\(a_R=\phi(A_0(R))\)。取 \(y=4Re_1\)，若一组尺度上
\[
\phi(0\leftrightarrow y \mid A_0(R)\cap A_y(R))\ge\delta>0 ,
\tag{1}
\]
则
\[
G_{\rm spin}(4Re_1)
=\phi(0\leftrightarrow y)
\ge\delta\,\phi(A_0(R)\cap A_y(R))
\ge\delta a_R^2 .
\]
第一步用相连必有两条局部臂，第二步用 FK 的 FKG；两条臂不必独立。定点的 MMS 比较给 \(G_{\rm spin}(4Re_1)\lesssim\chi_R/R^3\)，因为对 \(z\in B_R\) 有 \(\|z\|_1\le 3R\)。对均匀根 \(x\in B_R\)，首次走到 \(B_{2R}\) 的外邻层之前必穿出 \(x+B_R\) 的边界。于是
\[
p_R\le a_R\lesssim_\delta \sqrt{\chi_R/R^3}\asymp \sqrt{V_R}/|B_R|.
\]
若 (1) 落在无穷多个 AV 好尺度上，[条件簇质量](annular-arm.md#把未证比较拆成两个检验)便有固定正概率。这只支付自由一臂大小，不支付 \(q_R/p_R\) 的 wired/free 比较。同一判断也可倒过来记作 \(G_{\rm spin}(4Re_1)\gtrsim a_R^2\) 的充分条件，但由这个大小比较本身未必能倒推 (1)，因为 FKG 只给两臂事件概率的下界。与平面结论及 hyperscaling 的联系见 [van Engelenburg 等，式 (1.27) 后](https://arxiv.org/html/2510.23423v2#S1.SS1)。

## 只留少数出口的下比较不能支付簇质量

揭示内域后，在剩余外域中只保留根簇已抵达的边界点集 \(T\) 的 wiring，其余诱导边界块全部放成自由。这是随机簇边界单调性允许的下比较。它不是原始条件律。假设 \(T\) 是该外域边界上的一个确定有限集合；把它的自旋固定为 \(+\)，对应外域中只把 \(T\) wired 到一起。有限外域 \(D\) 的 FK 簇连到 \(T\) 的概率等于此 Ising 磁化：
\[
\phi_D^{T}(z\leftrightarrow T)=E_{D,T+}[\sigma_z].
\]
逐个给 \(T\) 加 pin。已有 \(A\subset T\) 固定 \(+\) 时再加 \(t\) 的增量为
\[
E_{D,(A\cup\{t\})+}\sigma_z-E_{D,A+}\sigma_z
=\frac{\operatorname{Cov}_{D,A+}(\sigma_z,\sigma_t)}{1+E_{D,A+}\sigma_t}
\le G_{\rm spin}(z-t).
\]
分母至少为一。GHS（硬 pin 取正场极限）把分子界于有限外域的零场自由相关，再由 GKS 放大到原无限自由态。若 \(z=t\)，同一界由增量不超过一给出。该推导可沿有限盒耗尽传到无限自由外域。

对固定倍数大小的环带 \(D_R\) 求和，每个 \(t\) 的行和 \(\sum_{z\in D_R}G_{\rm spin}(z-t)\le\chi_{cR}\lesssim\chi_R\)，因 \(t\) 在 \(B_{2R}\) 外邻层。由 Markov 及方差比较，
\[
\phi_D^T\bigl(|C_T\cap D_R|\ge b\sqrt{V_R}\bigr)
\lesssim_b |T|\chi_R/\sqrt{V_R}
\asymp_b |T|\sqrt{\chi_R/R^3}.
\tag{2}
\]
设 \(\ell_R=\sqrt{V_R}/|B_R|\)。因此若只保留 \(|T|=o(1/\ell_R)\) 个出口，这个下比较得到宏观质量的概率趋零；单出口包括在内，因为 \(\chi_R\lesssim R^2\)。这是限制**下比较模型**的上界，不能拿来界原始条件律。能绕过它的尝试必须保留更多根簇出口、利用其它诱导边界块，或取不同的粗粒化记录。

下一步优先查验是否有可闭合的宏观合并估计，或能保留多个真实出口及其连通关系的粗粒化记录，而不是用固定窗口 IIC 或单出口近似替代。
