import { useState } from "react";
import { SignupUser } from "../api/auth";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../hooks/useAuth";

function Signup() {
  const [username, setUsername] = useState<string>("");
  const [password, setPassword] = useState<string>("");

  const navigate = useNavigate();
  const { login } = useAuth();

  const handleSignup = async () => {
    const res = await SignupUser(username, password);
    const user = { id: res.data.id, username: res.data.username };
    const token = res.data.token;
    login(user, token);

    navigate("/chat");
  };

  return (
    <>
      <div className="w-screen h-screen flex justify-center items-center">
        <div className="flex flex-col gap-2">
          <label htmlFor="username">Username</label>
          <input
            id="username"
            type="text"
            placeholder="Username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            className="border rounded px-3 py-2"
          />

          <label htmlFor="password">Password</label>
          <input
            id="password"
            type="password"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            className="border rounded px-3 py-2"
          />

          <button className="rounded py-2 mt-2" onClick={handleSignup}>
            Signup
          </button>
        </div>
      </div>
    </>
  );
}

export default Signup;
