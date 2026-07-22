import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';

import Comments, { InputComment } from './components/comment';
import Viewer from './components/viewer';
import Title from './components/title';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <>
      <div className="flex flex-col md:flex-row w-screen h-dvh md:h-dvh">
        <div className="order-2 md:order-1 flex-1 min-h-0 md:flex-none w-full md:w-94 md:h-full flex flex-col overflow-hidden bg-blue-50">
          <InputComment className="" />
          <Comments className="flex-1" />
        </div>
        <div className="order-1 md:order-2 shrink-0 md:flex-1 md:h-dvh bg-blue-50">
          <Viewer streamUrl="/stream/live/mystream" className="w-full" />
          <Title />
        </div>
      </div>
    </>
  </StrictMode>,
);
