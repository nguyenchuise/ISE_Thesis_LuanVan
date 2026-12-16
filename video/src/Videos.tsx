import React from 'react';
import {AbsoluteFill, Sequence, Track, useVideoConfig} from 'remotion';
import {C} from './theme';
import {Captions} from './ui';
import {shortLines, ytLines} from './script';
import {S01Hook, S02Process, S03Sketch} from './scenes/Opening';
import {S04Prompt, S05Terminal, S06Placebo} from './scenes/Method';
import {S07aSwap, S07bQueue, S07cAB, S08aLesson, S08bCTA} from './scenes/Result';
import {S09Coef, S10aTitle, S10bG1, S10cDefer, S10Heatmap, S11Wait, S12Drawing} from './scenes/Deep';

// Cảnh đồ hoạ là component lập trình từ dữ liệu (data.ts), không chỉnh từng phần tử trong Studio.
// Mốc thời gian (giây) khớp kịch bản Pha 1 v1.1, Mục F-2.

export const ShortV: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      <Track name="Cảnh">
        <Sequence name="S01 Hook" from={0} durationInFrames={3 * fps}>
          <S01Hook />
        </Sequence>
        <Sequence name="S02 Quy trình" from={3 * fps} durationInFrames={7 * fps}>
          <S02Process breachAt={3} />
        </Sequence>
        <Sequence name="S03 Ý tưởng" from={10 * fps} durationInFrames={10 * fps}>
          <S03Sketch linkAt={5.2} noDataAt={8.2} />
        </Sequence>
        <Sequence name="S04 Đặt bài toán" from={20 * fps} durationInFrames={7 * fps}>
          <S04Prompt />
        </Sequence>
        <Sequence name="S05 Một lệnh" from={27 * fps} durationInFrames={5 * fps}>
          <S05Terminal />
        </Sequence>
        <Sequence name="S06 Giả dược" from={32 * fps} durationInFrames={8 * fps}>
          <S06Placebo placeboAt={4} />
        </Sequence>
        <Sequence name="S07a Đòn bẩy" from={40 * fps} durationInFrames={4 * fps}>
          <S07aSwap />
        </Sequence>
        <Sequence name="S07b Hàng đợi" from={44 * fps} durationInFrames={6 * fps}>
          <S07bQueue metricsAt={2} />
        </Sequence>
        <Sequence name="S07c A/B" from={50 * fps} durationInFrames={2 * fps}>
          <S07cAB />
        </Sequence>
        <Sequence name="S08a Bài học" from={52 * fps} durationInFrames={6 * fps}>
          <S08aLesson />
        </Sequence>
        <Sequence name="S08b CTA" from={58 * fps} durationInFrames={2 * fps}>
          <S08bCTA />
        </Sequence>
      </Track>
      <Sequence name="Phụ đề" from={0}>
        <Captions lines={shortLines} />
      </Sequence>
    </AbsoluteFill>
  );
};

const s = (sec: number, fps: number) => Math.round(sec * fps);

export const YouTubeH: React.FC = () => {
  const {fps} = useVideoConfig();
  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      <Track name="Cảnh">
        <Sequence name="S01 Hook" from={0} durationInFrames={s(3, fps)}>
          <S01Hook />
        </Sequence>
        <Sequence name="S02 Quy trình" from={s(3, fps)} durationInFrames={s(9, fps)}>
          <S02Process breachAt={2.5} extraAt={6} />
        </Sequence>
        <Sequence name="S03 Ý tưởng" from={s(12, fps)} durationInFrames={s(12, fps)}>
          <S03Sketch linkAt={4.2} noDataAt={7} inheritAt={8.6} />
        </Sequence>
        <Sequence name="S04 Đặt bài toán" from={s(24, fps)} durationInFrames={s(5.5, fps)}>
          <S04Prompt />
        </Sequence>
        <Sequence name="S05 Một lệnh" from={s(29.5, fps)} durationInFrames={s(4.5, fps)}>
          <S05Terminal />
        </Sequence>
        <Sequence name="S09 Hệ số BT2" from={s(34, fps)} durationInFrames={s(9, fps)}>
          <S09Coef tagAt={5} />
        </Sequence>
        <Sequence name="S06 Giả dược" from={s(43, fps)} durationInFrames={s(7, fps)}>
          <S06Placebo placeboAt={3.5} />
        </Sequence>
        <Sequence name="S10a Bản đầu sai" from={s(50, fps)} durationInFrames={s(5, fps)}>
          <S10aTitle />
        </Sequence>
        <Sequence name="S10b G1" from={s(55, fps)} durationInFrames={s(8, fps)}>
          <S10bG1 />
        </Sequence>
        <Sequence name="S10c Hoãn ≠ từ chối" from={s(63, fps)} durationInFrames={s(7, fps)}>
          <S10cDefer />
        </Sequence>
        <Sequence name="S10d/e Heatmap" from={s(70, fps)} durationInFrames={s(12, fps)}>
          <S10Heatmap g2At={5} />
        </Sequence>
        <Sequence name="S07a Đòn bẩy" from={s(82, fps)} durationInFrames={s(4, fps)}>
          <S07aSwap />
        </Sequence>
        <Sequence name="S07b Hàng đợi" from={s(86, fps)} durationInFrames={s(5.5, fps)}>
          <S07bQueue metricsAt={1.8} />
        </Sequence>
        <Sequence name="S11 Thời gian chờ" from={s(91.5, fps)} durationInFrames={s(4.5, fps)}>
          <S11Wait />
        </Sequence>
        <Sequence name="S12 Bản vẽ + A/B" from={s(96, fps)} durationInFrames={s(10, fps)}>
          <S12Drawing abAt={5.5} />
        </Sequence>
        <Sequence name="S08a Bài học" from={s(106, fps)} durationInFrames={s(10, fps)}>
          <S08aLesson dataAt={5} />
        </Sequence>
        <Sequence name="S08b CTA" from={s(116, fps)} durationInFrames={s(4, fps)}>
          <S08bCTA />
        </Sequence>
      </Track>
      <Sequence name="Phụ đề" from={0}>
        <Captions lines={ytLines} />
      </Sequence>
    </AbsoluteFill>
  );
};
