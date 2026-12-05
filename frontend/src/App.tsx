import { BrowserRouter, Route, Routes } from "react-router-dom";
import Login from "./pages/Login";
import Signup from "./pages/Signup";
import Chat from "./pages/Chat";
import { AuthProvider } from "./context/authContext";

function App() {
  return (
    <>
      <BrowserRouter>
        <Routes>
          <Route
            path="/login"
            element=<AuthProvider>
              <Login />
            </AuthProvider>
          />
          <Route
            path="/signup"
            element=<AuthProvider>
              <Signup />
            </AuthProvider>
          />
          <Route
            path="/chat"
            element=<AuthProvider>
              <Chat />
            </AuthProvider>
          />
        </Routes>
      </BrowserRouter>
    </>
  );
}

export default App;
