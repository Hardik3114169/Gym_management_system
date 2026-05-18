// File Use: This file defines the Trainers Page component.
// It allows admins to view, add, edit, and delete trainers.

import { useEffect, useState } from "react"

import API from "../services/api"

import MainLayout from "../layouts/MainLayout"


const TrainersPage = () => {

    const [trainers, setTrainers] = useState([])

    const [editId, setEditId] = useState(null)

    const [formData, setFormData] = useState({

        name: "",

        specialization: "",

        phone: ""
    })


        // Function to fetch trainers from the backend.
    const fetchTrainers = async () => {

        try {

            const response = await API.get("/trainers")

            setTrainers(response.data)

        } catch (error) {

            console.log(error)
        }
    }


    useEffect(() => {

        fetchTrainers()

    }, [])


        // Function to add a new trainer.
    const addTrainer = async (e) => {

        e.preventDefault()

        try {

            await API.post(
                "/trainers",
                formData
            )

            alert("Trainer Added")

            fetchTrainers()

            setFormData({

                name: "",

                specialization: "",

                phone: ""
            })

        } catch (error) {

            console.log(error)
        }
    }


        // Function to delete a trainer.
    const deleteTrainer = async (id) => {

        try {

            await API.delete(`/trainers/${id}`)

            fetchTrainers()

        } catch (error) {

            console.log(error)
        }
    }


        // Function to update an existing trainer's information.
    const updateTrainer = async (id) => {

        try {

            await API.put(

                `/trainers/${id}`,

                formData
            )

            alert("Trainer Updated")

            fetchTrainers()

            setEditId(null)

        } catch (error) {

            console.log(error)
        }
    }


    return (

        <MainLayout>

            <h1 className="text-4xl font-bold mb-6">

                Trainers

            </h1>


            <form

                onSubmit={(e) => {

                    e.preventDefault()

                    if (editId) {

                        updateTrainer(editId)

                    } else {

                        addTrainer(e)
                    }
                }}

                className="bg-white p-6 rounded-xl shadow mb-8"
            >

                <div className="grid grid-cols-3 gap-4">

                    <input
                        type="text"
                        placeholder="Trainer Name"
                        className="border p-3 rounded"
                        value={formData.name}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                name: e.target.value
                            })
                        }
                    />


                    <input
                        type="text"
                        placeholder="Specialization"
                        className="border p-3 rounded"
                        value={formData.specialization}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                specialization:
                                    e.target.value
                            })
                        }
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
                    />

                </div>


                <button
                    className="bg-black text-white px-6 py-3 rounded mt-4"
                >

                    {editId
                        ? "Update Trainer"
                        : "Add Trainer"}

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
                            Specialization
                        </th>

                        <th className="p-4 text-left">
                            Phone
                        </th>

                        <th className="p-4 text-left">
                            Action
                        </th>

                    </tr>

                </thead>


                <tbody>

                    {trainers.map((trainer) => (

                        <tr
                            key={trainer.id}
                            className="border-b"
                        >

                            <td className="p-4">
                                {trainer.id}
                            </td>

                            <td className="p-4">
                                {trainer.name}
                            </td>

                            <td className="p-4">
                                {trainer.specialization}
                            </td>

                            <td className="p-4">
                                {trainer.phone}
                            </td>


                            <td className="p-4 flex gap-2">

                                <button

                                    className="bg-blue-500 text-white px-4 py-2 rounded"

                                    onClick={() => {

                                        setEditId(trainer.id)

                                        setFormData({

                                            name: trainer.name,

                                            specialization:
                                                trainer.specialization,

                                            phone: trainer.phone
                                        })
                                    }}
                                >

                                    Edit

                                </button>


                                <button

                                    className="bg-red-500 text-white px-4 py-2 rounded"

                                    onClick={() =>
                                        deleteTrainer(trainer.id)
                                    }
                                >

                                    Delete

                                </button>

                            </td>

                        </tr>
                    ))}

                </tbody>

            </table>

        </MainLayout>
    )
}


export default TrainersPage