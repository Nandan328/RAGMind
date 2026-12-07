import { useEffect, useState } from "react";
import ChatView from "../components/ChatView";
import Sidebar from "../components/Sidebar";
import type { Collection, Session } from "../types/api";
import { useAuth } from "../hooks/useAuth";
import {
  createCollection,
  deleteCollection,
  getAllCollections,
} from "../api/collection";
import { createSession, deleteSession, getAllSession } from "../api/session";
import { useNavigate } from "react-router-dom";

export default function Chat() {
  const [collections, setCollections] = useState<Collection[]>([]);
  const [sessions, setSessions] = useState<Session[]>([]);
  const [activeCollection, setActiveCollection] = useState<Collection | null>(
    null,
  );
  const [activeSession, setActiveSession] = useState<Session | null>(null);
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  useEffect(() => {
    if (!user) {
      navigate("/login");
      return;
    }

    const fetchCollections = async () => {
      try {
        const data = await getAllCollections(user.id);
        setCollections(data);
        setActiveCollection(data[0] ?? null);
      } catch (error) {
        console.error("Failed to fetch collections:", error);
      }
    };

    fetchCollections();
  }, [user]);
  useEffect(() => {
    if (!activeCollection) {
      setSessions([]);
      setActiveSession(null);
      return;
    }

    const fetchSessions = async () => {
      try {
        const data = await getAllSession(activeCollection.id);
        setSessions(data);
        setActiveSession(data[0] ?? null);
      } catch (error) {
        console.error("Failed to fetch session:", error);
      }
    };
    fetchSessions();
  }, [activeCollection]);

  const handleCreateCollection = async (name: string) => {
    if (!user) return;
    const created = await createCollection(name, user.id);
    setCollections((prev) => [...prev, created]);
    setActiveCollection(created);
  };

  const handleDeleteCollection = async (collectionId: number) => {
    await deleteCollection(collectionId);
    setCollections((prev) => {
      const next = prev.filter((c) => c.id !== collectionId);
      if (activeCollection?.id === collectionId) {
        setActiveCollection(next[0] ?? null);
      }
      return next;
    });
  };

  const handleCreateSession = async (name: string) => {
    if (!activeCollection) return;
    const created = await createSession(activeCollection.id, name);
    setSessions((prev) => [...prev, created]);
    setActiveSession(created);
  };

  const handleDeleteSession = async (sessionId: number) => {
    if (!activeCollection) return;
    await deleteSession(activeCollection.id, sessionId);
    setSessions((prev) => {
      const next = prev.filter((s) => s.id !== sessionId);
      if (activeSession?.id === sessionId) {
        setActiveSession(next[0] ?? null);
      }
      return next;
    });
  };

  return (
    <div className="flex h-screen overflow-hidden bg-black">
      <Sidebar
        user={user}
        collections={collections}
        sessions={sessions}
        activeCollection={activeCollection}
        activeSession={activeSession}
        isOpen={sidebarOpen}
        onClose={() => setSidebarOpen(false)}
        onSelectCollection={(c) => {
          setActiveCollection(c);
          setSidebarOpen(false);
        }}
        onCreateCollection={handleCreateCollection}
        onDeleteCollection={handleDeleteCollection}
        onSelectSession={(s) => {
          setActiveSession(s);
          setSidebarOpen(false);
        }}
        onCreateSession={handleCreateSession}
        onDeleteSession={handleDeleteSession}
        onLogout={logout}
      />
      <ChatView
        activeCollection={activeCollection}
        activeSession={activeSession}
        onOpenSidebar={() => setSidebarOpen(true)}
      />
    </div>
  );
}
