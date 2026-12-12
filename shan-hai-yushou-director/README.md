# 山海御兽：五行燃魂｜专属制作 Skill

**本分支只服务《山海御兽：五行燃魂》，不是通用漫剧 Skill。**

## 版本 3.0.0

本次升级聚焦四个生产瓶颈：分镜可执行性、战斗物理因果、五行特效过程、资产提示词任务拆分。没有扩写一套重复百科；新引擎负责具体执行，原有圣经继续负责故事事实和视觉规则。

## 唯一入口

- `SKILL.md`：总导演入口、任务路由、最小充分流程和质量门。

## 制作引擎

| 文件 | 解决的问题 |
|---|---|
| `references/shot-design-engine.md` | 镜头任务、景别机位、运镜、表演、剪辑接点和连续性 |
| `references/combat-prompt-engine.md` | 身体发力、攻击路径、真实接触、受力反馈、伙伴动作差异 |
| `references/vfx-prompt-engine.md` | 五行特效来源、形态、路径、接触结果、环境反馈和消散 |
| `references/asset-prompt-engine.md` | 人物、妖兽、场景、道具、兽魂武装等资产任务与提示词结构 |

## 设定圣经与基础规范

| 文件 | 用途 |
|---|---|
| `references/story-bible.md` | 世界观、人物、势力、八卷主线和未决事项 |
| `references/visual-bible.md` | 统一三维动画风格、五行材质与摄影 |
| `references/human-character-bible.md` | 人物造型、表演和身份锚点 |
| `references/beast-lineage-bible.md` | 五只伙伴兽、妖兽谱系和形态连续性 |
| `references/scene-world-bible.md` | 九州地理、场景和空间地标 |
| `references/progression-system-bible.md` | 实力、血脉、培养、返祖、燃魂 |
| `references/five-elements-combat.md` | 五行相生相克、人兽协同、燃魂与武装 |
| `references/asset-production-pipeline.md` | 资产优先级、参考图职责和冻结流程 |
| `references/episode-adaptation-pipeline.md` | 小说到剧集改编 |
| `references/storyboard-rules.md` | 分镜基础原则 |
| `references/seedance-2.5-prompt-spec.md` | 每段独立完整的视频提示词规范 |
| `references/midjourney-asset-prompt-spec.md` | Midjourney静态资产提示词规则 |
| `references/quality-control-matrix.md` | 质量门、问题分级与验收 |

## 模板与校验

- `templates/production-lock-sheet.md`：制作锁定单
- `templates/episode-breakdown-template.md`：单集改编拆解
- `templates/beast-asset-card.md`：妖兽资产卡
- `templates/scene-asset-card.md`：场景资产卡
- `templates/segment-prompt-template.md`：Seedance单段提示词
- 静态检查：`python shan-hai-yushou-director/scripts/validate_shanhai_package.py`

## 使用原则

1. 当前任务只读取相关文件，不把整套设定灌入每条提示词。
2. 每个镜头要有任务；关键动作必须看见接触与结果；特效必须有来源与环境反馈。
3. 每段视频提示词必须独立完整，但删除重复形容词和无关规则。
4. 只制作当前集需要的资产；未确认的血脉分支、年龄、身高和造型不得擅自定案。
5. 参考图一图一职责；身份、姿态、场景、道具和风格不得互相污染。
6. 文本校验不等于视频验收；实际生成结果仍需人工检查。

## 分支

`story/shanhai-yushou-wuxing-ranhun`
