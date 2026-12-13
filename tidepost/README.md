# 听潮邮局 · 动画工程

[成片](../Tide-Post-Office.mp4) · [听潮镇邮路志](../GLOSSARY.md) · [立体声原声](public/tidepost.m4a)

24 个镜头。1920 × 1080，24 fps，共 4,320 帧。使用中文画面文字，无人声旁白。
画面由 Canvas 逐帧绘制。纸纹固定在画幅上。远山、屋顶和前景有各自的移动速度。

## 预览与输出

从本目录运行。制作环境为 Windows、Node.js 24、FFmpeg 和 PowerShell 7。
中文使用本机的 Noto Serif SC、华文楷体。宋体和楷体可作后备。
其他机器上的字体会影响字形和行宽。

```powershell
npm ci
npm run dev
```

在 Remotion Studio 里打开 Tidepost。可调整镜头、故事文字和音乐的位置。
角色动作、画内信纸和布景由脚本控制。调整它们时请编辑下表中的文件。

```powershell
npm run lint
.\export.ps1
```

输出到 `out/Tide-Post-Office.mp4`。分三段渲染，再连续编码。
第二遍编码直接封装已混好的 AAC，保持音轨从头到尾连续。
只改声音时，加 `-ReuseReels` 复用本地的三段画面。

## 调整配乐

乐器来自项目里的 [VSCO 2 CE 录音](../orchestra/README.md)。
音乐和拟音按电影时间写在 Python 里。复用上部短片的采样器、混响和角色叫声。
仓库附带混音。重新合成需 Python 3.10 以上、NumPy 和 FFmpeg。

```powershell
.\export.ps1 -RebuildSound -Python python
```

也可以把 `-Python` 后的值换成 Blender 5.3 所带 python.exe 的完整路径。
单跑 `python music.py` 可试听 `public/tidepost.wav`。导出脚本会加 2.1 dB 再做 AAC。

| 文件 | 调整内容 |
| --- | --- |
| [Composition.tsx](src/Composition.tsx) | 剪辑点、片名、叙事文字、声轨 |
| [ink.ts](src/ink.ts) | 坐标、颜料、纤维和发光效果 |
| [cast.ts](src/cast.ts) | 小皮、玛琳、纸船和海螺 |
| [harbor.ts](src/harbor.ts) | 天海鱼群、山、房屋、灯塔 |
| [post.ts](src/post.ts) | 0–54 秒，天海来信 |
| [salt.ts](src/salt.ts) | 54–102 秒，盐地和采声 |
| [swell.ts](src/swell.ts) | 102–180 秒，试音、起潮与回信 |
| [music.py](music.py) | 6/8 拍主题、乐器、混响和音量 |
| [sounds.py](sounds.py) | 风、翅膀、鲸歌、纸张、水滴和潮声 |

镜头函数使用镜头内秒数。音乐和拟音使用全片秒数。
例如，水缸在 94 秒切入。第一滴水在 94.64 秒落下。
鲸尾在 158.24 秒拍水。结尾窗台的四滴水相隔 1.61 秒。
修改剪辑时，同步调整这些时间和 `export.ps1` 里的分段帧号。
