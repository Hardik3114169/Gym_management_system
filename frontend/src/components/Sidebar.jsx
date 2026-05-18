import { Link } from "react-router-dom"
import { useEffect, useState } from "react"
import API from "../services/api"

const Sidebar = () => {
    const role = localStorage.getItem("role")
    const [userName, setUserName] = useState("User")

    useEffect(() => {
        const fetchUser = async () => {
            try {
                const response = await API.get("/me")
                setUserName(response.data.name)
            } catch (error) {
                console.log(error)
            }
        }
        fetchUser()
    }, [])

    return (

        <div className="w-64 min-h-screen bg-black text-white p-6">

            <h1 className="text-3xl font-bold mb-5">
                AI Gym
            </h1>
            <p className="text-sm text-gray-400 mb-5">Welcome, {userName}</p>


            <div className="flex flex-col gap-5">

                {role === "admin" && (
                    <Link to="/dashboard">
                        Dashboard
                    </Link>
                )}


                {(role === "admin" || role === "trainer") && (

                    <Link to="/members">
                        Members
                    </Link>
                )}

                {role === "admin" && (

                    <Link to="/trainers">
                        Trainers
                    </Link>
                )}


                {(role === "admin" || role === "trainer" || role === "member") && (

                    <Link to="/attendance">
                        Attendance
                    </Link>
                )}


                {role === "admin" && (

                    <Link to="/diet-plans">
                        Diet Plans
                    </Link>
                )}
                {role === "admin" && (

                    <Link to="/memberships">
                        Memberships
                    </Link>
                )}


                {role === "admin" && (

                    <Link to="/payments">
                        Payments
                    </Link>
                )}




                <Link to="/chatbot">
                    AI Chatbot
                </Link>


                {role === "admin" && (

                    <Link to="/face-recognition">
                        Face Recognition
                    </Link>
                )}
                <button

                    className="bg-red-600 p-2 rounded mt-8"

                    onClick={() => {

                        localStorage.clear()

                        window.location.href = "/"
                    }}
                >
                    Logout
                </button>

            </div>
        </div>
    )
}


export default Sidebar