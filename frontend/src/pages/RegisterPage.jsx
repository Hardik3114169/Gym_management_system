// File Use: This file defines the Register Page component.
// It allows users to register as a member or trainer.

import { useState } from "react"

import API from "../services/api"




const RegisterPage = () => {

    const [name, setName] = useState("")

    const [email, setEmail] = useState("")

    const [password, setPassword] =
        useState("")

    const [role, setRole] =
        useState("member")




        // Function to handle form submission and register the user.
    const handleRegister = async (e) => {

        e.preventDefault()

        try {

            await API.post(

                "/register",

                {
                    name,
                    email,
                    password,
                    role
                }
            )

            alert("Registration Successful")
            setName("")
            setEmail("")
            setPassword("")
            setRole("member")

        } catch (error) {

            console.log(error)

            alert("Registration Failed")
        }
    }


    return (

        <div className="flex justify-center items-center h-screen bg-gray-100">

            <form

                onSubmit={handleRegister}

                className="bg-white p-8 rounded-2xl shadow w-96"
            >

                <h1 className="text-3xl font-bold mb-6 text-center">

                    Register

                </h1>


                <input
                    type="text"
                    placeholder="Name"
                    className="w-full border p-3 mb-4 rounded"
                    value={name}
                    onChange={(e) =>
                        setName(e.target.value)
                    }
                />


                <input
                    type="email"
                    placeholder="Email"
                    className="w-full border p-3 mb-4 rounded"
                    value={email}
                    onChange={(e) =>
                        setEmail(e.target.value)
                    }
                />


                <input
                    type="password"
                    placeholder="Password"
                    className="w-full border p-3 mb-4 rounded"
                    value={password}
                    onChange={(e) =>
                        setPassword(e.target.value)
                    }
                />


                <select
                    className="w-full border p-3 mb-4 rounded"
                    value={role}
                    onChange={(e) =>
                        setRole(e.target.value)
                    }
                >

                    <option value="member">
                        Member
                    </option>

                    <option value="trainer">
                        Trainer
                    </option>

                </select>


                <button

                    className="bg-black text-white w-full p-3 rounded"
                >

                    Register

                </button>

            </form>

        </div>
    )
}


export default RegisterPage