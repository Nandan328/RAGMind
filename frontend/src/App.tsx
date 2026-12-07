import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Chat from "./pages/Chat";
import { AuthProvider } from "./context/authContext";
import { useAuth } from "./hooks/useAuth";

function RootRedirect() {
  const { user } = useAuth();
  const token = localStorage.getItem("token");
  return <Navigate to={user && token ? "/chat" : "/login"} replace />;
}

function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <Routes>
          <Route path="/" element={<RootRedirect />} />
          <Route path="/login" element={<Login />} />
          <Route path="/signup" element={<Signup />} />
          <Route path="/chat" element={<Chat />} />
        </Routes>
      </AuthProvider>
    </BrowserRouter>
  );
}

export default App;
