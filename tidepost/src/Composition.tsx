import { useLayoutEffect, useRef } from "react";
import {
  AbsoluteFill,
  Interactive,
  Sequence,
  Track,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Audio } from "@remotion/media";
import {
  trial,
  lullaby,
  lantern,
  answer,
  flotilla,
  tide,
  ear,
  returnStroke,
  descent,
  reply,
  coda,
} from "./swell";
import { salt, listen, rustle, reedBoat, laundry, cistern } from "./salt";
import { begin, print, ramp, serif, brush } from "./ink";
import { opening, town, counter, climb, visitor, delivery, note } from "./post";

function Drawing({ paint }: { paint: (seconds: number) => void }) {
  const ref = useRef<HTMLCanvasElement>(null);
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  useLayoutEffect(() => {
    const ctx = ref.current!.getContext("2d", { alpha: false })!;
    ctx.save();
    begin(ctx);
    paint(frame / fps);
    print();
    ctx.restore();
  }, [frame, fps, paint]);
  return <canvas width={width} height={height} ref={ref} />;
}

function Story({ children }: { children: React.ReactNode }) {
  const t = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();
  const progress =
    ramp(t, 0, fps * 0.48) * ramp(t, durationInFrames, durationInFrames - fps * 0.52);
  return (
    <AbsoluteFill
      style={{
        background: "linear-gradient(transparent 70%, #09132891 88%, #091328bf)",
        opacity: progress,
        alignItems: "center",
        justifyContent: "flex-end",
        paddingBottom: 95,
        color: "#fff5d6",
        fontFamily: serif,
        fontSize: 54,
        fontWeight: 600,
        letterSpacing: 4,
        textShadow: "0 3px 12px #00112d,0 1px 4px #00112d",
      }}
    >
      {children}
    </AbsoluteFill>
  );
}

function Title() {
  const { fps } = useVideoConfig();
  const t = useCurrentFrame() / fps;
  const p = ramp(t, 0, 1.6) * ramp(t, 7.5, 6.6);
  return (
    <AbsoluteFill
      style={{
        opacity: p,
        background: "radial-gradient(ellipse 58% 47% at 31% 39%, #231c3d98, transparent)",
        color: "#fff1bf",
        textShadow: "0 3px 2px #832d20, 0 7px 28px #29102b88",
        translate: "0 " + 22 * (1 - p) + "px",
      }}
    >
      <Interactive.Div
        name="片名"
        style={{
          position: "absolute",
          left: 170,
          top: 270,
          fontFamily: brush,
          fontSize: 198,
          fontWeight: 600,
          letterSpacing: 15,
        }}
      >
        听潮邮局
      </Interactive.Div>
      <Interactive.Div
        name="副题"
        style={{
          position: "absolute",
          left: 260,
          top: 556,
          fontFamily: serif,
          fontSize: 32,
          fontWeight: 600,
          letterSpacing: 11,
        }}
      >
        THE TIDE POST OFFICE
      </Interactive.Div>
      <Interactive.Div
        name="邮印"
        style={{
          position: "absolute",
          top: 298,
          left: 1040,
          fontFamily: brush,
          fontSize: 36,
          fontWeight: 700,
          border: "3px solid #ffd998",
          padding: "10px 5px",
          lineHeight: 1.04,
          color: "#fffac7",
          backgroundColor: "#b93423",
          writingMode: "vertical-rl",
          borderRadius: 9,
          rotate: "6deg",
        }}
      >
        天海
      </Interactive.Div>
    </AbsoluteFill>
  );
}

export const Film = () => {
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ backgroundColor: "#0c1932" }}>
      <Audio name="配乐与拟音" src={staticFile("tidepost.m4a")} />
      <Track name="画面">
        <Sequence name="天海" durationInFrames={8 * fps}>
          <Drawing paint={opening} />
        </Sequence>
        <Sequence name="听潮镇" from={8 * fps} durationInFrames={9 * fps}>
          <Drawing paint={town} />
        </Sequence>
        <Sequence name="折一声铃" from={17 * fps} durationInFrames={8 * fps}>
          <Drawing paint={counter} />
        </Sequence>
        <Sequence name="升空" from={25 * fps} durationInFrames={8 * fps}>
          <Drawing paint={climb} />
        </Sequence>
        <Sequence name="来客" from={33 * fps} durationInFrames={7 * fps}>
          <Drawing paint={visitor} />
        </Sequence>
        <Sequence name="蓝船" from={40 * fps} durationInFrames={6 * fps}>
          <Drawing paint={delivery} />
        </Sequence>
        <Sequence name="玛琳的信" from={46 * fps} durationInFrames={8 * fps}>
          <Drawing paint={note} />
        </Sequence>
        <Sequence name="盐原" from={54 * fps} durationInFrames={9 * fps}>
          <Drawing paint={salt} />
        </Sequence>
        <Sequence name="空海螺" from={63 * fps} durationInFrames={8 * fps}>
          <Drawing paint={listen} />
        </Sequence>
        <Sequence name="风" from={71 * fps} durationInFrames={7 * fps}>
          <Drawing paint={rustle} />
        </Sequence>
        <Sequence name="芦苇" from={78 * fps} durationInFrames={7 * fps}>
          <Drawing paint={reedBoat} />
        </Sequence>
        <Sequence name="晾衣绳" from={85 * fps} durationInFrames={9 * fps}>
          <Drawing paint={laundry} />
        </Sequence>
        <Sequence name="水缸" from={94 * fps} durationInFrames={8 * fps}>
          <Drawing paint={cistern} />
        </Sequence>
        <Sequence name="试音" from={102 * fps} durationInFrames={8 * fps}>
          <Drawing paint={trial} />
        </Sequence>
        <Sequence name="摇篮曲" from={110 * fps} durationInFrames={6 * fps}>
          <Drawing paint={lullaby} />
        </Sequence>
        <Sequence name="灯塔" from={116 * fps} durationInFrames={6 * fps}>
          <Drawing paint={lantern} />
        </Sequence>
        <Sequence name="应答" from={122 * fps} durationInFrames={8 * fps}>
          <Drawing paint={answer} />
        </Sequence>
        <Sequence name="纸船的潮汐" from={130 * fps} durationInFrames={9 * fps}>
          <Drawing paint={flotilla} />
        </Sequence>
        <Sequence name="拍岸" from={139 * fps} durationInFrames={8 * fps}>
          <Drawing paint={tide} />
        </Sequence>
        <Sequence name="听潮" from={147 * fps} durationInFrames={7 * fps}>
          <Drawing paint={ear} />
        </Sequence>
        <Sequence name="摆尾" from={154 * fps} durationInFrames={7 * fps}>
          <Drawing paint={returnStroke} />
        </Sequence>
        <Sequence name="第一滴" from={161 * fps} durationInFrames={6 * fps}>
          <Drawing paint={descent} />
        </Sequence>
        <Sequence name="回信" from={167 * fps} durationInFrames={6 * fps}>
          <Drawing paint={reply} />
        </Sequence>
        <Sequence name="窗台" from={173 * fps} durationInFrames={7 * fps}>
          <Drawing paint={coda} />
        </Sequence>
      </Track>
      <Track name="故事">
        <Sequence name="百年" from={1 * fps} durationInFrames={6.5 * fps}>
          <Story>
            <Interactive.Div>大海搬到天上，已经整整一百年了。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="片名" from={8.5 * fps} durationInFrames={7.5 * fps}>
          <Title />
        </Sequence>
        <Sequence name="邮资" from={17.5 * fps} durationInFrames={7 * fps}>
          <Story>
            <Interactive.Div>在听潮镇，寄一段声音，只要一张纸。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="邮差" from={25.5 * fps} durationInFrames={6.5 * fps}>
          <Story>
            <Interactive.Div>每天傍晚，邮差小皮带着纸船去追风。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="来信" from={35 * fps} durationInFrames={5 * fps}>
          <Story>
            <Interactive.Div>今天，星鲸玛琳也有一封信。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="收件人" from={40.5 * fps} durationInFrames={4.5 * fps}>
          <Story>
            <Interactive.Div>寄给小皮。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="老码头" from={55 * fps} durationInFrames={6.5 * fps}>
          <Story>
            <Interactive.Div>小皮飞到老码头。海船还在，岸也还在。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="风声" from={64 * fps} durationInFrames={6 * fps}>
          <Story>
            <Interactive.Div>可最后一枚海螺里，只有风。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="发现" from={72 * fps} durationInFrames={4.5 * fps}>
          <Story>
            <Interactive.Div>风又吹过了芦苇。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="沙沙" from={78.5 * fps} durationInFrames={5.5 * fps}>
          <Story>
            <Interactive.Div>沙——这声音，有一点像。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="白浪" from={86 * fps} durationInFrames={6.5 * fps}>
          <Story>
            <Interactive.Div>晾衣绳上的床单，借给他一朵白浪。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="水泡" from={94.5 * fps} durationInFrames={6.5 * fps}>
          <Story>
            <Interactive.Div>檐下的水缸，借给他一串水泡。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="合奏" from={105.5 * fps} durationInFrames={4.25 * fps}>
          <Story>
            <Interactive.Div>三只船一起响，倒像间洗衣房。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="旧歌" from={110.25 * fps} durationInFrames={5.5 * fps}>
          <Story>
            <Interactive.Div>妈妈唱过，「浪呀，跑过来，再退回去。」</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="拍子" from={116.25 * fps} durationInFrames={5.25 * fps}>
          <Story>
            <Interactive.Div>小皮借来灯塔，给浪打拍子。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="全镇" from={122.5 * fps} durationInFrames={6 * fps}>
          <Story>
            <Interactive.Div>灯光扫过谁的窗，谁就放出一只船。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="呼吸" from={131 * fps} durationInFrames={5.25 * fps}>
          <Story>
            <Interactive.Div>一来，一去。小镇慢慢学会了呼吸。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="潮声" from={140.25 * fps} durationInFrames={5.75 * fps}>
          <Story>
            <Interactive.Div>没有一滴水，潮却涨起来了。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="鲸语" from={147.5 * fps} durationInFrames={6 * fps}>
          <Story>
            <Interactive.Div>「就是这个声音。」玛琳闭上了眼睛。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="屋檐" from={167 * fps} durationInFrames={5.75 * fps}>
          <Story>
            <Interactive.Div>那一夜，每一片屋瓦都收到了回信。</Interactive.Div>
          </Story>
        </Sequence>
        <Sequence name="收尾" from={173.5 * fps} durationInFrames={4.75 * fps}>
          <Story>
            <Interactive.Div>海螺里，也有了小小的潮声。</Interactive.Div>
          </Story>
        </Sequence>
      </Track>
    </AbsoluteFill>
  );
};
