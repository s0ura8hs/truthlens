import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import Home from "./pages/Home.jsx";
import Checker from "./pages/Checker.jsx";
import History from "./pages/History.jsx";
import Knowledge from "./pages/Knowledge.jsx";
import Dataset from "./pages/Dataset.jsx";
import Report from "./pages/Report.jsx";
import Login from "./pages/Login.jsx";
import Register from "./pages/Register.jsx";
import About from "./pages/About.jsx";
import Help from "./pages/Help.jsx";
export default function App(){
  return (<BrowserRouter><nav><Link to="/">Home</Link> | <Link to="/checker">Checker</Link> | <Link to="/history">History</Link> | <Link to="/knowledge">Knowledge</Link> | <Link to="/dataset">Dataset</Link> | <Link to="/report">Report</Link> | <Link to="/login">Login</Link> | <Link to="/register">Register</Link> | <Link to="/about">About</Link> | <Link to="/help">Help</Link></nav><Routes>
        <Route path="/" element={<Home/>} />
        <Route path="/checker" element={<Checker/>} />
        <Route path="/history" element={<History/>} />
        <Route path="/knowledge" element={<Knowledge/>} />
        <Route path="/dataset" element={<Dataset/>} />
        <Route path="/report" element={<Report/>} />
        <Route path="/login" element={<Login/>} />
        <Route path="/register" element={<Register/>} />
        <Route path="/about" element={<About/>} />
        <Route path="/help" element={<Help/>} />
  </Routes></BrowserRouter>);
}
