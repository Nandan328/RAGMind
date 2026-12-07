import api from "../services/api";

export async function getAllSession(collection_id: number) {
  const res = await api.get(`/collection/${collection_id}/session/all`);
  return res.data;
}

export async function getSession(collection_id: number, session_id: number) {
  const res = await api.get(
    `/collection/${collection_id}/session/${session_id}`,
  );
  return res.data;
}

export async function createSession(collection_id: number, name: string) {
  const res = await api.post(
    `/collection/${collection_id}/session/new`,
    null,
    {
      params: {
        name: name,
      },
    },
  );
  return res.data;
}

export async function getMessages(collection_id: number, session_id: number) {
  const res = await api.get(
    `/collection/${collection_id}/session/${session_id}/messages`,
  );
  return res.data;
}

export async function chat(
  collection_id: number,
  session_id: number,
  query: string,
  onToken: (token: string) => void,
  signal?: AbortSignal,
) {
  const token = localStorage.getItem("token");

  const res = await fetch(
    `${import.meta.env.VITE_API_URL}/collection/${collection_id}/session/${session_id}/chat`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      body: JSON.stringify({ query }),
      signal,
    },
  );

  if (!res.ok) {
    throw new Error(`Chat request failed: ${res.status}`);
  }

  const contentType = res.headers.get("content-type") ?? "";
  if (contentType.includes("application/json")) {
    const data = await res.json();
    onToken(data.answer ?? "Error occurred while processing query");
    return;
  }

  if (!res.body) {
    throw new Error("Response body is empty");
  }

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    const frames = buffer.split("\n\n");
    buffer = frames.pop() ?? "";

    for (const frame of frames) {
      const cleaned = frame.replace(/^\n+/, "");
      if (cleaned.startsWith("data: ")) {
        const token = cleaned.slice(6);
        onToken(token === "" ? "\n" : token);
      }
    }
  }

  const cleanedBuffer = buffer.replace(/^\n+/, "");
  if (cleanedBuffer.startsWith("data: ")) {
    const token = cleanedBuffer.slice(6);
    onToken(token === "" ? "\n" : token);
  }
}

export async function deleteSession(collection_id: number, session_id: number) {
  const res = await api.delete(
    `/collection/${collection_id}/session/${session_id}`,
  );
  return res.data;
}
