import { useState, type FormEvent } from "react";
import type { Collection, Session, User } from "../types/api";

interface SidebarProps {
  user: User | null;
  collections: Collection[];
  sessions: Session[];
  activeCollection: Collection | null;
  activeSession: Session | null;
  isOpen: boolean;
  onClose: () => void;
  onSelectCollection: (collection: Collection) => void;
  onCreateCollection: (name: string) => Promise<void>;
  onDeleteCollection: (collectionId: number) => Promise<void>;
  onSelectSession: (session: Session) => void;
  onCreateSession: (name: string) => Promise<void>;
  onDeleteSession: (sessionId: number) => Promise<void>;
  onLogout: () => void;
}

export default function Sidebar({
  user,
  collections,
  sessions,
  activeCollection,
  activeSession,
  isOpen,
  onClose,
  onSelectCollection,
  onCreateCollection,
  onDeleteCollection,
  onSelectSession,
  onCreateSession,
  onDeleteSession,
  onLogout,
}: SidebarProps) {
  const [newCollectionName, setNewCollectionName] = useState("");
  const [newSessionName, setNewSessionName] = useState("");

  const handleCreateCollection = async (e: FormEvent) => {
    e.preventDefault();
    const trimmed = newCollectionName.trim();
    if (!trimmed) return;
    await onCreateCollection(trimmed);
    setNewCollectionName("");
  };

  const handleCreateSession = async (e: FormEvent) => {
    e.preventDefault();
    const trimmed = newSessionName.trim();
    if (!trimmed) return;
    await onCreateSession(trimmed);
    setNewSessionName("");
  };

  return (
    <>
      {isOpen && (
        <div
          className="fixed inset-0 z-30 bg-black/60 md:hidden"
          onClick={onClose}
        />
      )}
      <aside
        className={`fixed inset-y-0 left-0 z-40 flex h-full w-72 flex-col border-r border-neutral-800 bg-black text-white transition-transform duration-200 md:static md:translate-x-0 ${
          isOpen ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <div className="flex items-center justify-between border-b border-neutral-800 px-4 py-3">
          <h1 className="text-sm font-semibold tracking-wide text-white">
            RAGMind
          </h1>
          <button
            type="button"
            onClick={onClose}
            className="rounded p-1 text-neutral-400 hover:text-white md:hidden"
            aria-label="Close sidebar"
          >
            ✕
          </button>
        </div>

      <div className="flex-1 overflow-y-auto p-3 space-y-6">
        {/* Collections */}
        <section>
          <div className="mb-2 text-xs font-semibold uppercase tracking-wider text-neutral-400">
            Collections
          </div>
          <form onSubmit={handleCreateCollection} className="mb-2 flex gap-1.5">
            <input
              type="text"
              value={newCollectionName}
              onChange={(e) => setNewCollectionName(e.target.value)}
              placeholder="New collection..."
              className="w-full rounded-md border border-neutral-800 bg-neutral-950 px-2.5 py-1.5 text-xs text-white placeholder-neutral-500 focus:border-white focus:outline-none"
            />
            <button
              type="submit"
              className="rounded-md bg-white px-2.5 py-1.5 text-xs font-medium text-black hover:bg-neutral-200"
            >
              Add
            </button>
          </form>

          <ul className="space-y-1">
            {collections.map((c) => {
              const isActive = activeCollection?.id === c.id;
              return (
                <li
                  key={c.id}
                  className={`group flex items-center justify-between rounded-md px-2.5 py-1.5 text-sm cursor-pointer ${
                    isActive
                      ? "bg-neutral-800 text-white font-medium"
                      : "text-neutral-300 hover:bg-neutral-900"
                  }`}
                  onClick={() => onSelectCollection(c)}
                >
                  <span className="truncate">{c.collection_name}</span>
                  <button
                    type="button"
                    onClick={(e) => {
                      e.stopPropagation();
                      onDeleteCollection(c.id);
                    }}
                    className="ml-2 hidden text-xs text-neutral-400 hover:text-red-400 group-hover:inline"
                    title="Delete collection"
                  >
                    ✕
                  </button>
                </li>
              );
            })}
          </ul>
        </section>

        {/* Sessions */}
        {activeCollection && (
          <section>
            <div className="mb-2 text-xs font-semibold uppercase tracking-wider text-neutral-400">
              Chats
            </div>
            <form onSubmit={handleCreateSession} className="mb-2 flex gap-1.5">
              <input
                type="text"
                value={newSessionName}
                onChange={(e) => setNewSessionName(e.target.value)}
                placeholder="New chat..."
                className="w-full rounded-md border border-neutral-800 bg-neutral-950 px-2.5 py-1.5 text-xs text-white placeholder-neutral-500 focus:border-white focus:outline-none"
              />
              <button
                type="submit"
                className="rounded-md bg-white px-2.5 py-1.5 text-xs font-medium text-black hover:bg-neutral-200"
              >
                Add
              </button>
            </form>

            <ul className="space-y-1">
              {sessions.map((s) => {
                const isActive = activeSession?.id === s.id;
                return (
                  <li
                    key={s.id}
                    className={`group flex items-center justify-between rounded-md px-2.5 py-1.5 text-sm cursor-pointer ${
                      isActive
                        ? "bg-neutral-800 text-white font-medium"
                        : "text-neutral-300 hover:bg-neutral-900"
                    }`}
                    onClick={() => onSelectSession(s)}
                  >
                    <span className="truncate">{s.session_name}</span>
                    <button
                      type="button"
                      onClick={(e) => {
                        e.stopPropagation();
                        onDeleteSession(s.id);
                      }}
                      className="ml-2 hidden text-xs text-neutral-400 hover:text-red-400 group-hover:inline"
                      title="Delete chat"
                    >
                      ✕
                    </button>
                  </li>
                );
              })}
            </ul>
          </section>
        )}
      </div>

      {/* Footer */}
      <div className="flex items-center justify-between border-t border-neutral-800 px-4 py-3 text-xs text-neutral-400">
        <span className="truncate">{user?.username ?? "Guest"}</span>
        <button
          type="button"
          onClick={onLogout}
          className="rounded bg-white px-2.5 py-1 font-medium text-black hover:bg-neutral-200"
        >
          Logout
        </button>
      </div>
    </aside>
    </>
  );
}
