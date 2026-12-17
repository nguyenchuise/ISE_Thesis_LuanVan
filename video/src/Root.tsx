import React from 'react';
import {Composition} from 'remotion';
import {ShortV, YouTubeH, totalFrames} from './Videos';
import {voTiming} from './voTiming';
import {PersonalIntro} from './PersonalIntro';
import {brandPresets, defaultPreset} from './brand';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="ShortV" component={ShortV} width={1080} height={1920} fps={30} durationInFrames={totalFrames(voTiming.shortLines, 30)} />
      <Composition id="YouTubeH" component={YouTubeH} width={1920} height={1080} fps={30} durationInFrames={totalFrames(voTiming.ytLines, 30)} />
      {/* Intro cá nhân: 16:9 dài 3,2 s, 9:16 dài 2,0 s. Ảnh nhân vật đặt ở public/intro/ (không đưa lên git). Chữ: src/brand.ts. */}
      <Composition id="IntroH" component={PersonalIntro} width={1920} height={1080} fps={30} durationInFrames={96} defaultProps={brandPresets[defaultPreset]} />
      <Composition id="IntroV" component={PersonalIntro} width={1080} height={1920} fps={30} durationInFrames={60} defaultProps={brandPresets[defaultPreset]} />
    </>
  );
};
