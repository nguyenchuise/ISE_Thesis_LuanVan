import React from 'react';
import {AbsoluteFill, Sequence, Track, useVideoConfig} from 'remotion';
import {C} from './theme';
import {Captions, type Line} from './ui';
import {voTiming} from './voTiming';
import {shortLines, ytLines} from './script';
import {S01Hook, S02Process, S03Sketch} from './scenes/Opening';
import {S04Prompt, S05Terminal, S06Placebo} from './scenes/Method';
import {S07aSwap, S07bQueue, S07cAB, S08aLesson, S08bCTA} from './scenes/Result';
import {S09Coef, S10aTitle, S10bG1, S10cDefer, S10Heatmap, S11Wait, S12Drawing} from './scenes/Deep';

// Cảnh đồ hoạ là component lập trình từ dữ liệu (data.ts), không chỉnh từng phần tử trong Studio.
// Mốc thời gian (giây) viết theo kịch bản Pha 1 v1.1, Mục F-2, rồi được dời theo voTiming.ts
// (giọng đọc thật dài/ngắn hơn kịch bản). Bảng đồng nhất thì mốc giữ nguyên.

type Map = readonly (readonly number[])[];
export const makeWarp = (m: Map) => (t: number) => {
  for (let i = 1; i < m.length; i++) {
    const [a0, b0] = m[i - 1];
    const [a1, b1] = m[i];
    if (t <= a1 || i === m.length - 1) return b0 + ((t - a0) * (b1 - b0)) / (a1 - a0);
  }
  return t;
};
export const totalFrames = (m: Map, fps: number) => Math.round(m[m.length - 1][1] * fps);
const useWarp = (m: Map, fps: number) => {
  const w = makeWarp(m);
  const f = (t: number) => Math.round(w(t) * fps);
  return {
    w,
    seq: (a: number, d: number) => ({from: f(a), durationInFrames: f(a + d) - f(a)}),
    beat: (a: number, b: number) => w(a + b) - w(a),
  };
};
const warpLines = (lines: Line[], w: (t: number) => number): Line[] =>
  lines.map((l) => ({...l, from: w(l.from), to: w(l.to)}));

export const ShortV: React.FC = () => {
  const {fps} = useVideoConfig();
  const {w, seq, beat} = useWarp(voTiming.shortLines, fps);
  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      <Track name="Cảnh">
        <Sequence name="S01 Hook" {...seq(0, 3)}>
          <S01Hook />
        </Sequence>
        <Sequence name="S02 Quy trình" {...seq(3, 7)}>
          <S02Process breachAt={beat(3, 3)} />
        </Sequence>
        <Sequence name="S03 Ý tưởng" {...seq(10, 10)}>
          <S03Sketch linkAt={beat(10, 5.2)} noDataAt={beat(10, 8.2)} />
        </Sequence>
        <Sequence name="S04 Đặt bài toán" {...seq(20, 7)}>
          <S04Prompt />
        </Sequence>
        <Sequence name="S05 Một lệnh" {...seq(27, 5)}>
          <S05Terminal />
        </Sequence>
        <Sequence name="S06 Giả dược" {...seq(32, 8)}>
          <S06Placebo placeboAt={beat(32, 4)} />
        </Sequence>
        <Sequence name="S07a Đòn bẩy" {...seq(40, 4)}>
          <S07aSwap />
        </Sequence>
        <Sequence name="S07b Hàng đợi" {...seq(44, 6)}>
          <S07bQueue metricsAt={beat(44, 2)} />
        </Sequence>
        <Sequence name="S07c A/B" {...seq(50, 2)}>
          <S07cAB />
        </Sequence>
        <Sequence name="S08a Bài học" {...seq(52, 6)}>
          <S08aLesson />
        </Sequence>
        <Sequence name="S08b CTA" {...seq(58, 2)}>
          <S08bCTA />
        </Sequence>
      </Track>
      <Sequence name="Phụ đề" from={0}>
        <Captions lines={warpLines(shortLines, w)} />
      </Sequence>
    </AbsoluteFill>
  );
};

export const YouTubeH: React.FC = () => {
  const {fps} = useVideoConfig();
  const {w, seq, beat} = useWarp(voTiming.ytLines, fps);
  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      <Track name="Cảnh">
        <Sequence name="S01 Hook" {...seq(0, 3)}>
          <S01Hook />
        </Sequence>
        <Sequence name="S02 Quy trình" {...seq(3, 9)}>
          <S02Process breachAt={beat(3, 2.5)} extraAt={beat(3, 6)} />
        </Sequence>
        <Sequence name="S03 Ý tưởng" {...seq(12, 12)}>
          <S03Sketch linkAt={beat(12, 4.2)} noDataAt={beat(12, 7)} inheritAt={beat(12, 8.6)} />
        </Sequence>
        <Sequence name="S04 Đặt bài toán" {...seq(24, 5.5)}>
          <S04Prompt />
        </Sequence>
        <Sequence name="S05 Một lệnh" {...seq(29.5, 4.5)}>
          <S05Terminal />
        </Sequence>
        <Sequence name="S09 Hệ số BT2" {...seq(34, 9)}>
          <S09Coef tagAt={beat(34, 5)} />
        </Sequence>
        <Sequence name="S06 Giả dược" {...seq(43, 7)}>
          <S06Placebo placeboAt={beat(43, 3.5)} />
        </Sequence>
        <Sequence name="S10a Bản đầu sai" {...seq(50, 5)}>
          <S10aTitle />
        </Sequence>
        <Sequence name="S10b G1" {...seq(55, 8)}>
          <S10bG1 />
        </Sequence>
        <Sequence name="S10c Hoãn ≠ từ chối" {...seq(63, 7)}>
          <S10cDefer />
        </Sequence>
        <Sequence name="S10d/e Heatmap" {...seq(70, 12)}>
          <S10Heatmap g2At={beat(70, 5)} />
        </Sequence>
        <Sequence name="S07a Đòn bẩy" {...seq(82, 4)}>
          <S07aSwap />
        </Sequence>
        <Sequence name="S07b Hàng đợi" {...seq(86, 5.5)}>
          <S07bQueue metricsAt={beat(86, 1.8)} />
        </Sequence>
        <Sequence name="S11 Thời gian chờ" {...seq(91.5, 4.5)}>
          <S11Wait />
        </Sequence>
        <Sequence name="S12 Bản vẽ + A/B" {...seq(96, 10)}>
          <S12Drawing abAt={beat(96, 5.5)} />
        </Sequence>
        <Sequence name="S08a Bài học" {...seq(106, 10)}>
          <S08aLesson dataAt={beat(106, 5)} />
        </Sequence>
        <Sequence name="S08b CTA" {...seq(116, 4)}>
          <S08bCTA />
        </Sequence>
      </Track>
      <Sequence name="Phụ đề" from={0}>
        <Captions lines={warpLines(ytLines, w)} />
      </Sequence>
    </AbsoluteFill>
  );
};
