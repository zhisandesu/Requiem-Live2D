# 安魂曲 · Live2D 模型与骨骼绑定

[下载运行模型](https://github.com/zhisandesu/Requiem-Live2D/releases/download/v1.1.0/Requiem-Live2D-Model.zip)　·　[下载模型与绑定源码](https://github.com/zhisandesu/Requiem-Live2D/releases/download/v1.1.0/Requiem-Live2D-Rig.zip)　·　[骨骼绑定速查](docs/rig.md)　·　[两分钟演示](https://github.com/zhisandesu/Requiem-Live2D/releases/download/v1.1.0/Requiem-Live2D-Demo.mp4)

![安魂曲向鉴定师挥手](docs/cover.jpg)

《异环》安魂曲的 Live2D 同人模型。两条马尾、刘海和呆毛分别响应转头和风向。挥手、戴耳机、抱番茄等动作使用完整的上半身姿势，切换时让领口、衣袖和手保持在同一幅画里。

## 使用模型

解压运行模型包，在支持 Cubism 的播放器中打开 [Hush/Hush.model3.json](Hush/Hush.model3.json)。请保留整个 `Hush` 文件夹，避免贴图、表情或动作丢失。

| 内容 | 数量 |
| --- | ---: |
| 网格 / 变形器 | 88 / 48 |
| 参数 / 物理设置 | 75 / 24 |
| 完整姿势 / 动作组 / 表情 | 13 / 33 / 12 |
| 4096 × 4096 贴图 | 2 |

建议先试 `Nine` 看九方向转头，再试 `Breeze` 看发丝摆动。手动控制时，把 `ParamPose` 直接切到整数值。设为 9 可以抱住番茄，切回 0 恢复站姿。

## 修改绑定

骨骼绑定由 Cubism 变形器、网格和参数驱动。这里提供生成这些绑定的 Python 源码和层级数据。项目没有 Cubism Editor 的 `.cmo3` 工程，也没有分层 PSD。

| 需要调整的内容 | 对应文件 |
| --- | --- |
| 父子层级、参数范围、网格归属 | [层级表](src/hierarchy.json) 与 [绑定速查](docs/rig.md) |
| 头部、五官、身体、姿势和衣领变形 | [rig.py](src/rig.py) |
| 网格与变形器的绑定和导出 | [tree.py](src/tree.py) |
| 嘴部开合、嘴角与唇形 | [lipgrid.py](src/lipgrid.py) |
| 双马尾、刘海、呆毛和衣摆的摆动 | [physics.py](src/physics.py) |
| 贴图坐标与姿势顺序 | [art.json](src/art.json) 与 [poses.json](src/poses.json) |

### 重建

下载包含绑定源码的压缩包。已在 Windows 和 Python 3.13 下验证。在解压目录中运行以下命令，建议先备份自己的修改。

```sh
python -m pip install -r requirements.txt
python src/rig.py
python src/physics.py
```

第一段脚本会重写 `Hush/Hush.moc3`、`Hush/Hush.cdi3.json` 和 `src/hierarchy.json`。修改绑定公式后再运行它，手动改层级表不会改变绑定。第二段脚本生成 `Hush/Hush.physics3.json`。已有贴图、动作和表情可以继续使用。

## 作品说明

本项目由枝散制作，属于非官方同人作品。角色及原作相关权利归原权利人。部分美术素材使用了生成式工具。视频另配有日语语音与《半拍梦游》，两个压缩包均不含音频、网页、聊天服务或密钥。

`src/moclib` 使用 henceketh 的工具代码，保留其 [MIT 许可](src/moclib/LICENSE)。该许可适用于相应工具代码，不涵盖角色和美术素材。
