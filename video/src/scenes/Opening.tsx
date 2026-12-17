import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from '../theme';
import {hook, process as proc} from '../data';
import {Badge, Hl, Scene, Source, Tag, Title, clamp, ease, useArea} from '../ui';

// S01 — Hook: giá báo nằm phẳng, tỷ lệ thắng rơi (chỉ số).
export const S01Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const a = useArea();
  const W = a.w;
  const H = a.vertical ? 640 : 470;
  const padL = a.vertical ? 20 : 40;
  const padR = a.vertical ? 250 : 380;
  const top = 40;
  const bottom = 80;
  const yMin = 60;
  const yMax = 105;
  const x = (i: number) => padL + (i * (W - padL - padR)) / 2;
  const y = (v: number) => top + ((yMax - v) * (H - top - bottom)) / (yMax - yMin);
  const draw = interpolate(frame, [6, 50], [0, 1], {...clamp, easing: ease});
  const path = (vals: number[]) => vals.map((v, i) => `${i ? 'L' : 'M'}${x(i)},${y(v)}`).join(' ');
  const len = W * 1.2;
  const labelO = interpolate(frame, [44, 56], [0, 1], clamp);
  const fs = a.vertical ? 36 : 38;
  return (
    <Scene>
      <Badge>Chỉ số · tầng ít đối thủ = 100</Badge>
      <Title size={a.vertical ? 66 : 72}>
        Ít hay nhiều đối thủ,
        <br />
        giá báo <Hl>gần như y hệt</Hl>
      </Title>
      <svg width={W} height={H} style={{marginTop: a.vertical ? 50 : 30}}>
        {[100, 80, 60].map((v) => (
          <g key={v}>
            <line x1={padL} x2={W - padR + 20} y1={y(v)} y2={y(v)} stroke={C.grid} strokeWidth={2} />
          </g>
        ))}
        {hook.tiers.map((t, i) => (
          <text key={t} x={x(i)} y={H - 20} textAnchor="middle" fontFamily={F.sans} fontSize={fs} fill={C.muted}>
            {t}
          </text>
        ))}
        <path d={path(hook.winIndex)} fill="none" stroke={C.ink} strokeWidth={7} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - draw)} />
        <path d={path(hook.markupIndex)} fill="none" stroke={C.accent} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={len} strokeDashoffset={len * (1 - draw)} />
        {[0, 1, 2].map((i) => (
          <g key={i} opacity={interpolate(frame, [6 + i * 18, 14 + i * 18], [0, 1], clamp)}>
            <circle cx={x(i)} cy={y(hook.markupIndex[i])} r={11} fill={C.accent} />
            <circle cx={x(i)} cy={y(hook.winIndex[i])} r={10} fill={C.ink} />
          </g>
        ))}
        <g opacity={labelO} fontFamily={F.sans}>
          <text x={x(2) + 30} y={y(hook.markupIndex[2]) - 8} fontSize={fs} fontWeight={800} fill={C.accent}>
            Giá báo
          </text>
          <text x={x(2) + 30} y={y(hook.markupIndex[2]) + 40} fontSize={fs} fill={C.accent}>
            99,7
          </text>
          <text x={x(2) + 30} y={y(hook.winIndex[2]) - 8} fontSize={fs} fontWeight={800} fill={C.ink}>
            Tỷ lệ thắng
          </text>
          <text x={x(2) + 30} y={y(hook.winIndex[2]) + 40} fontSize={fs} fill={C.ink}>
            70,5
          </text>
        </g>
      </svg>
      <div style={{fontFamily: F.sans, fontSize: 32, color: C.muted, marginTop: 4}}>Số đối thủ cạnh tranh</div>
      <Source>{hook.source}</Source>
    </Scene>
  );
};

// S02 — Bốn khâu, trung vị ngày; nhịp 2: 4/10 trễ hạn.
export const S02Process: React.FC<{breachAt: number; extraAt?: number}> = ({breachAt, extraAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const maxD = 2.1;
  const barMax = a.vertical ? 320 : 640;
  const labelW = a.vertical ? 320 : 380;
  const b = breachAt * fps;
  const dots = (
    <div style={{display: 'flex', flexDirection: 'column', gap: 24}}>
      <div style={{display: 'flex', gap: a.vertical ? 16 : 22, flexWrap: 'wrap'}}>
        {Array.from({length: 10}).map((_, i) => {
          const o = interpolate(frame, [b + i * 2, b + i * 2 + 6], [0, 1], clamp);
          const late = i < 4;
          return (
            <div
              key={i}
              style={{
                width: a.vertical ? 60 : 62,
                height: a.vertical ? 60 : 62,
                borderRadius: 999,
                backgroundColor: late ? C.accent : C.grid,
                opacity: o,
                scale: `${interpolate(frame, [b + i * 2, b + i * 2 + 8], [0.4, 1], {...clamp, easing: ease})}`,
              }}
            />
          );
        })}
      </div>
      <div style={{opacity: interpolate(frame, [b + 16, b + 26], [0, 1], clamp), fontSize: a.vertical ? 50 : 48, fontWeight: 800, lineHeight: 1.2}}>
        <Hl>{proc.breachLabel}</Hl> hồ sơ trễ hạn {proc.slaDays} ngày
      </div>
      {extraAt !== undefined ? (
        <div style={{opacity: interpolate(frame, [extraAt * fps, extraAt * fps + 10], [0, 1], clamp)}}>
          <Tag>hàng chục quyết định giá mỗi ngày</Tag>
        </div>
      ) : null}
    </div>
  );
  const bars = (
    <div style={{display: 'flex', flexDirection: 'column', gap: a.vertical ? 26 : 22}}>
      {proc.stages.map((s, i) => {
        const g = interpolate(frame, [8 + i * 8, 30 + i * 8], [0, 1], {...clamp, easing: ease});
        const hot = s.name === 'Pricing';
        return (
          <React.Fragment key={s.name}>
            {s.name === 'Pricing' ? (
              <div style={{fontSize: 30, color: C.muted, marginLeft: 8, marginTop: -10, marginBottom: -10}}>
                ⇅ Supply Chain và Pricing có thể đổi chỗ
              </div>
            ) : null}
            <div style={{display: 'flex', alignItems: 'center'}}>
              <div style={{width: labelW}}>
                <div style={{fontSize: a.vertical ? 46 : 44, fontWeight: 800, color: hot ? C.accent : C.ink}}>{s.name}</div>
                <div style={{fontSize: 30, color: C.muted}}>{s.sub}</div>
              </div>
              <div style={{height: 54, width: (barMax * s.days * g) / maxD, backgroundColor: hot ? C.accent : C.ink, borderRadius: 8, opacity: hot ? 1 : 0.85}} />
              <div style={{marginLeft: 18, whiteSpace: 'nowrap', fontSize: a.vertical ? 44 : 42, fontWeight: 800, color: hot ? C.accent : C.ink, opacity: g}}>
                {s.days.toLocaleString('vi-VN')} ng
              </div>
            </div>
          </React.Fragment>
        );
      })}
    </div>
  );
  return (
    <Scene>
      <Badge>Doanh nghiệp phân phối công nghiệp B2B</Badge>
      <Title>
        Mỗi báo giá đi qua <Hl>4 khâu</Hl>
      </Title>
      {a.vertical ? (
        <div style={{display: 'flex', flexDirection: 'column', gap: 50, marginTop: 44}}>
          {bars}
          {dots}
        </div>
      ) : (
        <div style={{display: 'flex', gap: 100, marginTop: 60, alignItems: 'flex-start'}}>
          <div style={{flex: '0 0 auto'}}>{bars}</div>
          <div style={{flex: 1, marginTop: 20}}>{dots}</div>
        </div>
      )}
      <Source>{proc.source}</Source>
    </Scene>
  );
};

// S03 — Ý tưởng một dòng, nét tay. Đây là minh hoạ dựng lại, không phải ảnh sổ tay thật.
const Hand: React.FC<{at: number; children: React.ReactNode; size?: number; color?: string; dur?: number}> = ({at, children, size, color, dur}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = interpolate(frame, [at * fps, at * fps + (dur ?? 1) * fps], [0, 100], clamp);
  return (
    <div
      style={{
        fontFamily: F.hand,
        fontSize: size ?? 72,
        color: color ?? C.ink,
        lineHeight: 1.2,
        clipPath: `inset(-20px ${100 - p}% -20px -20px)`,
      }}
    >
      {children}
    </div>
  );
};

export const S03Sketch: React.FC<{linkAt: number; noDataAt: number; inheritAt?: number}> = ({linkAt, noDataAt, inheritAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const a = useArea();
  const circ = interpolate(frame, [linkAt * fps, linkAt * fps + 0.8 * fps], [1, 0], {...clamp, easing: ease});
  const big = a.vertical ? 64 : 72;
  return (
    <Scene>
      <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
        <Badge>Ý tưởng ban đầu</Badge>
        <Tag>minh hoạ dựng lại</Tag>
      </div>
      <div
        style={{
          marginTop: 40,
          flex: a.vertical ? '0 0 auto' : 1,
          borderRadius: 24,
          backgroundColor: C.soft,
          padding: a.vertical ? '50px 50px' : '40px 60px',
          display: 'flex',
          flexDirection: 'column',
          gap: a.vertical ? 34 : 22,
          backgroundImage: `repeating-linear-gradient(0deg, transparent 0 79px, ${C.grid} 79px 81px)`,
        }}
      >
        <Hand at={0.2} size={big}>
          chậm → mất đơn?
        </Hand>
        <Hand at={1.6} size={big}>
          giá ≠ nhìn đối thủ?
        </Hand>
        <div style={{position: 'relative', alignSelf: 'flex-start', marginTop: 10}}>
          <Hand at={linkAt} size={big} color={C.accent} dur={0.8}>
            cùng một người: Pricing
          </Hand>
          <svg width={a.vertical ? 720 : 900} height={160} style={{position: 'absolute', left: -30, top: a.vertical ? -36 : -30, overflow: 'visible'}}>
            <ellipse cx={a.vertical ? 360 : 440} cy={80} rx={a.vertical ? 380 : 450} ry={a.vertical ? 68 : 78} fill="none" stroke={C.accent} strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={circ} transform="rotate(-2 400 80)" />
          </svg>
        </div>
        <Hand at={noDataAt} size={a.vertical ? 56 : 52} color={C.muted}>
          (lúc đó chưa có con số nào)
        </Hand>
        {inheritAt !== undefined ? (
          <Hand at={inheritAt} size={52} color={C.ink}>
            kế thừa nghiên cứu trước → lần này: kiểm định
          </Hand>
        ) : null}
      </div>
      <div style={{marginTop: 'auto', opacity: interpolate(frame, [linkAt * fps, linkAt * fps + 10], [0, 1], clamp)}}>
        <Source>Pricing chậm nhất, cũng là khâu ra quyết định giá · Slide 3 · Đồ án v3.7, Mục 3.2.3</Source>
      </div>
    </Scene>
  );
};
