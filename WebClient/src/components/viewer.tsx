interface ViewerProps {
  className?: string;
  streamUrl: string;
}

export default function Viewer({ streamUrl, className }: ViewerProps) {
  return (
    <div className={`${className}`}>
      <div className="aspect-video">
        <iframe src={streamUrl} width="100%" height="100%"></iframe>
      </div>
    </div>
  );
}
