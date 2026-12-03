# Ninebot 5" TFT 投屏昼夜主题（Casting Day/Night）

九号 5 寸 TFT 仪表在投屏/导航界面有**白天 / 夜间**两套字体与状态栏颜色。这个仓库记录我们目前对这条 BLE 命令的研究结果，以及一个最小的明文帧构造示例。

## 结论

官方 App 通过 BLE 动态命令 `setDashNaviTheme` 控制仪表昼夜主题（目标板 `0x23`，cmd `0x06`，index `0xF7`）：

```text
夜间: 5A A5 04 3E 23 06 F7 01 00 01 00
白天: 5A A5 04 3E 23 06 F7 01 00 00 00
```

## 最小示例

Python：

```bash
python examples/theme_frame.py --night
python examples/theme_frame.py --day
```

Kotlin：

```kotlin
val frame = NinebotTftThemeFrame.build(night = true)
```

输出就是上面的 11 字节明文帧。

## 使用方法

1. 手机通过 BLE 连接车辆，完成 Ninebot V2 认证（`0x5B` → `0x5D`）。
2. 用你自己的会话加密层，把 11 字节明文帧封装成加密帧。
3. 通过 NUS 的写入特征发送，使用 **write without response**。
4. 夜间发 `01 00 01 00`，白天发 `01 00 00 00`；仪表字体与状态栏会立即切换。
5. 这条命令没有回应；不要等待 ACK。

详细步骤和排查见 [docs/usage.md](docs/usage.md)

## 适用范围

- 九号 5 寸 TFT 仪表（`0x23` 板）
- 已在实车验证：夜间/白天切换正常
- 其他尺寸或车型的 TFT 不一定使用同一寄存器；请先用官方 App 的同一功能对照验证

## 注意

- 只写 `0x23` 显示板，不要扩展到控车/电源/电池板。
- 官方 App 占用 BLE 时无法同时连接；测试前先划掉官方 App。
- 这条命令只影响仪表显示，不改变车辆设置。
- 本仓库是协议研究记录，不是官方文档；按 MIT 协议使用，风险自担。

## 目录

```text
README.md
docs/usage.md          # 连接、加密、发送与排查
examples/theme_frame.py
examples/theme_frame.kt
LICENSE
```

## License

MIT，见 [LICENSE](LICENSE)。

## 第三方商标与非官方声明

Ninebot、Segway、九号、及相关标识均为各自权利人的注册商标。本项目为独立第三方开源项目，与九号公司（Ninebot / Segway）以及任何车辆制造商无隶属、合作、授权或背书关系。
