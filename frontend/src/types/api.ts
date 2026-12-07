export interface User {
  id: number;
  username: string;
}

export interface Collection {
  id: number;
  collection_name: string;
  user_id: number;
}

export interface Session {
  id: number;
  session_name: string;
  collection_id: number;
}

export interface Message {
  id: number
  role: string
  content: string
  created_at: string
}