import { useNavigate } from "react-router-dom";
import {useState} from "react";
import API from "../api/axios";
function Login() {
    const navigate = useNavigate();
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const handleLogin = async () => {
        try{
        const res = await API.post("token/", {
            username,
            password
        });
        console.log(res.data);
        localStorage.setItem("access", res.data.access);                                                     
        localStorage.setItem("refresh", res.data.refresh);
        navigate("/feed")
        alert("Login Success");
        }catch(error){
            console.log(error);
        }
    };
    return (
        <div>
            <h2>Login</h2>
            <input onChange={(e) => setUsername(e.target.value)} placeholder="username"/>
            <input type="password" onChange={(e) => setPassword(e.target.value)} placeholder="password"/>
            <button onClick={handleLogin}>Login</button>
        </div>
    );
}
export default Login;