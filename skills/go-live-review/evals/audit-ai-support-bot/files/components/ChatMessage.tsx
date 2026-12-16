export function ChatMessage({ reply }: { reply: string }) {
  return <div className="bubble" dangerouslySetInnerHTML={{ __html: reply }} />;
}
