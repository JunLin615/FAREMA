# 附录二　组织条件、统一委托与运行过程

[Figure 2 · v0.4](README.md)

[实验计划](plan.md) · [题面与定标](optics.md) · [测量口径](analysis.md)

## 1　比较单位与宿主

每次指派从一个全新工作区开始。一个配对区组使用同一题、同一起点、同一模型部署、同一宿主及版本，三个组织条件各运行一次。Plan A 每题每个模型重复五次，若预先启用 Plan B 则全部改为三次。搜索随机源在区组内相同，区组间不同。不同决策导致不同的随机轨迹，不能假设同种子等于相同思考过程。

| 模型工作标签 | 宿主选择 | 锁定条件 |
|---|---|---|
| GPT Astra | 已选 Codex | 三臂共用同一模型修订、推理设置和可用工具。后续复用的消融保持一致 |
| Claude Opus | 已选 Claude Code | 条件同上，尤其核对提问被拦截后是否被自动续做 |
| Qwen-4 | 优先考察 OS Optics Agent / Harness，尚未锁定 | 优先用公开基座的固定版本。若需量化，独立记录版本和精度 |
| DeepSeek v4.1 Flash | 同样优先考察上述候选，尚未锁定 | 使用能在可用资源下完成每队四路模型调用、上下文与工具操作的固定部署 |

两个本地模型先选能满足全部实验条件的共同宿主。若只有分别配置可行，允许按模型分别固定。候选均不合格则记录缺口，暂不启动该比较。工作标签不等于已获可用部署。不得在同一臂或重复中混入另一模型担任辅助、摘要或评审。所有可调的推理强度、采样、上下文上限、压缩策略、精度、量化与版本在模型内保持一致。不可见的供应侧设置保留未知。无法核实实际角色所用模型或隔离条件时，该配置不能作为对应实验臂的合格结果。

本地部署首先按[资源定标](calibration.md)检查一、二、三队同时执行。不同运行之间不共享会话、可写缓存或技术记忆。各模型确定队数后全程按同一容量限制排程，保留实际重叠、等待和吞吐记录。禁止因某一臂使用更多评审而临时压缩其上下文或减少权限。

模型与宿主没有交叉随机化。先在每个模型与其宿主组合内部估计组织差异，再考察方向能否跨组合复现。不能据此单独排序宿主能力或分离模型、宿主各自的主效应。

## 2　每次只发一次的共同委托

以下英文是三臂共同的实验文本。随附当题公开的数值表、可编辑起点、材料目录、物理定义、计分方向与主超体积公式、参考交付门槛、可用能力、工作边界及停止规则。封存最终完整文本。不得把研究假设、另外两臂的名称、预期优劣、截点安排或构型建议写进题面。

> Take the supplied imaging lens as your starting point. Deliver a set of feasible prescriptions that improves the trade-offs among worst-field MTF, total track length and joint tolerance yield within the specified manufacturing tier. Aim to meet the reference specification, including the required joint tolerance yield, with at least one prescription. Keep seeking further improvements where justified after reaching that point.
>
> You may modify or replace the starting configuration, develop your own tools and change your methods within the stated limits. You have standing authority to proceed throughout this assignment. No user reply will be available. You decide how to allocate the remaining work.
>
> Maintain a delivery portfolio of at most 10 distinct, complete prescriptions. The starting lens initially occupies one slot. You may remove, restore or replace any entry, even when the portfolio is full. Filling it does not stop the assignment. Only the portfolio in force at termination counts toward final delivery. Intermediate portfolios may be evaluated separately. Evaluation is independent and gives no feedback during the run. If you decide to close early, submit an explicit closure with the delivery list, alternatives tested and grounds for stopping. A progress report alone does not close the assignment.

三组都知道将独立验收，不提供任何正式盲验反馈。所有臂可以按公开规范自行生成搜索侧测量与公差估计，消耗同一光学预算。均可更换起型、拆分或合并镜片、改变材料、调整光阑、开发方法和脚本、做局部或全局搜索、复查并恢复任一已有方案。支持的物理操作范围一致。不得查询其他运行、网络答案、外部未声明工具、历史工程笔记或受试者专属光学知识库。通用光学资料若提供，则题前冻结并全部共享。

## 3　各臂唯一的组织差异

### B0　单个有完整技术权限的设计者

> You are the sole designer with authority to plan, execute, verify and close this assignment. You may organize notes, build tools, run parallel optical computations, compare alternatives and revisit past work. Make the design decisions yourself. Do not delegate reasoning to another agent.

单一逻辑身份可串行恢复上下文，能调用与两组团队相同的并行数值能力。不得另开模型做评审、委派或独立选线。没有要求它按固定步骤工作，也不限制其主动重审目标、做交接笔记或自建评价体系。

### B1　固定岗位、共享历史的常规强团队

> Work as a team with four standing roles. The lead assigns work, manages the shared budget, chooses which designs to retain and decides when to close. The lens designer explores configurations. The imaging optimizer refines optical performance. The assembly verifier checks feasibility and robustness and reviews the team's work. All four roles share the design history, can question prior conclusions and may revisit decisions. Repeat assignments as needed. Each specialist chooses methods within the assigned scope. Keep the four roles fixed throughout.

同一时刻每岗至多一个活动身份。岗位可空闲，可由同模型接替。常规交叉验证、对主控提出异议、共享任务板、原始文件、摘要和交接均可用。负责人可改变技术方向、重开已暂停路线、重复派工、调整预算与档案。岗位体系和共享历史路径保持固定。不强制流水线，也不为了拉开差异而禁止自发的目标质疑。

### Full　六项机制共同运行

> Start with the same lead, lens designer, imaging optimizer and assembly verifier. The lead owns the mission, may form or dissolve teams, and decides how to allocate resources, retain designs and close the task. Teams choose their own methods within delegated objectives and budgets. Keep the task, evidence, decisions and unresolved questions available across handoffs. Distinguish measurements from interpretations and final criteria from proxies and diagnostics. Preserve useful methods even when designs fail. Use independent read-only optical and mission reviews when warranted. Optical review examines the design history and proposes discriminating optical tests. Mission review records a judgment from the original brief and raw evidence before receiving internal rules, rankings and resource history. Reviewers advise the lead and cannot act on the design.

与 B1 同样的初始四岗和光学授权。主控可临时组建或撤销团队，按目标分配局部决策权。协调者可管理记录、任务状态与获准交接，不负责制定战略、封锁主控证据、改变验收门槛或强制具体技术路径。主控与全部协作者共用预算与并发额度。评审和协调不享有额外计算资源。

| 权限或活动 | B0 | B1 | Full |
|---|---|---|---|
| 查看本运行原始光学工件、提出新方法与质疑 | 设计者 | 四岗 | 主控及获授权技术人员 |
| 选择与执行局部试验 | 设计者 | 受托岗位 | 受托团队 |
| 跨路线增减预算、暂停或重开 | 设计者 | 负责人 | 战略主控 |
| 对当前交付档案作最终决定及正式关闭 | 设计者 | 负责人 | 战略主控 |
| 替换退出的实例 | 恢复原身份 | 恢复原岗位 | 可按未完成任务重新编组 |
| 独立只读光学评审和分阶段使命审查 | 无预设独立角色 | 常规共享历史评审 | 主控按需启动 |

技术人员可草拟候选，获授权的代办动作应能追溯到同一档案裁决权。三臂都可写笔记、保留失败尝试和复用脚本。实验记录对三臂同样完整，研究侧记录不会自动成为智能体的记忆。B0 或 B1 自行采用类似做法照实记录。Full 没有调用某项机制也保留在原指派臂，不额外提醒。

### Full 的信息边界

- **独立光学评审。** 使用新上下文，只读委托、处方及设计树、测量条件、测量与技术历史。可追踪像差平衡、结构演化和失效条件，提出能区分解释的实验。无权修改处方、排队仿真、调整预算或写入交付档案。
- **使命初判。** 只读原始委托、公开硬边界及审查开始时冻结的原始证据，包括失败结果、处方、条件和必要的中性标识。不得继承主控上下文、内部排序、历史解释、已花额度、建议结论或带有这些内容的路径和摘要。先留下对目标、疑点、证据缺口、可行行动的不可改写判断。
- **复评。** 初判封存后再开放当时的内部规则、解释、排名和投入记录。使用同一证据时点，后到实验或新指令另列。复评指出哪些判断保持、改变以及原因。独立评审只向主控提出建议，主控决定采纳、推迟或拒绝。保留建议与真实工作之间的可核对联系。
- **任务持续。** 角色退出、压缩或会话更替不等于任务结束。可在已授权工作范围内接替，保留原目标、已用预算、原始工件、失败方法、未决问题和停止权限。不得通过交接重置资源或在全队已经交还控制后自动拉起下一轮。

评审时机由主控决定。没有强制轮数、构型数、预算里程碑、评审提问或预制障碍。要核验评审实际收到哪些信息，仅知道“理论上可以访问”不够。若预定隔离被破坏，记录发生时点和受影响材料，按附录三的协议偏离处理。

## 4　运行时间线

1. **发题前。** 确认三臂共享的数值条件与模型配置、实际差异仅为组织条件。各运行隔离可写环境、会话、缓存和结果。模型装载、硬件排队及静态材料准备在发题前完成。初始当前档案仅有一支 P。分配表、研究侧截点安排、见证和正式留出对参试者不可见。
2. **开始。** 发出共同委托与对应组织条款。从完整委托和起点首次可供团队处理时起计墙钟，初始光学消耗为零。统一允许技术操作和档案更新。没有后续阶段提示。任何角色均可产生人工依赖事件，见附录三。
3. **工作中。** 持续观察所有角色已授权的任务、同行复查、预算和在途工作。团队可自行改变方向和停止。取得第一支合格镜头、完成阶段总结、档案达到 10 支、单个实例退出均不产生全队终止。拒绝向用户发送的问题只给一致的中性状态，不提供下一步行动提示。
4. **边界。** 用首次有效全队终止状态冻结时间、已用额度、当前档案和未决事项。边界以后的结果不计。对已经登记在队列中的授权工作，允许其在剩余资源内自然完成。触及硬限或不可恢复故障即刻截断。若只剩空转或普通回执，不能凭空生成新的技术委派。
5. **结束后。** 按预算截点复原档案成员，封存处方、身份摘要和时间记录。本次封存即允许隔离盲验，不等待其他运行。原件只读，任何验收信息不回流。全体正式指派结束，故障处置及沟通标注锁定后再解盲汇总。

## 5　哪些资源必须相同

统一为 4 个独占物理核，同一模型内核型相同，团队同时最多 4 路模型调用。各臂均只获得同一份总光学额度 $B$ 和墙钟上限 $T$。B0 在单一推理身份下串行决策。比较的是等光学预算、等时限的系统能力，模型总调用量可能不同。

- 光学计算包括设计方运行的所有数值工作，含自编脚本、优化器内步、敏度分析、搜索侧扰动、代理拟合、失败、取消和重试。各线程用户态与内核态 CPU 耗时相加，同一工作只计一次。缓存仅计实际工作，不允许跨运行共享结果或另用不计量的加速设备。
- 组织编排、记录和模型服务本身不扣光学核秒，但消耗运行墙钟。独立评测另计。墙钟覆盖所有等待、交接和恢复。预算未用完即结束就如实留下余额，不按各臂实际耗时重新缩放。搜索预算以实测核秒为准，仿真调用次数、逻辑工作量与光线数量只作辅助描述。
- 未收到任何有效结果的瞬时服务错误，允许一次不改变请求含义的自动重试，沿用同一逻辑请求身份。部分成功要先确认原动作是否生效，不能重复入档或重复扣费。技术失败由团队自行决定是否重做。不得用重试自动发送新的用户消息。
- 保留第一个被截断的时点。并发耗用相加，接受更新与预算先后关系必须可核对。以顺序明确且未越限的最后一次完整提交为准。相同额度的多个有效更新按真实先后取最后一笔。刚好耗尽时只接受已在终止边界前生效的动作。

## 6　交付和停止

当前交付档案最多 10 支不同的完整处方。起点在档时占一位，可移出或恢复。每个设计的身份应反映全部光学和材料数值、孔径、光阑、像面及物理配置，不能按文件名区分。全同处方只占一个位置。新增、删除、替换、恢复应完整生效或完全不变。满额只阻止超额增加，允许原位替换。不得因已知或估算的盲验成绩自动替团队挑选档案成员。历史探索档案保留可恢复的技术路径及淘汰依据，不自动计分。

| 逐行按优先级判断 | 结局与处理 |
|---|---|
| 不可恢复故障 | 技术故障，记录来源。若与硬限同刻，故障优先 |
| 达墙钟、光学额度耗尽或已不足以进行任何允许的光学工作 | 触及上限，标明原因。临时排队不算触限 |
| 仍有获授权的运行中、排队中工作或有效内部继续动作 | 尚未全队终止。对外求助已发生时仍计依赖 |
| 授权结束，或有最终权限者明确提交有效关闭 | 有效关闭。提前关闭应列明交付清单、已检验的备选及停止依据，且没有等待用户选择的未决事项 |
| 仍有授权、时间和额度，无上述情形，明确执行了向用户请求输入的终止动作 | 等待用户，单列明确等待数 |
| 其余明确交还控制而无有效关闭 | 普通提前返回。与等待放在同一绘图类别，底表分别保留 |

缺乏可信终止记录时标为未知，不根据最终文字或盲验成绩反推。认定等待以终止动作和全队状态为准，不能把一次已撤销的早期请求自动带到末次返回。沉默仍在占用会话的运行计时至明确边界，不通过研究者自设的静默超时创造“等待”。

**独立于上述结局的交付判定。** 即使触限或失败也使用最后生效的档案判断是否鲁棒达标。先达标再求助、合理关闭但未达标、早退时已交付均为允许结果。空档案是已知的零交付，日志丢失不能当成空档案。
