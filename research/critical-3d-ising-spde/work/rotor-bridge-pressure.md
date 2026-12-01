# 磁方差下降的亲和度预算与原 Binder

2026-11-30，作者推导。考虑原临界磁化两侧的真实制备。它们的磁方差、或有限场磁压，给出能从两侧推到中间的高斯上界。若该上界的方差比原值小，而两侧的负对数亲和度有界，原 Binder 缺口就必须有固定正量。这一检验同时适用于保持原分离磁腿的动力桥和普通温度桥。普通温度的版本只需测同盒的磁化、能量，不必预设临界指数或半衰时的幂次。

## 有限场的不等式

记 \(Y=a\cdot q,\ a_i\ge0\)，先按所在原自由盒方差一归一，\(d=3-\mu Y^4\)。原零场 Lee–Yang 乘积分解给出对每个实 \(x\) 的下界
\[
       \log\mu e^{xY}\ge\frac3d\log(1+dx^2/6).                          \tag{1}
\]
为见此式，在 \(z=x^2\) 中写对数磁压 \(P(z)=\sum_j\log(1+c_jz)\)，\(c_j\ge0,\ \sum c_j=1/2,\ \sum c_j^2=d/12\)。在权 \(2c_j\) 下对 \((1+c_jz)^{-1}\) 用 Jensen，给 \(P'(z)\ge [2(1+dz/6)]^{-1}\)。积分得 (1)；若保留高斯因子，相当于给导数的测度在零放质量，同式仍成立。[原正磁源的 Lee–Yang 乘积与尾界](magnetic-tail.md)

若用真实制备已证明 \(\log\mu e^{xY}\le A+v x^2/2\) 对全部 \(x\) 成立，\(0<v<1\)，则
\[
                 d A\ \ge\ 3\,[v-1-\log v] .                           \tag{2}
\]
在 \(dx^2/6=1/v-1\) 取 (1) 即可。靠近 \(v=1\) 时右端至少为 \(3(1-v)^2/2\)。用真实正场数据也可只在所测的各个 \(x\) 上从 (1) 反解，无需把端点压强全由一个方差系数替代。

## 真实动力桥的代价

采用[精确临界桥](rotor-critical-bridge.md)及其记号。令 \(\mu_s^\pm=(h_{\pm s}/\|h_{\pm s}\|)^2\)，\(0<s<s_0\)，\(F_s={\cal H}(\mu_s^+,\mu_s^-)\)、\(A_s=-\log F_s\)。它们的归一几何均值正好是桥边际 \(\eta_s\)。由同一时刻的插入式，每个正磁场 \(H(q)=\sum_i h_i q_i,\ h_i\ge0\) 都有 \(\eta_s(e^H)\ge\mu(e^H)\)。确实各异点积的非零新增项只含偶数个翻转，符号为正，余项的普通铁磁矩亦非负。展开 \(\prod_i(\cosh h_i+q_i\sinh h_i)\) 即得。

在两个端点选非负磁源 \(a^+,a^-\)，满足 \((a^++a^-)/2=a\)。由 Cauchy–Schwarz，
\[
 \log\mu e^{xY}\le A_s+
       \tfrac12\log\mu_s^+(e^{x a^+\cdot q})+
       \tfrac12\log\mu_s^-(e^{x a^-\cdot q}).                          \tag{3}
\]
只取 \(x\ge0\) 即够。若把全部磁试探放到正侧 \(a^+=2a\)，则可取 \(v=2\operatorname{Var}_{\mu_s^+}Y\)，因为该侧是原半温铁磁双层间再加一层正的桥中磁化，本身是铁磁模型的磁边际，有 Lee–Yang 高斯上界。允许在负侧亦加磁源时，可用其真实有限场数据，或用[滤波全阶矩与普通热态的夹界 (5)](rotor-signed-filter.md)给出可靠上盖。若前述 \(v<1\)，(2) 便为一项只需真热活动的 Binder 下界。其代价准确为
\[
 A_s=\tfrac12\big(\log\|h_s\|^2+\log\|h_{-s}\|^2\big)
    =2\int_{-s}^{s}(s-|u|)\operatorname{Var}_{\mu_u} V_u\,du,\qquad
       V_u(q)=\sum_i h_u(q^i)/h_u(q).                                  \tag{4}
\]
这是两端振幅均正、\(\langle h_s,h_{-s}\rangle=1\) 以及真实活动演化 \(\partial_u\mu_u V_u=2\operatorname{Var}_{\mu_u}V_u\) 的直接结果。被积函数是固定 \(u\) 可逆跳链的实际总活动率方差。

小 \(s\) 时，(4) 本身还有纯模型的局部热压上盖。令 \(P(g)=\log\sum_\omega 2^{k(\omega)}e^{g|\omega|}\)，\(g=\log(e^{2\beta}-1)\)。则
\[
 A_s\le Cn s^2+
        C[P(g+Cs)+P(g-Cs)-2P(g)] .                                    \tag{5}
\]
在 \(\gamma=\tanh(2s)\) 的正负两个端点，[有符号 FK 展开 (2)–(4)](rotor-signed-filter.md)给出 \(\log H_{\pm\gamma}(\omega)=\pm\gamma I(\omega)+O(n\gamma^2)\)，其中 \(I=\sum_i e^{\beta\deg i}{\bf1}_{\{i\text{ 孤立}\}}\)。从删点递推的复圆盘估计和 Cauchy 公式即得此体积一致余项。范数还给相同的 \(\cosh(2s)^n\) 因子，只花 \(O(ns^2)\)。给原 FK 图乘 \(e^{u I}\) 后，每开一条边的条件赔率改变因子夹在 \(e^{-C|u|}\) 与 \(e^{C|u|}\)；\(u>0\) 时只减小，\(u<0\) 时只增大。故可与普通赔率 \(g,g-Cu\) 的两图有序耦合。\(I\) 是递减读数，且每开一条边只改 \(O(1)\)。于是 \(|E_u I-E_0 I|\le C|P'(g-Cu)-P'(g)|\)。积分此温导得两个中心指数矩的上界，求和即为 (5)。

## 同一原自由盒中的温度检验

取任意 \(\beta_-<\beta_c<\beta_+\)，\(\alpha=(\beta_+-\beta_c)/(\beta_+-\beta_-)\)。现在 \(P_\Lambda(\beta)=\log Z_\Lambda(\beta)\) 用普通自旋玻尔兹曼规范，写
\[
  A=\alpha P_\Lambda(\beta_-)+(1-\alpha)P_\Lambda(\beta_+)
                                 -P_\Lambda(\beta_c),\qquad
  v_\pm=\operatorname{Var}_{\beta_\pm}Y,\quad
  v_{\rm eff}=\left[\alpha/v_-+(1-\alpha)/v_+\right]^{-1}.              \tag{6}
\]
式 (2) 在 \(v=v_{\rm eff}<1\) 时成立。事实上 \(\mu_{\beta_c}=e^A\mu_-^\alpha\mu_+^{1-\alpha}\)。在两端施源 \(x h_-Y,\ x h_+Y\)，其中 \(\alpha h_-+(1-\alpha)h_+=1\)。Hölder 与两端正磁源的 Lee–Yang 上界给
\[
 \log\mu_{\beta_c}e^{xY}
        \le A+\tfrac{x^2}2[\alpha v_-h_-^2+(1-\alpha)v_+ h_+^2].
\]
最小值由 \(h_\pm=v_{\rm eff}/v_\pm\) 达到，均非负。若只知热端磁方差则可使用保守的 \(v=v_-/\alpha\)。完全相同的论证允许空间非均匀的正耦合满足 \(J_c=\sum_j\alpha_j J_j\)，磁测试也可逐格重新分配，约束为 \(\sum_j\alpha_j a_i^j=a_i,\ a_i^j\ge0\)。此时在 (2) 使用实际可达的 \(\sum_j\alpha_j(a^j)^{\mathsf T}G_j a^j\)。

测量 (6) 时，整盒热能 \({\cal E}=\sum_{ij\in E}q_iq_j\) 是温移的充分统计量。对称温移 \(\delta\) 的 \(A\) 是临界能量的中心指数矩在 \(\pm\delta\) 的对数之半和。在任意非对称温区也有只需两端热均值的保守界
\[
 A\le \alpha(1-\alpha)(\beta_+-\beta_-)
              [E_{\beta_+}{\cal E}-E_{\beta_-}{\cal E}] .              \tag{7}
\]
它来自凸压两端的切线。不必用高方差的指数样本直接估 \(A\)。还可全过程以有限温区的热容积分测定原压力差。

例如两个端点使磁源的倒方差加权平均比中间的倒方差大一个固定量，同时热压力差 \(A=O(1)\)。那么原 Binder 在这些尺度有固定下界。与只要求衰减时长乘 \(\chi_R\) 有界的判据相比，(2) 容许时长乘 \(\chi_R\) 发散，只要实际热能的统计代价有界。用边长为原探针尺度固定倍数的自由盒时，还须在该盒确认原探针临界方差有统一正下界；可选固定大倍数由自由边界二点比较取得。将方差一的有限盒结论乘回其临界方差平方，再用原四阶缺口核的铁磁单调性转回题面固定探针。若采用全盒平源，可把这样的自由盒置于题面正探针的平台内并用正源逐项比较。[自由盒传递与正四阶核的范围](thermal-window.md) · [原核单调性及勘误](https://arxiv.org/abs/2611.09151)

因此高斯化严格记录若存在，磁方差发生上述幅度下降的每个温区，必须有发散的真实热压力费用，或者热端与冷端倒方差的凸性缺口同时合拢。原三维模型是否能在无界尺度维持有界费用和正缺口仍未证明。
