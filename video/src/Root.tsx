import React from 'react';
import {Composition} from 'remotion';
import {ShortV, YouTubeH} from './Videos';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="ShortV" component={ShortV} width={1080} height={1920} fps={30} durationInFrames={1800} />
      <Composition id="YouTubeH" component={YouTubeH} width={1920} height={1080} fps={30} durationInFrames={3600} />
    </>
  );
};
