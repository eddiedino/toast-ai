import { useState } from "react";
import logo from "./assets/logo.png";


function Login({ onLogin }) {

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const [error, setError] = useState("");



  async function handleLogin(e){

    e.preventDefault();


    try {

      const response = await fetch(
        "http://127.0.0.1:8000/login?username="
        + username
        + "&password="
        + password,
        {
          method:"POST"
        }
      );


      const data = await response.json();


      if(data.success){

        onLogin(data.user);

      }
      else{

        setError(
          "Invalid username or password"
        );

      }

    }

    catch(error){

      setError(
        "Unable to connect to server"
      );

    }

  }



  return (

    <div className="login">


      <img 
        src={logo}
        alt="Tacos La Villa AI"
        className="login-logo"
      />


      <h2 className="login-subtitle">
        AI Operations Dashboard
      </h2>



      <div className="login-card">


        <h3>
          Welcome Back
        </h3>


        <p>
          Sign in to access your AI operations dashboard
        </p>



        <form onSubmit={handleLogin}>


          <input

            placeholder="Username"

            value={username}

            onChange={
              e=>setUsername(e.target.value)
            }

          />



          <input

            placeholder="Password"

            type="password"

            value={password}

            onChange={
              e=>setPassword(e.target.value)
            }

          />



          <button>
            Login
          </button>



        </form>



        {
          error &&
          <p className="login-error">
            {error}
          </p>
        }



      </div>


    </div>

  );

}


export default Login;