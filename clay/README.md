# 听潮邮局 · 黏土定格版

[看成片](../Tide-Post-Office-Clay.mp4) · [24 个镜头一览](../docs/tidepost/clay-shots.jpg) · [打开场景](../Tide%20Post%20Office.blend) · [听原声](../tidepost/public/tidepost.m4a) · [纸绘原版](../Tide-Post-Office.mp4)

全片 3 分钟，共 24 个镜头。Blender 每秒拍 12 个姿势。
每张画面放两帧，输出 1920 × 1080、24 fps。
原版的故事、信件、音乐和拟音都保留了。

## 微缩片场

![小皮在灯下把风铃声压进纸里。](../docs/tidepost/clay-counter.jpg)

小皮的头和胸口保留了揉捏的凹痕。指纹随偶一起转动。
眼珠、眼皮和闭眼的弧线是三组替换件。红围巾上缝着一排短针。
星鲸玛琳有两根吊线。尾柄的弯曲先传到尾鳍，接着才拍水。

![小皮捧起盐地上最后一枚海螺。](../docs/tidepost/clay-shell.jpg)

海螺由一根逐渐收细的管子盘成。螺口卷边，内壁一圈比一圈暗。
到最后一个镜头，窗台上有了积水，螺口深处也亮起一盏小灯。

![纸船在玛琳身边涨落。](../docs/tidepost/clay-tide.jpg)

看三只船试音时的次序。蜜黄先跳，朱红紧接着拍一下，松绿最后落下。
到天海，这三个动作已经传遍整支船队。

## 打开工程

使用 Blender 5.3。按空格播放。时间线上每个标记都是一处剪辑点。
原声已打包。信和片名已转成网格。画外字幕和片尾淡出由 FFmpeg 合成。

| 帧 | 镜头 | 看哪里 |
| --- | --- | --- |
| 239 | 折一声铃 | 小皮压住纸角。 |
| 610 | 玛琳的信 | 鲸背邮票和天海邮戳。 |
| 794 | 空海螺 | 小皮把海螺转向自己。 |
| 1141 | 水缸 | 第一串水滴溅起的涟漪。 |
| 1376 | 摇篮曲 | 黄铜舷窗里，妈妈戴着星扣。 |
| 1794 | 听潮 | 玛琳闭上眼睛。 |
| 1900 | 摆尾 | 尾鳍拍到天海。 |
| 2141 | 窗台 | 第一封蓝信浮在水面上。 |

在大纲视图中展开 Pip 和 Marina，即可调整偶的动作。
带编号的物体是各镜头的集合实例。布景只在对应的帧范围内显示。
要编辑布景，可在大纲视图的「Blender 文件」模式下查找对应集合。
修改工程后请另存，再运行重建脚本。

## 从源码重建

在仓库根目录运行。需要 Blender 5.3、带 libass 的 FFmpeg 和 Python 3.10 以上。
也可用 Blender 自带的 Python。脚本无需安装额外的 Python 包。

建模使用华文楷体和 Times New Roman Bold。默认查找 Windows 字体目录。
可用环境变量 `POST_FONTS` 指向含 `STKAITI.TTF` 与 `timesbd.ttf` 的文件夹。
合成字幕时使用本机的 Noto Serif SC。

```powershell
blender -b --factory-startup --python-exit-code 1 -P clay/build.py -a
python clay/finish.py
```

第一条命令重建并覆盖 `Tide Post Office.blend`，再渲染 2,160 张 PNG 到 `frames/post/`。
去掉 `-a` 可只建场景。将它换成 `-f 239,610,794,1794,1900` 可抽帧。
已有场景可直接运行 `blender -b "Tide Post Office.blend" -a`。

第二条命令从原版脚本读取 20 条字幕，编码画面并封装原声。
它会覆盖根目录中的黏土版 MP4 和封面，再解码核对帧数、时长和 AAC。
单独复查可用 `python clay/finish.py --verify-only`。

| 脚本 | 内容 |
| --- | --- |
| [build.py](build.py) | 镜头顺序、场景实例、声轨 |
| [stage.py](stage.py) | 摄影机、布光、颜料、天幕 |
| [puppets.py](puppets.py) | 小皮和玛琳的动作与表情 |
| [harbor.py](harbor.py) | 听潮镇、灯塔、天海和寄声船 |
| [props.py](props.py) | 邮局柜台、风铃、海螺和折纸 |
| [mail.py](mail.py) | 0–54 秒，收信 |
| [shore.py](shore.py) | 54–102 秒，采声 |
| [swell.py](swell.py) | 102–154 秒，试音、摇篮曲与纸船潮 |
| [rain.py](rain.py) | 154–180 秒，拍水与回信 |
| [finish.py](finish.py) | 字幕、编码、封装和校验 |
