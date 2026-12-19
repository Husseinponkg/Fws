import Home from "./Home"; // Make sure casing matches your exact filename (e.g., Home.jsx vs home.jsx)
import { BrowserRouter, Routes, Route } from "react-router-dom";
import Footer from "./components/footer";
import Login from "./login";
import Register from "./register";
import Dash from "./pages/dash";
import Domain from "./pages/domain";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/register"element={<Register/>}/>
        <Route path="/login"element={<Login />}/>
        <Route path="/dash"element={<Dash />}/>
        <Route path="/footer"element={<Footer/>}/>
        <Route path="/domain"element={<Domain/>}/>
      </Routes>
    </BrowserRouter>

  );
}

export default App;
