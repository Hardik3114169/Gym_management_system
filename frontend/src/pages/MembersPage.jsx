// File Use: This file defines the Members Page component.
// It allows admins to view, add, edit, and delete members, and manage their face images and QR codes.

import { useEffect, useState } from "react"

import API from "../services/api"

import MainLayout from "../layouts/MainLayout"


const MembersPage = () => {

    const [members, setMembers] = useState([])

    const [editId, setEditId] = useState(null)
    const [selectedQR, setSelectedQR] = useState(null)

    const [faceImage, setFaceImage] = useState(null)

    const [formData, setFormData] = useState({
        name: "",
        phone: "",
        age: "",
        email: "",
        password: "",
        role: "member",
        trainer_name: "",
        membership_plan_name: "",
        membership_start_date: "",
        payment_amount: "",
        payment_method: ""
    })


        // Function to fetch members from the backend.
    const fetchMembers = async () => {

        try {

            const response = await API.get("/members")
            console.log(response.data)

            setMembers(response.data || [])

        } catch (error) {

            console.log(error)
        }
    }


    useEffect(() => {

        fetchMembers()

    }, [])


        // Function to add a new member.
    const addMember = async (e) => {

        e.preventDefault()

        try {

            const data = new FormData()

            Object.keys(formData).forEach((key) => {

                data.append(key, formData[key])
            })

            data.append("face_image", faceImage)

            await API.post(

                "/members",

                data,

                {
                    headers: {
                        "Content-Type": "multipart/form-data"
                    }
                }
            )

            alert("Member Added")

            fetchMembers()

            setFormData({
                name: "",
                phone: "",
                age: "",
                email: "",
                password: "",
                role: "member",
                trainer_name: "",
                membership_plan_name: "",
                membership_start_date: "",
                payment_amount: "",
                payment_method: ""
            })

        } catch (error) {

            console.log(error)
        }
    }


    const deleteMember = async (id) => {

        try {

            await API.delete(`/members/${id}`)

            fetchMembers()

        } catch (error) {

            console.log(error)
        }
    }

    const updateMember = async (id) => {

        try {

            await API.put(

                `/members/${id}`,

                formData
            )

            alert("Member Updated")

            fetchMembers()

            setEditId(null)

        } catch (error) {

            console.log(error)
        }
    }

    return (

        <MainLayout>

            <h1 className="text-4xl font-bold mb-6">

                Members

            </h1>


            <form
                onSubmit={(e) => {

                    e.preventDefault()

                    if (editId) {

                        updateMember(editId)

                    } else {

                        addMember(e)
                    }
                }}
                className="bg-white p-6 rounded-xl shadow mb-8"
            >

                <div className="grid grid-cols-2 gap-4">

                    <input
                        type="text"
                        placeholder="Name"
                        className="border p-3 rounded"
                        value={formData.name}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                name: e.target.value
                            })
                        }
                        required
                    />


                    <input
                        type="number"
                        placeholder="Age"
                        className="border p-3 rounded"
                        value={formData.age}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                age: e.target.value
                            })
                        }
                        required
                    />


                    <input
                        type="text"
                        placeholder="Phone"
                        className="border p-3 rounded"
                        value={formData.phone}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                phone: e.target.value
                            })
                        }
                        required
                    />

                    <input
                        type="email"
                        placeholder="Email"
                        className="border p-3 rounded"
                        value={formData.email}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                email: e.target.value
                            })
                        }
                        required
                    />

                    <input
                        type="password"
                        placeholder="Password"
                        className="border p-3 rounded"
                        value={formData.password}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                password: e.target.value
                            })
                        }
                        required
                    />

                    <select
                        className="border p-3 rounded"
                        value={formData.role}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                role: e.target.value
                            })
                        }
                        required
                    >
                        <option value="member">Member</option>
                        <option value="trainer">Trainer</option>
                    </select>


                    <input
                        type="text"
                        placeholder="Trainer Name"
                        className="border p-3 rounded"
                        value={formData.trainer_name}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                trainer_name: e.target.value
                            })
                        }
                    />

                    <input
                        type="text"
                        placeholder="Membership Plan"
                        className="border p-3 rounded"
                        value={formData.membership_plan_name}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                membership_plan_name: e.target.value
                            })
                        }
                    />
                    <input
                        type="date"
                        className="border p-3 rounded"
                        value={formData.membership_start_date}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                membership_start_date: e.target.value
                            })
                        }
                    />
                    <input
                        type="number"
                        placeholder="Payment Amount"
                        className="border p-3 rounded"
                        value={formData.payment_amount}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                payment_amount: e.target.value
                            })
                        }
                    />

                    <input
                        type="text"
                        placeholder="Payment Method"
                        className="border p-3 rounded"
                        value={formData.payment_method}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                payment_method: e.target.value
                            })
                        }
                    />

                    <input

                        type="file"

                        accept="image/*"

                        className="border p-3 rounded"

                        onChange={(e) =>
                            setFaceImage(e.target.files[0])
                        }
                    />
                </div>


                <button
                    type="submit"
                    className="bg-black text-white px-6 py-3 rounded mt-4"
                >
                    {editId ? "Update Member" : "Add Member"}
                </button>

            </form>


            <table className="w-full bg-white rounded-xl shadow">

                <thead>

                    <tr className="border-b">

                        <th className="p-4 text-left">
                            ID
                        </th>

                        <th className="p-4 text-left">
                            Name
                        </th>

                        <th className="p-4 text-left">
                            Age
                        </th>

                        <th className="p-4 text-left">
                            Phone
                        </th>

                        <th className="p-4 text-left">
                            Email
                        </th>

                        <th className="p-4 text-left">
                            Trainer
                        </th>

                        <th className="p-4 text-left">
                            Membership
                        </th>

                        <th className="p-4 text-left">
                            End Date
                        </th>

                        <th className="p-4 text-left">
                            Payment
                        </th>

                        <th className="p-4 text-left">
                            Action
                        </th>

                    </tr>

                </thead>


                <tbody>

                    {members.map((member) => (

                        <tr
                            key={member.id}
                            className="border-b"
                        >

                            <td className="p-4">
                                {member.id}
                            </td>

                            <td className="p-4">
                                {member.name}
                            </td>

                            <td className="p-4">
                                {member.age}
                            </td>

                            <td className="p-4">
                                {member.phone}
                            </td>

                            <td className="p-4">
                                {member.email || "N/A"}
                            </td>

                            <td className="p-4">
                                {member.trainer_name}
                            </td>

                            <td className="p-4">
                                {member.membership_plan_name}
                            </td>

                            <td className="p-4">
                                {member.membership_end_date || "N/A"}
                            </td>

                            <td className="p-4">
                                ₹ {member.payment_amount}
                            </td>


                            <td className="p-4 flex gap-2">

                                <button

                                    className="bg-blue-500 text-white px-4 py-2 rounded"

                                    onClick={() => {

                                        setEditId(member.id)

                                        setFormData({

                                            name: member.name,

                                            phone: member.phone,

                                            age: member.age,

                                            trainer_name: member.trainer_name || "",

                                            membership_plan_name:
                                                member.membership_plan_name || "",

                                            membership_start_date:
                                                member.membership_start_date
                                                    ?.split("T")[0] || "",

                                            payment_amount:
                                                member.payment_amount || "",

                                            payment_method:
                                                member.payment_method || ""
                                        })
                                    }}
                                >

                                    Edit

                                </button>

                                <button

                                    onClick={() =>
                                        setSelectedQR(member.qr_code)
                                    }

                                    className="bg-black text-white px-4 py-2 rounded"
                                >

                                    Show QR

                                </button>



                                <button

                                    className="bg-red-500 text-white px-4 py-2 rounded"

                                    onClick={() =>
                                        deleteMember(member.id)
                                    }
                                >

                                    Delete

                                </button>

                            </td>

                        </tr>
                    ))}

                </tbody>

            </table>
            {selectedQR && (

                <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50">

                    <div className="bg-white p-6 rounded-xl shadow-xl">

                        <img

                            src={selectedQR}

                            alt="QR Code"

                            className="w-64 h-64"
                        />

                        <button

                            onClick={() =>
                                setSelectedQR(null)
                            }

                            className="bg-red-500 text-white px-4 py-2 mt-4 rounded w-full"
                        >

                            Close

                        </button>

                    </div>

                </div>
            )}
        </MainLayout>
    )
}


export default MembersPage