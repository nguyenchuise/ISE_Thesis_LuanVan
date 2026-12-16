import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from '../theme';
import {ab, result} from '../data';
import {Badge, Hl, Scene, Source, Tag, clamp, ease, useArea} from '../ui';

const vn = (v: number, d = 1) => v.toFixed(d).replace('.', ',');

// S07a — Đòn bẩy: GIÁ bị gạch, THỨ TỰ hiện ra.
export const S07aSwap: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useArea();
  const strike = interpolate(frame, [12, 24], [0, 100], {...clamp, easing: ease});
  const big = a.vertical ? 150 : 150;
  return (
    <Scene>
      <Badge>Vậy đòn bẩy nằm ở đâu?</Badge>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 40}}>
        <div style={{position: 'relative', alignSelf: 'flex-start'}}>
          <div style={{fontSize: big, fontWeight: 800, color: C.muted, lineHeight: 1}}>GIÁ</div>
          <div style={{position: 'absolute', left: -10, top: '52%', height: 14, width: `calc(${strike}% + 20px)`, backgroundColor: C.ink}} />
        </div>
        <div
          style={{
            fontSize: a.vertical ? 104 : 110,
            fontWeight: 800,
            lineHeight: 1.05,
            color: C.accent,
            opacity: interpolate(frame, [28, 38], [0, 1], clamp),
            translate: `0 ${interpolate(frame, [28, 42], [40, 0], {...clamp, easing: ease})}px`,
          }}
        >
          THỨ TỰ
          <br />
          xử lý hồ sơ
        </div>
      </div>
      <Source>Slide 9, 15 · Đồ án v3.7, Mục 5.3</Source>
    </Scene>
  );
};

// S07b — Hàng đợi trước/sau (sơ đồ minh hoạ) + chỉ số mô phỏng.
// slack: còn kịp hạn nếu xử lý sớm (true) hay đằng nào cũng trễ (false).
const queue = [
  {v: 1, ok: false},
  {v: 3, ok: true},
  {v: 1, ok: true},
  {v: 2, ok: false},
  {v: 3, ok: true},
  {v: 1, ok: false},
  {v: 2, ok: true},
];
const order = [1, 4, 6, 2, 0, 3, 5]; // sau: hồ sơ còn kịp hạn, giá trị cao lên trước

export const S07bQueue: React.FC<{metricsAt: number}> = ({metricsAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const box = a.vertical ? 98 : 104;
  const gap = a.vertical ? 11 : 18;
  const re = interpolate(frame, [0.6 * fps, 1.6 * fps], [0, 1], {...clamp, easing: ease});
  const m = metricsAt * fps;
  const count = (to: number, d: number) => vn(interpolate(frame, [m + d, m + d + 20], [0, to], {...clamp, easing: ease}));
  const queueView = (
    <div style={{display: 'flex', flexDirection: 'column', gap: 18}}>
      <div style={{fontSize: a.vertical ? 40 : 38, fontWeight: 600}}>
        <span style={{color: C.muted}}>Trước:</span> đến trước làm trước
        <span style={{color: C.muted}}> → </span>
        <Hl>Sau: hồ sơ còn kịp hạn lên trước</Hl>
      </div>
      <div style={{position: 'relative', height: box, width: queue.length * (box + gap)}}>
        {queue.map((q, i) => {
          const to = order.indexOf(i);
          const x = interpolate(re, [0, 1], [i, to]) * (box + gap);
          const lift = Math.sin(re * Math.PI) * (q.ok ? -30 : 30);
          return (
            <div
              key={i}
              style={{
                position: 'absolute',
                left: x,
                top: lift,
                width: box,
                height: box,
                borderRadius: 16,
                backgroundColor: q.ok ? C.accent : C.bg,
                border: `4px solid ${q.ok ? C.accent : C.ink}`,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
                fontSize: 40,
                fontWeight: 800,
                color: q.ok ? C.bg : C.ink,
              }}
            >
              {'$'.repeat(q.v)}
            </div>
          );
        })}
      </div>
      <div style={{fontSize: 28, color: C.muted}}>Sơ đồ minh hoạ · ô xanh: còn kịp hạn nếu làm sớm</div>
    </div>
  );
  const metric = (label: string, value: React.ReactNode, sub: string, d: number) => (
    <div style={{opacity: interpolate(frame, [m + d, m + d + 10], [0, 1], clamp)}}>
      <div style={{fontSize: a.vertical ? 38 : 36, color: C.muted, fontWeight: 600}}>{label}</div>
      <div style={{fontSize: a.vertical ? 84 : 80, fontWeight: 800, lineHeight: 1.1}}>{value}</div>
      <div style={{fontSize: 30, color: C.muted}}>{sub}</div>
    </div>
  );
  return (
    <Scene>
      <div style={{alignSelf: 'flex-start'}}>
        <Tag solid>MÔ PHỎNG · dương ở 200/200 lần lặp</Tag>
      </div>
      <div style={{marginTop: 40}}>{queueView}</div>
      <div style={{display: 'flex', flexDirection: a.vertical ? 'column' : 'row', gap: a.vertical ? 40 : 120, marginTop: a.vertical ? 60 : 50}}>
        {metric(
          'Lợi nhuận so với giả dược',
          <>
            +{count(result.vsPlacebo[0], 0)} → <Hl>+{count(result.vsPlacebo[1], 6)}</Hl> điểm
          </>,
          `KTC 95% [${vn(result.ci[0][0], 2)}; ${vn(result.ci[0][1], 2)}] · [${vn(result.ci[1][0], 2)}; ${vn(result.ci[1][1], 2)}]`,
          0,
        )}
        {metric(
          'Tỷ lệ trễ hạn (chỉ số, hiện trạng = 100)',
          <>
            100 → {Math.round(result.breachIndex[1])} → <Hl>{Math.round(result.breachIndex[2])}</Hl>
          </>,
          'Kịch bản C1 thận trọng · C2',
          10,
        )}
      </div>
      <Source>{result.source}</Source>
    </Scene>
  );
};

// S07c — Trạng thái A/B.
export const S07cAB: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useArea();
  return (
    <Scene>
      <Badge>Thử nghiệm A/B {ab.arms} nhánh</Badge>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 30}}>
        <div style={{fontSize: a.vertical ? 96 : 100, fontWeight: 800, lineHeight: 1.1}}>Đã thiết kế ✓</div>
        <div
          style={{
            fontSize: a.vertical ? 96 : 100,
            fontWeight: 800,
            lineHeight: 1.1,
            color: C.accent,
            opacity: interpolate(frame, [12, 20], [0, 1], clamp),
          }}
        >
          Chưa chạy thật
        </div>
      </div>
      <Source>{ab.source}</Source>
    </Scene>
  );
};

// S08a — Bài học.
export const S08aLesson: React.FC<{dataAt?: number}> = ({dataAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const row = (who: string, what: React.ReactNode, at: number, hot?: boolean) => (
    <div
      style={{
        opacity: interpolate(frame, [at, at + 10], [0, 1], clamp),
        translate: `0 ${interpolate(frame, [at, at + 14], [30, 0], {...clamp, easing: ease})}px`,
        display: 'flex',
        flexDirection: a.vertical ? 'column' : 'row',
        gap: a.vertical ? 8 : 40,
        alignItems: a.vertical ? 'flex-start' : 'baseline',
      }}
    >
      <div style={{fontSize: a.vertical ? 46 : 46, fontWeight: 800, color: hot ? C.accent : C.muted, width: a.vertical ? 'auto' : 240}}>{who}</div>
      <div style={{fontSize: a.vertical ? 68 : 64, fontWeight: 800, lineHeight: 1.15, color: C.ink}}>{what}</div>
    </div>
  );
  return (
    <Scene>
      <Badge>Bài học</Badge>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: a.vertical ? 70 : 60}}>
        {row('AI', 'viết code nhanh', 4)}
        {row(
          'Người',
          <>
            thấy lúc ra giá, hồ sơ <Hl>đã nằm trong hàng đợi</Hl>
          </>,
          1.6 * fps,
          true,
        )}
        {dataAt !== undefined ? (
          <div style={{opacity: interpolate(frame, [dataAt * fps, dataAt * fps + 10], [0, 1], clamp), fontSize: 44, color: C.muted, lineHeight: 1.3}}>
            Mô hình chỉ thấy những gì có trong dữ liệu. Chuyện hồ sơ bị hoãn vẫn phải làm thì không cột nào ghi.
          </div>
        ) : null}
      </div>
      <Source>Slide 9 · Đồ án v3.7, Mục 5.2, Lời cam đoan (khai báo dùng AI)</Source>
    </Scene>
  );
};

// S08b — CTA: hộp bình luận trung tính, không logo nền tảng.
export const S08bCTA: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useArea();
  const word = 'MODEL';
  const typed = word.slice(0, Math.floor(interpolate(frame, [8, 26], [0, word.length], clamp)));
  return (
    <Scene>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 36}}>
        <div style={{fontSize: a.vertical ? 64 : 64, fontWeight: 800, lineHeight: 1.15}}>
          Bình luận <Hl>MODEL</Hl>
          <br />
          để xem cách đặt bài toán
        </div>
        <div
          style={{
            display: 'flex',
            alignItems: 'center',
            gap: 20,
            border: `3px solid ${C.grid}`,
            borderRadius: 999,
            padding: '22px 34px',
            fontSize: 48,
            fontFamily: F.sans,
            width: a.vertical ? '100%' : 900,
          }}
        >
          <div style={{width: 56, height: 56, borderRadius: 999, backgroundColor: C.soft}} />
          <span style={{fontWeight: 800}}>{typed}</span>
          <span style={{width: 4, height: 52, backgroundColor: C.accent, opacity: frame % 20 < 10 ? 1 : 0}} />
        </div>
      </div>
    </Scene>
  );
};
