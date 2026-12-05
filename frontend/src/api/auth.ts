import api from "../services/api";


export async function LoginUser(username: string, password: string) {
  const res = await api.post("/auth/login", {
    username: username,
    password: password,
  });
  return res
}

export async function SignupUser(username: string, password: String) {
  const res = await api.post("/auth/signup", {
    username,
    password,
  });
  return res
}
