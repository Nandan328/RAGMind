import api from "../services/api";

export async function getAllCollections() {
  const res = await api.get("/collection/all");
  return res.data;
}

export async function getCollection(collection_id: number) {
  const res = await api.get(`/collection/${collection_id}`);
  return res.data;
}

export async function createCollection(collection_name: string) {
  const res = await api.post("/collection/create", {
    collection_name: collection_name,
  });
  return res.data;
}

export async function deleteCollection(collection_id: number) {
  const res = await api.delete(`/collection/${collection_id}`);
  return res.data;
}

export async function uploadFiles(collection_id: number, files: File[]) {
  const formData = new FormData();

  files.forEach((file) => {
    formData.append("files", file);
  });

  const res = await api.post(`/collection/${collection_id}/upload`, formData);
  return res.data;
}
