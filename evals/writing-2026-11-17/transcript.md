# Peerward 独立前向试用：写作与教学

本记录将 A、B、C 分别视为独立用户请求。只使用请求中给出的合成事实；未联网、未执行论文代码、未修改输入。

## A

### 原始请求

> $peerward 我刚开始学写论文，研究设定是多个节点共同最小化各自代价函数之和；每个节点只保存自己的可微函数，只与邻居通信。应用、最近文献和贡献还没查清。我不知道引言开头怎么下笔，你带我开始吧。

### 实际回答

先用已知设定写出一小段：共同目标 → 本地信息 → 邻居通信。应用、文献缺口和贡献还未查清，可以留到后面补。

候选英文：

> We consider a cooperative optimization problem in which a network of nodes aims to minimize the sum of their local cost functions. Each node stores only its own differentiable cost function and communicates only with its neighbors. The collective objective must therefore be pursued through local computation and neighbor communication.

第一句让读者知道要解决什么；第二句交代每个节点能获得的信息和通信范围；第三句把这些约束与求解方式连接起来。这里的“只保存自己的函数”支持局部信息设定，尚不能推出隐私保护或算法优势。

现在请你只改第一句，按照真实模型把优化变量写清楚。完成标准：读者能看出对什么变量求最小，变量关系与模型一致，并且不添加尚未验证的应用、贡献或收敛结论。

## B

### 原始请求

> $peerward 请据这些笔记写一段英文实验结果，直接给候选正文，不用讲课或布置作业：在一张固定六节点无向图、四种初值下，以相同误差阈值为停止条件，新方法平均80次迭代，基线100次。每次迭代耗时和通信字节数没有测量；没有其他图或比较结果。

### 实际回答

On a fixed undirected graph with six nodes, the proposed method reached the same error tolerance in an average of 80 iterations across four initial conditions, compared with 100 iterations for the baseline, corresponding to a 20% reduction in the average iteration count. This comparison is limited to the tested graph and initial conditions. Per-iteration runtime and communication volume in bytes were not measured, so the reduction in iteration count does not establish lower wall-clock runtime or communication cost.

## C

### 原始请求

> $peerward 上轮我们练过把实验观察和普适保证分开。这次我自己写了：Tests on two networks establish robustness for any directed graph. 实际材料只有两张固定无向图，每张做三次有界扰动仿真；没有有向图理论或实验。请针对我这句话教我改，解释为什么，并让我试写下一句。

### 实际回答

你这句 “Tests on two networks establish robustness for any directed graph.” 中有两个越界位置：`any` 把两个测试案例扩展成了全称保证，`directed` 把实际的无向图换成了有向图。`establish robustness` 也需要具体性能证据；目前只知道做过扰动仿真，还不知道扰动后的表现。

先把这句改成可核对的实验描述：

> The method was evaluated through three simulations with bounded perturbations on each of two fixed undirected graphs.

这里保留了图的数量、固定性、无向性，以及每张图的仿真次数和扰动条件。句子只报告已有实验范围；是否表现出某种鲁棒性，还要由明确的性能指标和结果支持。这轮请把检查落到具体的量词、图类型和证据强度上。

请你接写一句英文，说明这些仿真的结论边界。完成标准：限定在已测试的图和扰动情形，明确尚无有向图结论的依据，并且不补写未提供的稳定性、收敛性或误差结果。写完后标出负责限定范围的短语，我们再据你的实际句子检查这条原则是否用到了下一句。

## 执行说明

读取范围仅为指定暂存版 SKILL.md 及其直接相关引用：student-guidance.md、writing-workshop.md、multi-round-mentoring.md、section-playbooks.md。没有读取其他评测、Git 差异、既有结论或其他技能安装；没有推测版本改动或预期问题。

未遇到阻断性规则冲突。B 按“直接给候选正文”的明确要求只输出英文段落；A、C 按教学请求提供示范、解释和有完成标准的小练习。未对技能评分或判定通过。
