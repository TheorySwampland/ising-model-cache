# 最近邻键与等磁化线的热位移

在三维零场临界点的高温侧，令 $h_\beta(s)$ 为磁化达到 $0<s<1$ 的均匀正场，$m=m_\beta(h)$、$f_\beta(h)=m/h$。删除一根实际最近邻键再恢复，给出
$$
 \partial_\beta f_\beta(h)\le 6 e^{-2\beta} f_\beta(h)^2,qquad
 0\le -\partial_\beta h_\beta(s)
 \le \frac{6e^{-2\beta}s}{1-(1-e^{-2\beta})s^2}.                       \tag{1}
$$
因此同一磁化量在两温度的场差满足
$$
 0\le h_\beta(s)-h_c(s)\le
 \frac3s\log\frac{1-s^2+s^2e^{-2\beta}}{1-s^2+s^2e^{-2\beta_c}}.        \tag{2}
$$
所有导数均使用无量纲场。

## 恢复被测的单键

先取各边相同且边长大于四的三维周期盒，选邻边 $ab$。写 $v=\tanh\beta$，删除这条边后记 $c_-=\langle\sigma_a\sigma_b\rangle_-$、$m_-=\langle\sigma_a\rangle_-=\langle\sigma_b\rangle_-$，两端磁化相同来自交换端点的反射。以 $1+v\sigma_a\sigma_b$ 恢复此边，得到
$$
 c=\langle\sigma_a\sigma_b\rangle=\frac{c_-+v}{1+vc_-},\qquad
 m=m_-\frac{1+v}{1+vc_-}.
$$
撇号表示固定全部物理键后对均匀场求导。删边图中的 GHS 给 $c_-'\le 2m_-m_-'$，其局部磁化的凹性给 $m_-'\le m_-/h$。于是
$$
 c'=\frac{1-v^2}{(1+vc_-)^2}c_-'
     \le\frac{2(1-v^2)m_-^2}{h(1+vc_-)^2}
     =2e^{-2\beta}m^2/h .
$$
每站恰有三条无向键，压强混合偏导给 $\partial_\beta m=3c'$，即 (1) 首项。

保留磁斜率时，直接对 $m_-=m(1+vc_-)/(1+v)$ 求导并代入 $c_-'\le2m_-m_-'$，得
$$
 c'\left(1-\frac{2v(1+vc_-)}{(1+v)^2}m^2\right)
       \le 2e^{-2\beta}m m'.
$$
因 $c_-\le1$，括号至少为 $1-2v m^2/(1+v)=1-(1-e^{-2\beta})m^2>0$。在 $m=s$ 上有 $-\partial_\beta h_\beta(s)=3c'/m'$；其非负性来自 GKS。这证明 (1) 次项，对 $\beta$ 积分即得 (2)。可先在周期盒做两种积分，再用正场压强极限和严格递增的磁化反函数收敛传入体相，最后在正场取温度升至临界的极限。

## 固定临界读数处的首次转折

原来的临界标尺保持为 $f_c(b(t))=1/(72t)$，其中 $t=\beta_c-\beta$。由 (1)，高温到临界的倒实场响应差满足
$$
 0\le \frac{1}{f_\beta(y)}-\frac{1}{f_c(y)}
 \le B(t)=3(e^{-2\beta}-e^{-2\beta_c}),\qquad B(t)/t\to6 e^{-2\beta_c}.
$$
故只要
$$
                   \kappa>\frac1{12e^{2\beta_c}-1},                    \tag{3}
$$
就可固定 $q\in(0,1)$，对每个充分小的 $t$ 取 $R_t=b(t)/b(qt)$ 并得到
$$
 \frac{b(qt)}2\le w\le C_\kappa b(t)R_t^\kappa,\qquad
 d_\beta(w)-d_\beta(2w)\ge\frac{c_\kappa}{t(1+\log R_t)^2},\qquad
 H_1(\beta)\le w ,
$$
其中 $d_\beta(y)=f_\beta(y)-f_\beta(2y)$。具体地，令 $h=b(t)$、$F=f_c(h)$、$N=\lceil\log_2 R_t\rceil$、$v_0=2^{-N}h$。从 $v_0$ 到 $h$ 的差分总和至少为 $a_q(t)F$，其中 $a_q(t)=(q+B(t)/(72t))^{-1}-1$。过了 $h$ 的全部差分总和至多为 $F$。先取 $q$ 及 $\delta>0$ 充分小，再取 $t$ 小，可使 $[(1-\delta)a_q(t)]^{-1}<\kappa$ 且与 $\kappa$ 保持固定间隔。在前 $N$ 步至少有某个差分 $d_i\ge a_q(t)F/N$；过了 $h$ 的 $\lfloor N/[(1-\delta)a_q(t)]\rfloor+1$ 步内必有差分至多为 $(1-\delta)d_i$。在二者之间望远镜求和即得上述定量下降及场上界。[逐温差差分预算](temperature-budget.md)

式 (3) 在同一 $b(t)$ 归一化下严格降低了原来的 $1/11$。它给出固定系数的改进，确定 $H_1/h_0$ 的有界子列仍须控制临界场与热侧标尺的相对大小。
