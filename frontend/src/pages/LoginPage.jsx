// File Use: This file defines the Login Page component.
// It handles user authentication and redirects based on role.

import { useState } from "react"
import { useNavigate } from "react-router-dom"
import API from "../services/api"


const LoginPage = () => {
    const [username, setUsername] = useState("")
    const [password, setPassword] = useState("")
    const navigate = useNavigate()

        // Function to handle form submission and log in the user.
    const handleLogin = async (e) => {
        e.preventDefault()

        try {
            const formData = new URLSearchParams()
            formData.append("username", username)
            formData.append("password", password)

            const response = await API.post(
                "/login",
                formData,
                {
                    headers: {
                        "Content-Type": "application/x-www-form-urlencoded"
                    }
                }
            )

            console.log(response.data)

            localStorage.setItem(
                "token",
                response.data.access_token
            )

            localStorage.setItem(
                "role",
                response.data.role
            )

            alert("Login Successful")

            const userRole = response.data.role
            if (userRole === "admin") {
                navigate("/dashboard")
            } else if (userRole === "trainer") {
                navigate("/members")
            } else {
                navigate("/chatbot")
            }

        } catch (error) {
            console.log(error.response)
            alert("Invalid Credentials")
        }
    }

    return (
        <div className="flex justify-center items-center h-screen">
            <form
                onSubmit={handleLogin}
                className="bg-white p-8 rounded-xl shadow-md w-96"
            >
                <h1 className="text-2xl font-bold mb-6 text-center">
                    Gym Login
                </h1>
                <input
                    type="text"
                    placeholder="Username"
                    className="w-full border p-3 mb-4 rounded"
                    onChange={(e) => setUsername(e.target.value)}
                />
                <input
                    type="password"
                    placeholder="Password"
                    className="w-full border p-3 mb-4 rounded"
                    onChange={(e) => setPassword(e.target.value)}
                />
                <button
                    className="bg-black text-white w-full p-3 rounded"
                >
                    Login
                </button>

            </form>
        </div>
    )
}

export default LoginPage