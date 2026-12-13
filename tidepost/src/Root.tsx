import { Composition } from "remotion";
import { Film } from "./Composition";

export const RemotionRoot = () => (
  <Composition
    id="Tidepost"
    component={Film}
    width={1920}
    height={1080}
    fps={24}
    durationInFrames={4320}
  />
);
