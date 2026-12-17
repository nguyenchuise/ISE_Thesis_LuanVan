import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, F} from '../theme';
import {ab, bt2, codeGating, drawing, phase, wait} from '../data';
import {Badge, Hl, Scene, Source, Tag, Title, clamp, ease} from '../ui';

const vn = (v: number, d = 2) => (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(d).replace('.', ',');

// Các cảnh chỉ có ở bản YouTube 16:9.

// S09 — Hệ số BT2.
export const S09Coef: React.FC<{tagAt: number}> = ({tagAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const zero = 300; // vị trí 0 trong vùng cột
  const scale = 560;
  return (
    <Scene>
      <Badge>Mô hình thắng/thua · ngoài mẫu</Badge>
      <Title>
        AUC <Hl>{bt2.auc}</Hl> · bỏ hẳn biến giá vẫn còn {bt2.aucNoPrice}
      </Title>
      <div style={{display: 'flex', gap: 60, marginTop: 30}}>
        <div style={{position: 'relative', width: 1240}}>
          <div style={{position: 'absolute', left: 420 + zero, top: 0, bottom: 0, width: 3, backgroundColor: C.grid}} />
          {bt2.coef.map((c, i) => {
            const g = interpolate(frame, [6 + i * 3, 24 + i * 3], [0, 1], {...clamp, easing: ease});
            const hot = c.k.startsWith('Độ sâu hàng đợi');
            const w = Math.abs(c.b) * scale * g;
            const col = hot ? C.accent : c.b > 0 ? C.ink : C.muted;
            return (
              <div key={c.k} style={{display: 'flex', alignItems: 'center', height: 52}}>
                <div style={{width: 420, fontSize: 28, textAlign: 'right', paddingRight: 20, color: hot ? C.accent : C.ink, fontWeight: hot ? 800 : 400}}>{c.k}</div>
                <div style={{position: 'relative', width: 820, height: 30}}>
                  <div style={{position: 'absolute', top: 0, height: 30, left: c.b >= 0 ? zero : zero - w, width: w, backgroundColor: col, borderRadius: 4}} />
                  <div
                    style={{
                      position: 'absolute',
                      top: -4,
                      left: c.b >= 0 ? zero + w + 10 : zero - w - 110,
                      width: 100,
                      textAlign: c.b >= 0 ? 'left' : 'right',
                      fontSize: 28,
                      fontWeight: 800,
                      color: col,
                      opacity: g,
                    }}
                  >
                    {vn(c.b, 3)}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 24, marginTop: 40, width: 380}}>
          <div style={{opacity: interpolate(frame, [tagAt * fps, tagAt * fps + 10], [0, 1], clamp)}}>
            <div style={{fontSize: 44, fontWeight: 800, lineHeight: 1.2}}>
              Hàng đợi dài → <Hl>xác suất thắng thấp hơn</Hl>
            </div>
            <div style={{marginTop: 20}}>
              <Tag solid>liên hệ, chưa phải nhân quả</Tag>
            </div>
          </div>
        </div>
      </div>
      <Source>{bt2.source}</Source>
    </Scene>
  );
};

// S10a — Mở đoạn "bản đầu làm sai".
export const S10aTitle: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <div style={{flex: 1, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 30}}>
        <div style={{fontSize: 120, fontWeight: 800, lineHeight: 1.05}}>
          Chỗ <Hl>bản đầu</Hl> làm sai
        </div>
        <div style={{fontSize: 52, color: C.muted, opacity: interpolate(frame, [20, 30], [0, 1], clamp)}}>
          và là đoạn tôi học được nhiều nhất
        </div>
      </div>
      <Source>Đồ án v3.7, Mục 5.3 · Slide D3 (ghi chú: G2 bổ sung sau chạy thử sơ bộ)</Source>
    </Scene>
  );
};

// S10b — Quy tắc G1, trích mã thật.
export const S10bG1: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return (
    <Scene>
      <Badge>Quy tắc bid-price · sách revenue management</Badge>
      <Title>
        G1: giá trị &lt; giá bóng → <Hl>xuống làn chậm</Hl>
      </Title>
      <div
        style={{
          marginTop: 50,
          backgroundColor: C.soft,
          borderRadius: 20,
          padding: '34px 44px',
          fontFamily: F.mono,
          fontVariantLigatures: 'none',
          fontSize: 28,
          lineHeight: 1.55,
        }}
      >
        <div style={{color: C.muted, fontSize: 26, marginBottom: 10}}>
          {codeGating.file}:{codeGating.firstLine}
        </div>
        {codeGating.lines.map((l, i) => (
          <div
            key={i}
            style={{
              whiteSpace: 'pre-wrap',
              paddingLeft: '4ch',
              textIndent: '-4ch',
              color: i < 2 ? C.ink : C.muted,
              opacity: interpolate(frame, [0.5 * fps + i * 8, 0.5 * fps + i * 8 + 8], [0, 1], clamp),
              backgroundColor: i < 2 && frame > 2.5 * fps ? 'rgba(37,99,235,0.12)' : 'transparent',
            }}
          >
            {l}
          </div>
        ))}
      </div>
      <Source>Trích mã nguồn thật · Đồ án v3.7, Mục 2.1.10, 5.3 (Talluri &amp; van Ryzin, 2004)</Source>
    </Scene>
  );
};

// S10c — Từ chối ≠ Hoãn.
export const S10cDefer: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const col = (head: string, body: string, at: number, hot?: boolean) => (
    <div
      style={{
        flex: 1,
        opacity: interpolate(frame, [at, at + 10], [0, 1], clamp),
        border: `4px solid ${hot ? C.accent : C.grid}`,
        borderRadius: 24,
        padding: '40px 44px',
      }}
    >
      <div style={{fontSize: 40, color: C.muted, fontWeight: 600}}>{hot ? 'Ở doanh nghiệp này' : 'Trong sách'}</div>
      <div style={{fontSize: 84, fontWeight: 800, color: hot ? C.accent : C.ink, marginTop: 8}}>{head}</div>
      <div style={{fontSize: 44, lineHeight: 1.3, marginTop: 20}}>{body}</div>
    </div>
  );
  return (
    <Scene>
      <Title>
        Từ chối <Hl>≠</Hl> Hoãn
      </Title>
      <div style={{display: 'flex', gap: 60, marginTop: 50}}>
        {col('TỪ CHỐI', 'giải phóng năng lực cho hồ sơ khác', 10)}
        {col('HOÃN', 'không ai từ chối báo giá: hồ sơ vẫn phải làm, và vẫn trễ', 2.2 * fps, true)}
      </div>
      <Source>"Từ chối giải phóng năng lực, trong khi hoãn chỉ dời chi phí chờ" · Đồ án v3.7, Mục 2.1.10</Source>
    </Scene>
  );
};

// S10d/e — Mặt phẳng chuyển pha: G1 rồi G2.
export const S10Heatmap: React.FC<{g2At: number}> = ({g2At}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const b = g2At * fps;
  const showG2 = frame >= b;
  const grid = showG2 ? phase.g2 : phase.g1;
  const cw = 170;
  const ch = 74;
  const flip = interpolate(frame, [b - 6, b, b + 6], [1, 0, 1], clamp);
  const negCount = phase.g1.flat().filter((v) => v < 0).length;
  const posCount = phase.g2.flat().filter((v) => v > 0).length;
  return (
    <Scene>
      <Badge>Mô phỏng · kịch bản C1 · chênh lệch so với giả dược (điểm %)</Badge>
      <Title>
        {showG2 ? (
          <>
            G2 tính cả chi phí trễ: <Hl>dương {posCount}/30 ô</Hl>
          </>
        ) : (
          <>
            G1 đổi dấu khi phạt trễ nặng: <Hl>âm {negCount}/30 ô</Hl>
          </>
        )}
      </Title>
      <div style={{display: 'flex', gap: 30, marginTop: 30, alignItems: 'flex-start'}}>
        <div style={{display: 'flex', flexDirection: 'column'}}>
          <div style={{display: 'flex', marginLeft: 120}}>
            {phase.pi.map((p) => (
              <div key={p} style={{width: cw, textAlign: 'center', fontSize: 30, color: C.muted}}>
                π = {p}
              </div>
            ))}
          </div>
          {grid.map((row, i) => (
            <div key={i} style={{display: 'flex', alignItems: 'center'}}>
              <div style={{width: 120, fontSize: 30, color: C.muted}}>k = {phase.k[i]}</div>
              {row.map((v, j) => {
                const o = interpolate(frame, [4 + (i + j) * 2, 12 + (i + j) * 2], [0, 1], clamp);
                const neg = v < 0;
                const alpha = Math.min(1, 0.15 + Math.abs(v) / 4);
                return (
                  <div
                    key={j}
                    style={{
                      width: cw - 8,
                      height: ch - 8,
                      margin: 4,
                      borderRadius: 10,
                      opacity: o * flip,
                      backgroundColor: neg ? C.bg : `rgba(37,99,235,${alpha})`,
                      border: neg ? `4px solid ${C.ink}` : '4px solid transparent',
                      backgroundImage: neg ? `repeating-linear-gradient(45deg, ${C.grid} 0 8px, transparent 8px 16px)` : 'none',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      fontSize: 32,
                      fontWeight: 800,
                      color: neg ? C.ink : alpha > 0.55 ? C.bg : C.ink,
                    }}
                  >
                    {vn(v)}
                  </div>
                );
              })}
            </div>
          ))}
        </div>
        <div style={{display: 'flex', flexDirection: 'column', gap: 22, marginTop: 50, width: 520}}>
          <div style={{fontSize: 32, color: C.muted, lineHeight: 1.35}}>
            k: độ nhạy thời gian của khách (× ước lượng BT2)
            <br />
            π: chi phí vi phạm hạn (× biên lợi nhuận mỗi dòng hàng)
          </div>
          <div style={{fontSize: 40, fontWeight: 800, lineHeight: 1.25, opacity: interpolate(frame, [b + 30, b + 40], [0, 1], clamp)}}>
            Bản sai vẫn nằm trong đồ án, không giấu.
          </div>
        </div>
      </div>
      <Source>{phase.source}</Source>
    </Scene>
  );
};

// S11 — Ai được chờ ít hơn, ai chờ lâu hơn.
export const S11Wait: React.FC = () => {
  const frame = useCurrentFrame();
  const zero = 380 + 560;
  const s = 520;
  const row = (label: string, vals: number[], d: number) => (
    <div style={{display: 'flex', alignItems: 'center', height: 150}}>
      <div style={{width: 380, fontSize: 42, fontWeight: 800}}>{label}</div>
      <div style={{position: 'relative', width: 1200, height: 120}}>
        {vals.map((v, k) => {
          const g = interpolate(frame, [d + k * 8, d + k * 8 + 18], [0, 1], {...clamp, easing: ease});
          const w = Math.abs(v) * s * g;
          const left = v < 0 ? zero - 380 - w : zero - 380;
          return (
            <div key={k} style={{position: 'absolute', top: k * 60, height: 46, left, width: w, backgroundColor: k ? C.accent : C.ink, opacity: k ? 1 : 0.8, borderRadius: 6}}>
              <div
                style={{
                  position: 'absolute',
                  top: 2,
                  left: v < 0 ? w + 14 : w + 14,
                  whiteSpace: 'nowrap',
                  fontSize: 34,
                  fontWeight: 800,
                  color: k ? C.accent : C.ink,
                  opacity: g,
                }}
              >
                {vn(v, 2)} ngày · {k ? 'C2' : 'C1'}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
  return (
    <Scene>
      <div style={{alignSelf: 'flex-start'}}>
        <Tag solid>MÔ PHỎNG</Tag>
      </div>
      <Title>
        Hồ sơ đáng giá nhất <Hl>chờ ít hơn</Hl>, hồ sơ giá trị thấp chờ lâu hơn
      </Title>
      <div style={{position: 'relative', marginTop: 50}}>
        <div style={{position: 'absolute', left: zero, top: 0, bottom: 0, width: 3, backgroundColor: C.grid}} />
        {row('25% giá trị cao nhất', wait.top25, 6)}
        {row('25% giá trị thấp nhất', wait.bottom25, 20)}
      </div>
      <Source>{wait.source}</Source>
    </Scene>
  );
};

// S12 — Giảm việc: làm rõ bản vẽ; A/B cần bao lâu.
export const S12Drawing: React.FC<{abAt: number}> = ({abAt}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const b = abAt * fps;
  return (
    <Scene>
      <Badge>Muốn giảm trễ sâu hơn thì phải giảm việc</Badge>
      <Title>
        Mỗi lần làm rõ bản vẽ: Pricing thêm <Hl>~0,6 ngày</Hl>
      </Title>
      <div style={{display: 'flex', gap: 90, marginTop: 50, alignItems: 'flex-start'}}>
        <div style={{display: 'flex', flexDirection: 'column', gap: 26}}>
          {drawing.rows.map((r, i) => {
            const g = interpolate(frame, [6 + i * 6, 26 + i * 6], [0, 1], {...clamp, easing: ease});
            const hot = r.k === 'Pricing';
            return (
              <div key={r.k} style={{display: 'flex', alignItems: 'center'}}>
                <div style={{width: 340, fontSize: 44, fontWeight: 800, color: hot ? C.accent : C.ink}}>{r.k}</div>
                <div style={{height: 54, width: r.v * 760 * g, backgroundColor: hot ? C.accent : C.ink, opacity: hot ? 1 : 0.8, borderRadius: 8}} />
                <div style={{marginLeft: 18, whiteSpace: 'nowrap', fontSize: 42, fontWeight: 800, color: hot ? C.accent : C.ink, opacity: g}}>
                  +{r.v.toFixed(2).replace('.', ',')} ng
                </div>
              </div>
            );
          })}
        </div>
        <div
          style={{
            opacity: interpolate(frame, [b, b + 10], [0, 1], clamp),
            translate: `0 ${interpolate(frame, [b, b + 14], [30, 0], {...clamp, easing: ease})}px`,
            border: `4px solid ${C.ink}`,
            borderRadius: 24,
            padding: '30px 40px',
            width: 560,
          }}
        >
          <div style={{fontSize: 38, color: C.muted, fontWeight: 600}}>A/B {ab.arms} nhánh</div>
          <div style={{fontSize: 76, fontWeight: 800, lineHeight: 1.1, whiteSpace: 'nowrap'}}>≈ 7,5 tháng</div>
          <div style={{marginTop: 18}}>
            <Tag solid>đã thiết kế · chưa chạy</Tag>
          </div>
        </div>
      </div>
      <Source>{drawing.source} · A/B: Bảng 5.13</Source>
    </Scene>
  );
};
