import React from 'react';
import {
  AbsoluteFill,
  Easing,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import {C, F} from './theme';

export const clamp = {
  extrapolateLeft: 'clamp',
  extrapolateRight: 'clamp',
} as const;

export const ease = Easing.bezier(0.16, 1, 0.3, 1);

// Vùng nội dung an toàn. 9:16 theo vùng UI TikTok của ffmpeg-skill (look.py --safe tiktok): x 64–896, y 240–1500; chừa một dải phụ đề.
export const useArea = () => {
  const {width, height} = useVideoConfig();
  const vertical = height > width;
  if (vertical) {
    return {vertical, x: 84, y: 256, w: 800, h: 1010, capY: 1290, capH: 180};
  }
  return {vertical, x: 120, y: 80, w: width - 240, h: 780, capY: 900, capH: 130};
};

// Khung cảnh: nền trắng, hiện dần 8 frame đầu.
export const Scene: React.FC<{children: React.ReactNode}> = ({children}) => {
  const frame = useCurrentFrame();
  const a = useArea();
  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      <div
        style={{
          position: 'absolute',
          left: a.x,
          top: a.y,
          width: a.w,
          height: a.h,
          display: 'flex',
          flexDirection: 'column',
          fontFamily: F.sans,
          color: C.ink,
          opacity: interpolate(frame, [0, 8], [0, 1], clamp),
          translate: `0 ${interpolate(frame, [0, 10], [24, 0], {...clamp, easing: ease})}px`,
        }}
      >
        {children}
      </div>
    </AbsoluteFill>
  );
};

export const Badge: React.FC<{children: React.ReactNode; accent?: boolean}> = ({
  children,
  accent,
}) => (
  <div
    style={{
      alignSelf: 'flex-start',
      fontFamily: F.sans,
      fontWeight: 800,
      fontSize: 34,
      letterSpacing: 2,
      color: accent ? C.accent : C.muted,
      textTransform: 'uppercase',
    }}
  >
    {children}
  </div>
);

export const Title: React.FC<{children: React.ReactNode; size?: number}> = ({
  children,
  size,
}) => {
  const a = useArea();
  return (
    <div
      style={{
        fontFamily: F.sans,
        fontWeight: 800,
        fontSize: size ?? (a.vertical ? 76 : 72),
        lineHeight: 1.12,
        color: C.ink,
        marginTop: 12,
      }}
    >
      {children}
    </div>
  );
};

export const Hl: React.FC<{children: React.ReactNode}> = ({children}) => (
  <span style={{color: C.accent}}>{children}</span>
);

// Chú thích nguồn nhỏ ở đáy vùng nội dung.
export const Source: React.FC<{children: React.ReactNode}> = ({children}) => (
  <div
    style={{
      marginTop: 'auto',
      fontFamily: F.sans,
      fontSize: 26,
      color: C.muted,
      lineHeight: 1.3,
    }}
  >
    {children}
  </div>
);

export const Tag: React.FC<{children: React.ReactNode; solid?: boolean}> = ({
  children,
  solid,
}) => (
  <div
    style={{
      display: 'inline-block',
      padding: '10px 22px',
      borderRadius: 999,
      fontFamily: F.sans,
      fontWeight: 800,
      fontSize: 30,
      letterSpacing: 1.5,
      color: solid ? C.bg : C.ink,
      backgroundColor: solid ? C.ink : C.soft,
    }}
  >
    {children}
  </div>
);

// Phụ đề: tách câu voiceover thành cụm ngắn, chia thời gian theo độ dài ký tự.
export type Line = {from: number; to: number; text: string};

const chunk = (text: string, maxWords: number): string[] => {
  const parts = text.split(/(?<=[.,:?])\s+/);
  const out: string[] = [];
  for (const p of parts) {
    const words = p.split(/\s+/);
    for (let i = 0; i < words.length; i += maxWords) {
      out.push(words.slice(i, i + maxWords).join(' '));
    }
  }
  // gộp cụm quá ngắn vào cụm trước
  const merged: string[] = [];
  for (const c of out) {
    const last = merged[merged.length - 1];
    if (last && c.split(/\s+/).length <= 2 && last.split(/\s+/).length + c.split(/\s+/).length <= maxWords + 2) {
      merged[merged.length - 1] = `${last} ${c}`;
    } else {
      merged.push(c);
    }
  }
  return merged;
};

export const Captions: React.FC<{lines: Line[]}> = ({lines}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const t = frame / fps;
  const line = lines.find((l) => t >= l.from && t < l.to);
  if (!line) return null;
  const chunks = chunk(line.text, a.vertical ? 7 : 10);
  const total = chunks.reduce((s, c) => s + c.length, 0);
  let acc = line.from;
  let current = chunks[0];
  for (const c of chunks) {
    const d = ((line.to - line.from) * c.length) / total;
    if (t >= acc && t < acc + d) current = c;
    acc += d;
  }
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div
        style={{
          position: 'absolute',
          left: a.x,
          width: a.w,
          top: a.capY,
          height: a.capH,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          textAlign: 'center',
          fontFamily: F.sans,
          fontWeight: 600,
          fontSize: a.vertical ? 46 : 44,
          lineHeight: 1.25,
          color: C.ink,
        }}
      >
        {current}
      </div>
    </AbsoluteFill>
  );
};
