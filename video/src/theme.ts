import {loadFont as loadSans} from '@remotion/google-fonts/BeVietnamPro';
import {loadFont as loadMono} from '@remotion/google-fonts/JetBrainsMono';
import {loadFont as loadHand} from '@remotion/google-fonts/Pangolin';

const sans = loadSans('normal', {
  weights: ['400', '600', '800'],
  subsets: ['vietnamese', 'latin', 'latin-ext'],
});
const mono = loadMono('normal', {
  weights: ['400', '700'],
  subsets: ['vietnamese', 'latin', 'latin-ext'],
});
const hand = loadHand('normal', {
  weights: ['400'],
  subsets: ['vietnamese', 'latin', 'latin-ext'],
});

// Bảng màu trung tính: nền trắng, chữ tối, MỘT màu nhấn duy nhất.
// muted và grid là màu trung tính (xám), không tính là màu nhấn.
export const C = {
  bg: '#FFFFFF',
  ink: '#111827',
  accent: '#2563EB',
  muted: '#6B7280',
  grid: '#E5E7EB',
  soft: '#F3F4F6',
} as const;

export const F = {
  sans: sans.fontFamily,
  mono: mono.fontFamily,
  hand: hand.fontFamily,
} as const;
