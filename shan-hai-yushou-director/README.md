# 山海御兽：五行燃魂｜专属制作 Skill

**本分支只服务《山海御兽：五行燃魂》，不作为通用漫剧 Skill。**

## 项目视觉身份

风格类别：**东方神话幻想题材的高品质三维动画电影（stylized cinematic 3D animation）**。

- 妖兽写实：可信生物结构、骨骼肌肉、毛鳞甲羽与动作惯性。
- 人物动画化：东方奇幻动画电影角色，表情张力清晰，非纯真人、非低幼Q版。
- 场景史诗化：原创九州山海地貌、中国建筑语言、可复用空间地标。
- 战斗水墨化：三维物理战斗为主体，水墨笔触辅助五行轨迹与碰撞。
- 特效物理化：每种能力具备来源、路径、接触、结果和环境反馈。

默认模型 Seedance 2.5，默认16:9横屏；实际时长和平台参数遵从用户指定。

## 唯一入口

- `SKILL.md`：v2.0.0唯一导演入口，含任务路由、生产流水线、输出规范与质量门。

## 参考圣经

| 文件 | 用途 |
|---|---|
| `references/story-bible.md` | 世界观、人物、势力、八卷主线与未决事项 |
| `references/visual-bible.md` | 统一视觉风格、五行视觉语法、材质和摄影 |
| `references/midjourney-asset-prompt-spec.md` | Midjourney人物/妖兽/场景/道具资产提示词规范 |
| `references/human-character-bible.md` | 人物造型、表演、身份锚点 |
| `references/beast-lineage-bible.md` | 五只伙伴兽、妖兽谱系、形态连续性 |
| `references/scene-world-bible.md` | 九州地理、场景类别、空间资产规范 |
| `references/progression-system-bible.md` | 实力等级、血脉等级、培养、返祖、燃魂 |
| `references/five-elements-combat.md` | 五行相生相克、战斗因果、合击和武装 |
| `references/asset-production-pipeline.md` | 人物/妖兽/场景/道具/特效资产流程 |
| `references/episode-adaptation-pipeline.md` | 小说到漫剧的六步改编流程 |
| `references/storyboard-rules.md` | 镜头职责、空间调度、对白和连续性 |
| `references/seedance-2.5-prompt-spec.md` | Seedance每段完整提示词规则 |
| `references/quality-control-matrix.md` | 十道质量门、问题分级与交付检查 |

## 制作模板

- `templates/production-lock-sheet.md`：每集制作锁定单
- `templates/episode-breakdown-template.md`：单集改编拆解
- `templates/beast-asset-card.md`：妖兽资产卡
- `templates/scene-asset-card.md`：场景资产卡
- `templates/segment-prompt-template.md`：Seedance单段提示词模板

## 静态校验

从仓库根目录执行：

```bash
python shan-hai-yushou-director/scripts/validate_shanhai_package.py
```

该脚本检查专属文件是否齐全、关键项目规则是否存在、内部Markdown链接是否有效。它不评价实际生成视频画质。

## 规则边界

1. 用户原文与明确指令优先于导演提案。
2. 未确认设定必须标注待定，尤其是小火返祖朱厌/祸斗、小金返祖金乌/貔貅等分支。
3. 原仓库通用引擎仅提供底层方法，不得覆盖本作故事、视觉、五行和妖兽规则。
4. 角色、场景、技能和神话兽造型全部原创，不复制参考作品的具体角色、服装、招式或场景。
5. 本 Skill 不生成视频；生成结果必须另行人工验收。

## 版本

- 专属分支：`story/shanhai-yushou-wuxing-ranhun`
- Skill：`2.0.0`
- 定位：作品专属制作系统，不是通用模板
