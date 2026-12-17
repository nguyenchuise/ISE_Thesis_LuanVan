import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from './theme';
import {clamp, ease} from './ui';

// Intro cá nhân dùng lại cho mọi video: ảnh nhân vật (PNG nền trắng hoặc trong suốt) + tag, tên, tagline.
// 16:9: nhân vật lệch trái, chữ căn trái ở khoảng trắng bên phải.
// 9:16: nhân vật ở nửa dưới, chữ căn giữa ở 1/3 phía trên, trong vùng an toàn TikTok (x 64–896, y ≥ 256).
export type PersonalIntroProps = {
  src: string; // đường dẫn trong public/, ví dụ 'intro/character.png'
  tag: string;
  nameLead: string;
  nameAccent: string;
  tagline: string;
};

export const introDefaults: PersonalIntroProps = {
  src: 'intro/character.png',
  tag: 'Systems Engineering × AI',
  nameLead: 'Chu Thái',
  nameAccent: 'Nguyên',
  tagline: 'Từ bài toán quy trình đến mô hình kiểm chứng',
};

export const PersonalIntro: React.FC<PersonalIntroProps> = ({src, tag, nameLead, nameAccent, tagline}) => {
  const frame = useCurrentFrame();
  const {fps, width, height, durationInFrames} = useVideoConfig();
  const vertical = height > width;
  // Nhịp theo thời lượng: bản dọc ngắn (~2 s) nên mọi mốc co lại.
  const k = vertical ? 0.62 : 1;
  const at = (f: number) => Math.round(f * k);

  // Nhân vật: hiện dần + zoom chậm 1.00 → 1.05 suốt intro.
  const zoom = 1 + 0.05 * spring({frame, fps, durationInFrames, config: {damping: 200}});
  const imgIn = interpolate(frame, [0, at(10)], [0, 1], {...clamp, easing: ease});

  const slide = (start: number) => {
    const p = interpolate(frame, [at(start), at(start + 14)], [0, 1], {...clamp, easing: ease});
    return {opacity: p, transform: vertical ? `translateY(${(1 - p) * 28}px)` : `translateX(${(1 - p) * 48}px)`};
  };
  const line = interpolate(frame, [at(14), at(34)], [0, 1], {...clamp, easing: ease});

  const S = vertical
    ? {tag: 28, name: 92, tagline: 34, lineW: 340, gap: 22}
    : {tag: 28, name: 112, tagline: 38, lineW: 460, gap: 24};

  const text = (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: vertical ? 'center' : 'flex-start', textAlign: vertical ? 'center' : 'left', gap: S.gap, fontFamily: F.sans}}>
      <div style={{...slide(4), color: C.muted, fontSize: S.tag, fontWeight: 600, letterSpacing: '0.14em', textTransform: 'uppercase'}}>{tag}</div>
      <div style={{...slide(8), color: C.ink, fontSize: S.name, fontWeight: 800, lineHeight: 1.04, letterSpacing: '-0.02em'}}>
        {nameLead} <span style={{color: C.accent}}>{nameAccent}</span>
      </div>
      <div style={{width: S.lineW * line, height: 6, borderRadius: 3, background: C.accent}} />
      <div style={{...slide(18), color: C.ink, fontSize: S.tagline, fontWeight: 400, lineHeight: 1.3, maxWidth: vertical ? 760 : 700, textWrap: 'balance'} as React.CSSProperties}>{tagline}</div>
    </div>
  );

  const img = (
    <Img
      src={staticFile(src)}
      style={{
        position: 'absolute',
        bottom: 0,
        ...(vertical ? {left: '50%', height: 1040, transform: `translateX(-50%) scale(${zoom})`} : {left: 110, height: 1020, transform: `scale(${zoom})`}),
        transformOrigin: 'bottom center',
        opacity: imgIn,
      }}
    />
  );

  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      {img}
      <div
        style={
          vertical
            ? {position: 'absolute', left: 84, right: 184, top: 300, display: 'flex', justifyContent: 'center'}
            : {position: 'absolute', left: 1000, right: 100, top: 0, bottom: 0, display: 'flex', alignItems: 'center'}
        }
      >
        {text}
      </div>
    </AbsoluteFill>
  );
};
