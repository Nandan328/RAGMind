import api from "../services/api";

export async function getAllCollections(user_id: number) {
  const res = await api.get("/collection/all", {
    params: {
      user_id: user_id,
    },
  });
  return res.data;
}

export async function getCollection(collection_id: number, user_id: number) {
  const res = await api.get(`/collection/${collection_id}`, {
    params: {
      user_id: user_id,
    },
  });
  return res.data;
}

export async function createCollection(
  collection_name: string,
  user_id: number,
) {
  const res = await api.post("/collection/create", {
    collection_name: collection_name,
    user_id: user_id,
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

  const res = await api.post(
    `/collection/${collection_id}/upload`,
    formData,
  );
  return res.data;
}
