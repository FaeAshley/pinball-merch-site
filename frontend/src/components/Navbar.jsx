import { Link } from "react-router-dom";
// import { logout } from "../api/auth";

function Navbar() {
  // const navigate = useNavigate();

  return (
    <header
      style={{
        padding: "10px 20px",
        background: "#1e1e2f",
        color: "white",
        display: "flex",
        gap: "20px",
      }}
    >
      <Link to="/" style={{ color: "white" }}>Home</Link>
      <Link to="/about" style={{ color: "white" }}>About</Link>
      <Link to="/contact" style={{ color: "white" }}>Contact</Link>
      <Link to="/faq" style={{ color: "white" }}>FAQ</Link>
      <Link to="/cart" style={{ color: "white" }}>Cart</Link>

      {/* <button
        onClick={() => {
          logout();
          navigate("/login");
        }}
        style={{
          marginLeft: "auto",
          background: "none",
          border: "none",
          color: "white",
          cursor: "pointer",
        }}
      >
        Logout
      </button> */}
    </header>
  );
}

export default Navbar;
