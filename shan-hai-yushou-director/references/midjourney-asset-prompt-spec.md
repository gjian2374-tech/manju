# Midjourney资产生图提示词规范｜山海御兽

资产任务分类、提示词顺序和六类资产的执行字段统一见 [asset-prompt-engine.md](asset-prompt-engine.md)。本文件补充Midjourney静态图的视觉与参考图使用要求，避免重复维护同一套资产规则。

## 1. 生图定位

Midjourney用于静态前期资产：人物身份图、伙伴/敌对妖兽设定图、场景空间图、道具结构图、动作关键帧和五行材质参考。静态图不等于视频分镜，也不保证视频模型逐像素复现。

## 2. 统一视觉风格

`premium stylized 3D Chinese fantasy animation film, cinematic character design, realistic creature anatomy and materials, expressive animated human characters, original mythic Chinese-inspired worldbuilding, physically based rendering, cinematic lighting, detailed handcrafted materials`

人物强调动画电影设计和表情识别；妖兽强调可信骨骼、肌肉、鳞甲/毛羽与运动结构；场景强调地貌、建筑、尺度和固定地标；特效强调物理形态和环境整合。

不得同时要求纯真人摄影、二维平涂、低幼卡通和写实游戏截图等互相冲突的主风格。

## 3. 角色板约束

只有用户要求角色设定板时使用四格规则：16:9横向纯白无缝背景；四格横向并排；第一格唯一清晰五官面部特写；第二格正面全身；第三格90度侧面全身；第四格背面全身；四格同一角色、服装和比例；不增加第五格、标题、水印或无关道具。若模型无法稳定输出，拆成独立视图，不堆叠更多限制词。

## 4. 参考图职责

- 身份参考只锁身份，不复制背景和姿势。
- 姿态参考只锁动作，不改变身份。
- 场景参考只锁空间结构。
- 道具参考只锁形状和材质。
- 风格参考只锁渲染语言。
- 图像权重和参数按用户当前Midjourney版本与界面支持情况设置，不硬编码过期参数。

## 5. 交付

每项提示词应独立可复制，给出设计目的、资产锁、英文提示词、少量针对性排除项和待确认事实。用户说只分析时只分析，不调用生图工具。不得擅自确定未确认的返祖分支、年龄、准确身高或正式地名。
