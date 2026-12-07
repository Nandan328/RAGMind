import {
  useEffect,
  useRef,
  useState,
  type ChangeEvent,
  type FormEvent,
  type KeyboardEvent,
} from "react";
import Markdown from "react-markdown";
import { uploadFiles } from "../api/collection";
import { chat, getMessages } from "../api/session";
import type { Collection, Message, Session } from "../types/api";

interface ChatViewProps {
  activeCollection: Collection | null;
  activeSession: Session | null;
  onOpenSidebar: () => void;
}

export default function ChatView({
  activeCollection,
  activeSession,
  onOpenSidebar,
}: ChatViewProps) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [isStreaming, setIsStreaming] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const [uploadStatus, setUploadStatus] = useState<string | null>(null);

  const abortRef = useRef<AbortController | null>(null);
  const bottomRef = useRef<HTMLDivElement | null>(null);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  useEffect(() => {
    abortRef.current?.abort();
    setIsStreaming(false);

    if (!activeCollection || !activeSession) {
      setMessages([]);
      return;
    }

    const fetchMessages = async () => {
      try {
        const data = await getMessages(activeCollection.id, activeSession.id);
        setMessages(data);
      } catch (error) {
        console.error("Failed to fetch messages:", error);
      }
    };

    fetchMessages();
  }, [activeCollection, activeSession]);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const handleUpload = async (e: ChangeEvent<HTMLInputElement>) => {
    if (!activeCollection || !e.target.files?.length) return;

    const files = Array.from(e.target.files).filter((f) => f.size > 0);
    if (!files.length) {
      setUploadStatus("Selected file(s) are empty.");
      return;
    }

    setIsUploading(true);
    setUploadStatus("Uploading & indexing...");
    try {
      const res = await uploadFiles(activeCollection.id, files);
      setUploadStatus(res.message || "Upload successful");
    } catch (error) {
      console.error("Upload failed:", error);
      setUploadStatus("Upload failed");
    } finally {
      setIsUploading(false);
      if (fileInputRef.current) fileInputRef.current.value = "";
    }
  };

  const sendMessage = async () => {
    if (!activeCollection || !activeSession || isStreaming) return;
    const query = input.trim();
    if (!query) return;

    const now = new Date().toISOString();
    const humanMsg: Message = {
      id: Date.now(),
      role: "human",
      content: query,
      created_at: now,
    };
    const aiPlaceholder: Message = {
      id: Date.now() + 1,
      role: "ai",
      content: "",
      created_at: now,
    };

    setMessages((prev) => [...prev, humanMsg, aiPlaceholder]);
    setInput("");
    setIsStreaming(true);

    const controller = new AbortController();
    abortRef.current = controller;

    try {
      await chat(
        activeCollection.id,
        activeSession.id,
        query,
        (token) => {
          setMessages((prev) => {
            const updated = [...prev];
            const last = updated[updated.length - 1];
            if (last && last.role === "ai") {
              updated[updated.length - 1] = {
                ...last,
                content: last.content + token,
              };
            }
            return updated;
          });
        },
        controller.signal,
      );

      const refreshed = await getMessages(activeCollection.id, activeSession.id);
      setMessages(refreshed);
    } catch (error) {
      if ((error as Error).name !== "AbortError") {
        console.error("Chat error:", error);
      }
    } finally {
      setIsStreaming(false);
      abortRef.current = null;
    }
  };

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    sendMessage();
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  if (!activeCollection) {
    return (
      <main className="flex flex-1 flex-col bg-black text-neutral-400">
        <header className="flex items-center border-b border-neutral-800 px-4 py-3 md:hidden">
          <button
            type="button"
            onClick={onOpenSidebar}
            className="rounded-md border border-neutral-800 px-2.5 py-1 text-sm text-white"
            aria-label="Open sidebar"
          >
            ☰
          </button>
        </header>
        <div className="flex flex-1 items-center justify-center px-4 text-center text-sm">
          Create or select a collection to get started.
        </div>
      </main>
    );
  }

  return (
    <main className="flex flex-1 flex-col bg-black text-white min-w-0">
      {/* Header */}
      <header className="flex items-center justify-between border-b border-neutral-800 px-4 py-3 md:px-6">
        <div className="flex items-center gap-3 min-w-0">
          <button
            type="button"
            onClick={onOpenSidebar}
            className="rounded-md border border-neutral-800 px-2.5 py-1 text-sm text-white md:hidden"
            aria-label="Open sidebar"
          >
            ☰
          </button>
          <div className="min-w-0">
            <h2 className="truncate text-sm font-semibold text-white">
              {activeCollection.collection_name}
            </h2>
            <p className="truncate text-xs text-neutral-400">
              {activeSession ? activeSession.session_name : "No chat selected"}
            </p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          {uploadStatus && (
            <span className="text-xs text-neutral-400">{uploadStatus}</span>
          )}
          <input
            ref={fileInputRef}
            type="file"
            multiple
            accept=".pdf,.docx,.txt,.md"
            onChange={handleUpload}
            className="hidden"
          />
          <button
            type="button"
            disabled={isUploading}
            onClick={() => fileInputRef.current?.click()}
            className="rounded-md bg-white px-3 py-1.5 text-xs font-medium text-black hover:bg-neutral-200 disabled:opacity-50"
          >
            {isUploading ? "Uploading..." : "Upload Docs"}
          </button>
        </div>
      </header>

      {/* Messages */}
      <div className="no-scrollbar flex-1 overflow-y-auto px-4 py-4 space-y-4 md:px-6">
        {!activeSession ? (
          <div className="flex h-full items-center justify-center text-sm text-neutral-400">
            Create or select a chat session in the sidebar.
          </div>
        ) : messages.length === 0 ? (
          <div className="flex h-full items-center justify-center text-sm text-neutral-400">
            Upload documents and ask a question below.
          </div>
        ) : (
          messages.map((msg) => (
            <div
              key={msg.id}
              className={`flex ${
                msg.role === "human" ? "justify-end" : "justify-start"
              }`}
            >
              <div
                className={`max-w-[85%] md:max-w-2xl rounded-xl px-4 py-2.5 text-sm leading-relaxed break-words ${
                  msg.role === "human"
                    ? "whitespace-pre-wrap bg-white text-black"
                    : "bg-neutral-900 text-neutral-100 [&_p]:mb-2 [&_p:last-child]:mb-0 [&_ul]:list-disc [&_ul]:pl-5 [&_ol]:list-decimal [&_ol]:pl-5 [&_code]:rounded [&_code]:bg-black [&_code]:px-1 [&_code]:py-0.5 [&_pre]:my-2 [&_pre]:overflow-x-auto [&_pre]:rounded-lg [&_pre]:bg-black [&_pre]:p-3 [&_pre::-webkit-scrollbar]:hidden [&_pre]:[scrollbar-width:none]"
                }`}
              >
                {msg.role === "human" ? (
                  msg.content
                ) : msg.content ? (
                  <Markdown>{msg.content}</Markdown>
                ) : isStreaming ? (
                  "..."
                ) : (
                  ""
                )}
              </div>
            </div>
          ))
        )}
        <div ref={bottomRef} />
      </div>

      {/* Composer */}
      {activeSession && (
        <form
          onSubmit={handleSubmit}
          className="border-t border-neutral-800 px-4 py-3 md:px-6"
        >
          <div className="flex items-end gap-2">
            <textarea
              rows={1}
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              placeholder="Ask about your documents..."
              className="max-h-36 flex-1 resize-none rounded-lg border border-neutral-800 bg-neutral-950 px-3.5 py-2.5 text-sm text-white placeholder-neutral-500 focus:border-white focus:outline-none"
            />
            {isStreaming ? (
              <button
                type="button"
                onClick={() => abortRef.current?.abort()}
                className="rounded-lg bg-red-600 px-4 py-2.5 text-sm font-medium text-white hover:bg-red-500"
              >
                Stop
              </button>
            ) : (
              <button
                type="submit"
                disabled={!input.trim()}
                className="rounded-lg bg-white px-4 py-2.5 text-sm font-medium text-black hover:bg-neutral-200 disabled:opacity-50"
              >
                Send
              </button>
            )}
          </div>
        </form>
      )}
    </main>
  );
}
