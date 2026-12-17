import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from '../theme';
import {codePlacebo, placebo, prompt} from '../data';
import {runlog} from '../runlog';
import {Badge, Hl, Scene, Source, Tag, Title, clamp, ease, useArea} from '../ui';

// S04 — Bước 1: chẻ ba bài toán + prompt thật (chỉ phần nguyên tắc).
export const S04Prompt: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const typeStart = 1.4 * fps;
  const cps = 140 / fps; // ký tự mỗi frame
  let budget = Math.max(0, (frame - typeStart) * cps);
  const fs = a.vertical ? 24 : 28;
  return (
    <Scene>
      <Badge accent>① Đặt bài toán</Badge>
      <Title>
        Chẻ ba. Luật cho AI: <Hl>không bịa dữ liệu</Hl>
      </Title>
      <div style={{display: 'flex', flexWrap: 'wrap', gap: 16, marginTop: 30}}>
        {prompt.problems.map((p, i) => (
          <div
            key={p}
            style={{
              opacity: interpolate(frame, [6 + i * 8, 14 + i * 8], [0, 1], clamp),
              translate: `0 ${interpolate(frame, [6 + i * 8, 16 + i * 8], [20, 0], {...clamp, easing: ease})}px`,
              border: `3px solid ${C.ink}`,
              borderRadius: 16,
              padding: '14px 26px',
              fontSize: a.vertical ? 36 : 40,
              fontWeight: 800,
            }}
          >
            {p}
          </div>
        ))}
      </div>
      <div
        style={{
          marginTop: 30,
          backgroundColor: C.soft,
          borderRadius: 20,
          padding: a.vertical ? '30px 34px' : '28px 40px',
          fontFamily: F.mono,
          fontVariantLigatures: 'none',
          fontSize: fs,
          lineHeight: 1.45,
          opacity: interpolate(frame, [typeStart - 8, typeStart], [0, 1], clamp),
        }}
      >
        {prompt.lines.map((l, i) => {
          const shown = l.slice(0, Math.floor(budget));
          budget -= l.length + 4;
          const last = i === prompt.lines.length - 1;
          return (
            <div key={i} style={{minHeight: fs * 1.45, color: last ? C.accent : C.ink, fontWeight: last ? 700 : 400}}>
              {shown}
            </div>
          );
        })}
      </div>
      <Source>{prompt.source}</Source>
    </Scene>
  );
};

// S05 — Bước 2: một lệnh chạy lại toàn bộ (timelapse log thật).
export const S05Terminal: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();
  const a = useArea();
  // Tua nhanh theo số dòng (bước 10 chiếm 420 s nên không tua theo giờ thật); đồng hồ hiện giờ thật của dòng cuối.
  const n = runlog.lines.length;
  const shownN = Math.floor(interpolate(frame, [0.3 * fps, durationInFrames - 1.2 * fps], [0, n], clamp));
  const visible = runlog.lines.slice(0, shownN);
  const maxLines = a.vertical ? 12 : 12;
  const tail = visible.slice(-maxLines);
  const done = shownN >= n;
  const tNow = visible.length ? visible[visible.length - 1].t : 0;
  const clock = `${String(Math.floor(tNow / 60)).padStart(2, '0')}:${String(Math.floor(tNow % 60)).padStart(2, '0')}`;
  const fs = a.vertical ? 26 : 26;
  return (
    <Scene>
      <Badge accent>② Mô hình hoá · AI hỗ trợ viết code</Badge>
      <Title size={a.vertical ? 58 : 72}>
        1 lệnh · 15 bước · <Hl>{runlog.totalLabel}</Hl>
      </Title>
      <div
        style={{
          marginTop: 34,
          backgroundColor: C.ink,
          borderRadius: 20,
          padding: '28px 32px',
          fontFamily: F.mono,
          fontVariantLigatures: 'none',
          fontSize: fs,
          lineHeight: 1.5,
          color: '#E5E7EB',
          height: (maxLines + 1.6) * fs * 1.5 + 56,
          overflow: 'hidden',
        }}
      >
        <div style={{display: 'flex', justifyContent: 'space-between', color: C.bg, fontWeight: 700}}>
          <span>$ python run_all.py</span>
          <span style={{color: '#93C5FD'}}>⏱ {clock}</span>
        </div>
        {tail.map((l, i) => (
          <div
            key={`${l.t}-${i}`}
            style={{
              whiteSpace: 'pre',
              overflow: 'hidden',
              textOverflow: 'ellipsis',
              color: l.text.startsWith('Hoàn tất') ? '#93C5FD' : l.text.includes('xong sau') ? '#9CA3AF' : '#F9FAFB',
              fontWeight: l.text.startsWith('Hoàn tất') ? 700 : 400,
            }}
          >
            {l.text}
          </div>
        ))}
      </div>
      <div style={{display: 'flex', gap: 16, marginTop: 26, flexWrap: 'wrap', opacity: done ? 1 : 0}}>
        <Tag solid>mọi số tính lại từ dữ liệu</Tag>
        <Tag>AUC 0,78</Tag>
      </div>
      <Source>{runlog.source}</Source>
    </Scene>
  );
};

// S06 — Bước 3: giả dược.
export const S06Placebo: React.FC<{placeboAt: number}> = ({placeboAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const b = placeboAt * fps;
  const lo = 13.5;
  const hi = 15.5;
  const W = a.vertical ? a.w - 170 : 1000;
  const X = (v: number) => ((v - lo) / (hi - lo)) * W;
  const rows = placebo.rows;
  const appear = [6, 20, b];
  const color = [C.muted, C.accent, C.ink];
  const stampO = interpolate(frame, [b + 18, b + 26], [0, 1], clamp);
  const stampS = interpolate(frame, [b + 18, b + 28], [1.4, 1], {...clamp, easing: ease});
  const fs = a.vertical ? 42 : 40;
  const chart = (
    <div style={{position: 'relative', display: 'flex', flexDirection: 'column', gap: a.vertical ? 24 : 44, marginTop: a.vertical ? 28 : 50}}>
      {rows.map((r, i) => {
        const o = interpolate(frame, [appear[i], appear[i] + 10], [0, 1], clamp);
        const slide = interpolate(frame, [appear[i], appear[i] + 18], [lo, r.v], {...clamp, easing: ease});
        return (
          <div key={r.label} style={{opacity: o}}>
            <div style={{fontSize: fs, fontWeight: i === 0 ? 600 : 800, color: color[i], marginBottom: a.vertical ? 6 : 14}}>{r.label}</div>
            <div style={{position: 'relative', height: 50, width: W}}>
              <div style={{position: 'absolute', top: 23, left: 0, width: W, height: 4, backgroundColor: C.grid}} />
              <div style={{position: 'absolute', top: 23, left: 0, width: X(slide), height: 4, backgroundColor: color[i]}} />
              <div
                style={{
                  position: 'absolute',
                  left: X(slide) - 22,
                  top: 3,
                  width: 44,
                  height: 44,
                  borderRadius: 999,
                  backgroundColor: color[i],
                }}
              />
              <div style={{position: 'absolute', left: X(slide) + 34, top: -2, fontSize: fs, fontWeight: 800, color: color[i]}}>
                {slide.toFixed(2).replace('.', ',')}%
              </div>
            </div>
          </div>
        );
      })}
      <div style={{display: 'flex', justifyContent: 'space-between', width: W, fontSize: 28, color: C.muted, marginTop: -16}}>
        <span>13,5%</span>
        <span>% lợi nhuận kỳ vọng theo mô hình</span>
        <span>15,5%</span>
      </div>
    </div>
  );
  const stamp = (
    <div
      style={{
        opacity: stampO,
        scale: `${stampS}`,
        alignSelf: 'flex-start',
        marginTop: a.vertical ? 26 : 0,
        border: `5px solid ${C.ink}`,
        borderRadius: 18,
        padding: '18px 30px',
        rotate: '-2deg',
        width: a.vertical ? 'auto' : 540,
      }}
    >
      <div style={{fontSize: a.vertical ? 76 : 80, fontWeight: 800, lineHeight: 1}}>−0,18 điểm</div>
      <div style={{fontSize: 36, color: C.muted, marginTop: 8}}>KTC 95% [−0,27; −0,11] so với giả dược</div>
    </div>
  );
  return (
    <Scene>
      <Badge accent>③ Kiểm chứng</Badge>
      <div style={{position: 'relative'}}>
        <div style={{opacity: interpolate(frame, [b - 6, b], [1, 0], clamp)}}>
          <Title>
            Tăng giá theo hàng đợi: <Hl>+1,05 điểm</Hl>
          </Title>
        </div>
        <div style={{position: 'absolute', top: 0, opacity: interpolate(frame, [b, b + 6], [0, 1], clamp)}}>
          <Title>
            Nhưng <Hl>giả dược</Hl> còn nhỉnh hơn
          </Title>
        </div>
      </div>
      {a.vertical ? (
        <>
          {chart}
          {stamp}
        </>
      ) : (
        <div style={{display: 'flex', gap: 80, alignItems: 'flex-start'}}>
          <div>{chart}</div>
          <div style={{display: 'flex', flexDirection: 'column', gap: 30, marginTop: 60}}>
            {stamp}
            <div
              style={{
                opacity: interpolate(frame, [30, 40], [0, 1], clamp),
                backgroundColor: C.soft,
                borderRadius: 16,
                padding: '18px 22px',
                fontFamily: F.mono,
          fontVariantLigatures: 'none',
                fontSize: 22,
                lineHeight: 1.5,
                width: 540,
              }}
            >
              <div style={{color: C.muted}}>{codePlacebo.file.split('/').pop()}:{codePlacebo.firstLine + 3}</div>
              <div style={{whiteSpace: 'pre-wrap', wordBreak: 'break-all'}}>{codePlacebo.lines.slice(3).join('\n')}</div>
            </div>
          </div>
        </div>
      )}
      <Source>{placebo.source}</Source>
    </Scene>
  );
};
