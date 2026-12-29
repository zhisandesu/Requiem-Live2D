# 骨骼绑定速查

角色转头时，脸和头发随头部转动，耳机、揉眼睛和掩嘴的手还要跟上脸的位置。想调这些部位，先从变形器层级找到父节点，再看驱动它的参数。

[完整层级数据](../src/hierarchy.json) · [绑定公式](../src/rig.py) · [头发与衣摆物理](../src/physics.py) · [嘴部网格](../src/lipgrid.py)

## 完整姿势

`ParamPose` 使用 0 到 12 的整数，动作间直接切换，避免插值经过无关姿势。`ParamPoseLift` 与 `ParamPoseSwing` 分别控制当前姿势的起伏和轻摆。扶耳机时还要设置 `ParamPhones`。左右均以角色自身为准。

| 值 | 姿势 | 绘制节点 |
| ---: | --- | --- |
| 0 | 自然站姿 | `DrawingBase` |
| 1 | 挥手 | `DrawingWave` |
| 2 | 比耶 | `DrawingPeace` |
| 3 | 握拳加油 | `DrawingCheer` |
| 4 | 指一下 | `DrawingPoint` |
| 5 | 绞着手 | `DrawingShy` |
| 6 | 抱臂 | `DrawingPout` |
| 7 | 手放心口 | `DrawingSleep` |
| 8 | 扶耳机 | `DrawingPhones` |
| 9 | 抱番茄 | `DrawingCuddle` |
| 10 | 揉眼睛 | `DrawingRub` |
| 11 | 掩嘴 | `DrawingCover` |
| 12 | 伸懒腰 | `DrawingStretch` |

## 参数范围

| 参数 | 中文名 | 最小 | 默认 | 最大 |
| --- | --- | ---: | ---: | ---: |
| `ParamAngleX` | 头部左右 | -30 | 0 | 30 |
| `ParamAngleY` | 头部俯仰 | -30 | 0 | 30 |
| `ParamAngleZ` | 头部倾斜 | -20 | 0 | 20 |
| `ParamBodyAngleX` | 身体转向 | -10 | 0 | 10 |
| `ParamBodyAngleY` | 身体起伏 | -10 | 0 | 10 |
| `ParamBodyAngleZ` | 身体重心 | -10 | 0 | 10 |
| `ParamBreath` | 呼吸 | 0 | 0 | 1 |
| `ParamEyeBallX` | 视线左右 | -1 | 0 | 1 |
| `ParamEyeBallY` | 视线上下 | -1 | 0 | 1 |
| `ParamEyeBallForm` | 瞳孔大小 | -1 | 0 | 1 |
| `ParamMouthOpenY` | 嘴巴开合 | 0 | 0 | 1 |
| `ParamMouthForm` | 嘴角 | -1 | 0 | 1 |
| `ParamLipShape` | 圆唇与展唇 | -1 | 0 | 1 |
| `ParamCheek` | 脸红 | 0 | 0 | 1 |
| `ParamCheekPuff` | 鼓腮 | 0 | 0 | 1 |
| `ParamTears` | 泪花 | 0 | 0 | 1 |
| `ParamStep` | 提脚 | -1 | 0 | 1 |
| `ParamSkirt` | 裙摆 | -1 | 0 | 1 |
| `ParamHairAhoge` | 呆毛 | -1 | 0 | 1 |
| `ParamPose` | 完整姿势 | 0 | 0 | 12 |
| `ParamPoseLift` | 姿势起伏 | -1 | 0 | 1 |
| `ParamPoseSwing` | 姿势轻摆 | -1 | 0 | 1 |
| `ParamAirFlow` | 柔风方向 | -1 | 0 | 1 |
| `ParamTailSpread` | 双尾开合 | -1 | 0 | 1 |
| `ParamTressR` | 右细发回摆 | -1 | 0 | 1 |
| `ParamTressL` | 左细发回摆 | -1 | 0 | 1 |
| `ParamHairAhogeBend` | 呆毛回弹 | -1 | 0 | 1 |
| `ParamAhogeMood` | 呆毛情绪 | -1 | 0 | 1 |
| `ParamHairCenter` | 中央碎发 | -1 | 0 | 1 |
| `ParamFringeFlow` | 额发回摆 | -1 | 0 | 1 |
| `ParamFringeLift` | 额发轻扬 | -1 | 0 | 1 |
| `ParamEyeSpark` | 眼神光 | -1 | 0 | 1 |
| `ParamEyeDew` | 湿润亮边 | 0 | 0.5 | 1 |
| `ParamEyeFocus` | 近看与远望 | -1 | 0 | 1 |
| `ParamPhones` | 戴耳机 | 0 | 0 | 1 |
| `ParamNoteA` | 右侧音符 | 0 | 0 | 1 |
| `ParamNoteB` | 左侧音符 | 0 | 0 | 1 |
| `ParamDreamA` | 小睡符号 | 0 | 0 | 1 |
| `ParamDreamB` | 熟睡符号 | 0 | 0 | 1 |
| `ParamEyeROpen` | 右眼开合 | 0 | 1 | 1.32 |
| `ParamEyeRSmile` | 右眼笑意 | 0 | 0 | 1 |
| `ParamBrowRY` | 右眉高度 | -1 | 0 | 1 |
| `ParamBrowRAngle` | 右眉角度 | -1 | 0 | 1 |
| `ParamLashR` | 右睫毛轻颤 | -1 | 0 | 1 |
| `ParamFeatherR` | 右睫毛余摆 | -1 | 0 | 1 |
| `ParamEyeRShape` | 右眼尾神态 | -1 | 0 | 1 |
| `ParamBrowRForm` | 右眉弧度 | -1 | 0 | 1 |
| `ParamHairTailR` | 右马尾 | -1 | 0 | 1 |
| `ParamHairWispR` | 右外发丝 | -1 | 0 | 1 |
| `ParamHairSideR` | 右鬓发 | -1 | 0 | 1 |
| `ParamHairFrontR` | 右刘海 | -1 | 0 | 1 |
| `ParamHairBowR` | 右发结 | -1 | 0 | 1 |
| `ParamHairRibbonR` | 右垂带 | -1 | 0 | 1 |
| `ParamHairTipR` | 右发梢 | -1 | 0 | 1 |
| `ParamHairLoopR` | 右后侧细发 | -1 | 0 | 1 |
| `ParamHairInnerR` | 右内翘发 | -1 | 0 | 1 |
| `ParamHairDragR` | 右发梢余摆 | -1 | 0 | 1 |
| `ParamEyeLOpen` | 左眼开合 | 0 | 1 | 1.32 |
| `ParamEyeLSmile` | 左眼笑意 | 0 | 0 | 1 |
| `ParamBrowLY` | 左眉高度 | -1 | 0 | 1 |
| `ParamBrowLAngle` | 左眉角度 | -1 | 0 | 1 |
| `ParamLashL` | 左睫毛轻颤 | -1 | 0 | 1 |
| `ParamFeatherL` | 左睫毛余摆 | -1 | 0 | 1 |
| `ParamEyeLShape` | 左眼尾神态 | -1 | 0 | 1 |
| `ParamBrowLForm` | 左眉弧度 | -1 | 0 | 1 |
| `ParamHairTailL` | 左马尾 | -1 | 0 | 1 |
| `ParamHairWispL` | 左外发丝 | -1 | 0 | 1 |
| `ParamHairSideL` | 左鬓发 | -1 | 0 | 1 |
| `ParamHairFrontL` | 左刘海 | -1 | 0 | 1 |
| `ParamHairBowL` | 左发结 | -1 | 0 | 1 |
| `ParamHairRibbonL` | 左垂带 | -1 | 0 | 1 |
| `ParamHairTipL` | 左发梢 | -1 | 0 | 1 |
| `ParamHairLoopL` | 左后侧细发 | -1 | 0 | 1 |
| `ParamHairInnerL` | 左内翘发 | -1 | 0 | 1 |
| `ParamHairDragL` | 左发梢余摆 | -1 | 0 | 1 |

## 变形器层级

| 变形器 | 上级 | 网格分段 | 驱动参数 |
| --- | --- | --- | --- |
| `Torso` | 根节点 | 9 × 26 | `ParamBodyAngleX`、`ParamBodyAngleY`、`ParamBodyAngleZ`、`ParamBreath` |
| `Tilt` | `Torso` | 4 × 5 | `ParamAngleZ` |
| `Hair` | `Tilt` | 16 × 17 | `ParamAngleX`、`ParamAngleY` |
| `Rear` | `Tilt` | 16 × 17 | `ParamAngleX`、`ParamAngleY` |
| `Skin` | `Tilt` | 16 × 17 | `ParamAngleX`、`ParamAngleY`、`ParamMouthOpenY`、`ParamCheekPuff` |
| `Ears` | `Tilt` | 16 × 17 | `ParamAngleX`、`ParamAngleY` |
| `Features` | `Tilt` | 16 × 17 | `ParamAngleX`、`ParamAngleY` |
| `Neck` | `Torso` | 4 × 8 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ` |
| `Dress` | `Torso` | 21 × 23 | `ParamSkirt` |
| `LegR` | `Torso` | 4 × 11 | `ParamStep` |
| `LegL` | `Torso` | 4 × 11 | `ParamStep` |
| `SelectBase` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingBase` | `SelectBase` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectWave` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingWave` | `SelectWave` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing`、`ParamAngleX`、`ParamAngleZ` |
| `SelectPeace` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingPeace` | `SelectPeace` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing`、`ParamAngleX`、`ParamAngleZ` |
| `SelectCheer` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingCheer` | `SelectCheer` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectPoint` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingPoint` | `SelectPoint` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing`、`ParamAngleX`、`ParamAngleZ` |
| `SelectShy` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingShy` | `SelectShy` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectPout` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingPout` | `SelectPout` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectSleep` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingSleep` | `SelectSleep` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectPhones` | `Dress` | 2 × 2 | `ParamPose` |
| `ContactPhones` | `SelectPhones` | 31 × 32 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ` |
| `DrawingPhones` | `ContactPhones` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectCuddle` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingCuddle` | `SelectCuddle` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectRub` | `Dress` | 2 × 2 | `ParamPose` |
| `ContactRub` | `SelectRub` | 31 × 32 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ` |
| `DrawingRub` | `ContactRub` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectCover` | `Dress` | 2 × 2 | `ParamPose` |
| `ContactCover` | `SelectCover` | 31 × 32 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ` |
| `DrawingCover` | `ContactCover` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `SelectStretch` | `Dress` | 2 × 2 | `ParamPose` |
| `DrawingStretch` | `SelectStretch` | 38 × 35 | `ParamPoseLift`、`ParamPoseSwing` |
| `LocksR` | `Rear` | 10 × 18 | `ParamHairTailR`、`ParamHairTipR` |
| `AirR` | `LocksR` | 10 × 18 | `ParamAirFlow`、`ParamTailSpread`、`ParamHairDragR` |
| `LocksL` | `Rear` | 10 × 18 | `ParamHairTailL`、`ParamHairTipL` |
| `AirL` | `LocksL` | 10 × 18 | `ParamAirFlow`、`ParamTailSpread`、`ParamHairDragL` |
| `LidsR` | `Features` | 14 × 10 | `ParamEyeRShape`、`ParamEyeBallY` |
| `FocusR` | `Features` | 4 × 4 | `ParamEyeFocus` |
| `LidsL` | `Features` | 14 × 10 | `ParamEyeLShape`、`ParamEyeBallY` |
| `FocusL` | `Features` | 4 × 4 | `ParamEyeFocus` |

## 物理设置

| 部位 | 输入参数 | 输出参数 |
| --- | --- | --- |
| 右上睫毛回弹 | `ParamEyeROpen`、`ParamAngleY`、`ParamEyeBallY` | `ParamFeatherR` |
| 右马尾与发梢 | `ParamAngleX`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamBodyAngleY`、`ParamAirFlow`、`ParamTailSpread` | `ParamHairTailR`、`ParamHairTipR` |
| 右末端余摆 | `ParamAngleX`、`ParamAngleZ`、`ParamHairTailR`、`ParamTailSpread`、`ParamAirFlow` | `ParamHairDragR` |
| 右鬓发 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamAirFlow` | `ParamHairSideR` |
| 右刘海 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamAirFlow` | `ParamHairFrontR` |
| 右蝴蝶结 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamAirFlow` | `ParamHairBowR` |
| 右外发丝 | `ParamAngleX`、`ParamAngleZ`、`ParamAirFlow`、`ParamTailSpread`、`ParamHairTailR` | `ParamHairWispR` |
| 右后侧细发 | `ParamAirFlow`、`ParamAngleX`、`ParamAngleZ`、`ParamTailSpread` | `ParamHairLoopR` |
| 右内翘发 | `ParamHairTailR`、`ParamAngleZ`、`ParamBodyAngleY`、`ParamAirFlow`、`ParamAngleX` | `ParamHairInnerR` |
| 右蝴蝶结垂带 | `ParamAngleZ`、`ParamAngleX`、`ParamAirFlow`、`ParamHairBowR` | `ParamHairRibbonR` |
| 左上睫毛回弹 | `ParamEyeLOpen`、`ParamAngleY`、`ParamEyeBallY` | `ParamFeatherL` |
| 左马尾与发梢 | `ParamAngleX`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamBodyAngleY`、`ParamAirFlow`、`ParamTailSpread` | `ParamHairTailL`、`ParamHairTipL` |
| 左末端余摆 | `ParamAngleX`、`ParamAngleZ`、`ParamHairTailL`、`ParamTailSpread`、`ParamAirFlow` | `ParamHairDragL` |
| 左鬓发 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamAirFlow` | `ParamHairSideL` |
| 左刘海 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamAirFlow` | `ParamHairFrontL` |
| 左蝴蝶结 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamBodyAngleX`、`ParamAirFlow` | `ParamHairBowL` |
| 左外发丝 | `ParamAngleX`、`ParamAngleZ`、`ParamAirFlow`、`ParamTailSpread`、`ParamHairTailL` | `ParamHairWispL` |
| 左后侧细发 | `ParamAirFlow`、`ParamAngleX`、`ParamAngleZ`、`ParamTailSpread` | `ParamHairLoopL` |
| 左内翘发 | `ParamHairTailL`、`ParamAngleZ`、`ParamBodyAngleY`、`ParamAirFlow`、`ParamAngleX` | `ParamHairInnerL` |
| 左蝴蝶结垂带 | `ParamAngleZ`、`ParamAngleX`、`ParamAirFlow`、`ParamHairBowL` | `ParamHairRibbonL` |
| 中间碎发 | `ParamAngleX`、`ParamAngleZ`、`ParamAngleY`、`ParamAirFlow` | `ParamHairCenter` |
| 头顶翘发 | `ParamAngleX`、`ParamAngleY`、`ParamAngleZ`、`ParamAirFlow` | `ParamHairAhoge` |
| 呆毛回弹 | `ParamAngleY`、`ParamBodyAngleY`、`ParamHairAhoge`、`ParamAhogeMood`、`ParamAngleZ` | `ParamHairAhogeBend` |
| 毛衣下摆 | `ParamBodyAngleX`、`ParamBodyAngleZ`、`ParamStep` | `ParamSkirt` |

## 动作

| 动作 | 动作组 | 时长（秒） | 循环 |
| --- | --- | ---: | --- |
| 困困待机 | [Idle](../Hush/motions/Idle.motion3.json) | 14.40 | 是 |
| 点头打盹 | [Doze](../Hush/motions/Doze.motion3.json) | 8.80 | 否 |
| 揉揉眼睛 | [RubEyes](../Hush/motions/RubEyes.motion3.json) | 5.40 | 否 |
| 伸个懒腰 | [Stretch](../Hush/motions/Stretch.motion3.json) | 6.20 | 否 |
| 抱紧番茄 | [Cuddle](../Hush/motions/Cuddle.motion3.json) | 8.90 | 否 |
| 抱枕小睡 | [Nap](../Hush/motions/Nap.motion3.json) | 12.00 | 是 |
| 摸摸头 | [Pat](../Hush/motions/Pat.motion3.json) | 5.20 | 否 |
| 装睡偷看 | [Peek](../Hush/motions/Peek.motion3.json) | 5.60 | 否 |
| 嗯？ | [Really](../Hush/motions/Really.motion3.json) | 3.77 | 否 |
| 我没睡 | [Deny](../Hush/motions/Deny.motion3.json) | 4.90 | 否 |
| 听音乐 | [Music](../Hush/motions/Music.motion3.json) | 22.60 | 否 |
| 走神 | [Daydream](../Hush/motions/Daydream.motion3.json) | 9.60 | 是 |
| 侧耳听 | [Listen](../Hush/motions/Listen.motion3.json) | 5.60 | 是 |
| 左右张望 | [Look](../Hush/motions/Look.motion3.json) | 4.60 | 否 |
| 点头 | [Nod](../Hush/motions/Nod.motion3.json) | 2.40 | 否 |
| 摇头 | [No](../Hush/motions/No.motion3.json) | 2.67 | 否 |
| 九方向转头 | [Nine](../Hush/motions/Nine.motion3.json) | 11.20 | 是 |
| 风吹发梢 | [Breeze](../Hush/motions/Breeze.motion3.json) | 8.80 | 是 |
| 挥手 | [Wave](../Hush/motions/Wave.motion3.json) | 4.60 | 否 |
| 比耶 | [Peace](../Hush/motions/Peace.motion3.json) | 4.10 | 否 |
| 指一下 | [Point](../Hush/motions/Point.motion3.json) | 4.60 | 否 |
| 加油 | [Cheer](../Hush/motions/Cheer.motion3.json) | 4.10 | 否 |
| 眨眼示意 | [Wink](../Hush/motions/Wink.motion3.json) | 2.10 | 否 |
| 躲开视线 | [Shy](../Hush/motions/Shy.motion3.json) | 5.00 | 否 |
| 气鼓鼓 | [Pout](../Hush/motions/Pout.motion3.json) | 4.10 | 否 |
| 吓一跳 | [Startle](../Hush/motions/Startle.motion3.json) | 3.27 | 否 |
| 偷笑 | [Laugh](../Hush/motions/Laugh.motion3.json) | 3.70 | 否 |
| 委屈 | [Tears](../Hush/motions/Tears.motion3.json) | 4.80 | 否 |
| 打哈欠 | [Yawn](../Hush/motions/Yawn.motion3.json) | 5.10 | 否 |
| 鞠躬 | [Bow](../Hush/motions/Bow.motion3.json) | 3.90 | 否 |
| 左右踏步 | [Bounce](../Hush/motions/Bounce.motion3.json) | 4.80 | 是 |
| 说话练习 | [Talk](../Hush/motions/Talk.motion3.json) | 5.40 | 是 |
| 再拍一张 | [Photo](../Hush/motions/Photo.motion3.json) | 13.80 | 否 |
