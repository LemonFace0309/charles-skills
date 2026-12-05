import {BPM, CUTS, FPS, Ferry} from './Ferry';

export const film = {
  id: 'Ferry',
  component: Ferry,
  fps: FPS,
  width: 1920,
  height: 1080,
  durationInFrames: CUTS.out,
  defaultProps: {bpm: BPM},
};
