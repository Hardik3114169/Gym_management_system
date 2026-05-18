// File Use: This file defines the Diet Plans Page component.
// It allows admins and trainers to view, add, edit, and delete diet plans.

import { useEffect, useState } from "react"

import API from "../services/api"

import MainLayout from "../layouts/MainLayout"


const DietPage = () => {

    const [diets, setDiets] = useState([])

    const [editId, setEditId] = useState(null)

    const [formData, setFormData] = useState({

        member_id: "",

        goal: "",

        daily_calories: "",

        meal_plan: ""
    })


        // Function to fetch diet plans from the backend.
    const fetchDiets = async () => {

        try {

            const response = await API.get("/diet-plans")

            setDiets(response.data)

        } catch (error) {

            console.log(error)
        }
    }


    useEffect(() => {

        fetchDiets()

    }, [])


        // Function to add a new diet plan.
    const addDiet = async (e) => {

        e.preventDefault()

        try {

            await API.post(
                "/diet-plans",
                formData
            )

            alert("Diet Plan Added")

            fetchDiets()

            setFormData({
                member_id: "",
                goal: "",
                daily_calories: "",
                meal_plan: ""
            })

        } catch (error) {

            console.log(error)
        }
    }


        // Function to delete a diet plan.
    const deleteDiet = async (id) => {

        try {

            await API.delete(`/diet-plans/${id}`)

            fetchDiets()

        } catch (error) {

            console.log(error)
        }
    }


        // Function to update an existing diet plan.
    const updateDiet = async (id) => {

        try {

            await API.put(

                `/diet-plans/${id}`,

                formData
            )

            alert("Diet Updated")

            fetchDiets()

            setEditId(null)

        } catch (error) {

            console.log(error)
        }
    }


    return (

        <MainLayout>

            <h1 className="text-4xl font-bold mb-6">

                Diet Plans

            </h1>


            <form

                onSubmit={(e) => {

                    e.preventDefault()

                    if (editId) {

                        updateDiet(editId)

                    } else {

                        addDiet(e)
                    }
                }}

                className="bg-white p-6 rounded-xl shadow mb-8"
            >

                <div className="grid grid-cols-3 gap-4">

                    <input
                        type="number"
                        placeholder="Member ID"
                        className="border p-3 rounded"
                        value={formData.member_id}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                member_id: e.target.value
                            })
                        }
                    />


                    <input
                        type="text"
                        placeholder="Goal"
                        className="border p-3 rounded"
                        value={formData.goal}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                goal: e.target.value
                            })
                        }
                    />


                    <input
                        type="number"
                        placeholder="Daily Calories"
                        className="border p-3 rounded"
                        value={formData.daily_calories}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                daily_calories: e.target.value
                            })
                        }
                    />


                    <input
                        type="text"
                        placeholder="Meal Plan"
                        className="border p-3 rounded"
                        value={formData.meal_plan}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                meal_plan: e.target.value
                            })
                        }
                    />

                </div>


                <button
                    className="bg-black text-white px-6 py-3 rounded mt-4"
                >

                    {editId
                        ? "Update Diet"
                        : "Add Diet"}

                </button>

            </form>


            <table className="w-full bg-white rounded-xl shadow">

                <thead>

                    <tr className="border-b">

                        <th className="p-4 text-left">
                            ID
                        </th>

                        <th className="p-4 text-left">
                            Member ID
                        </th>

                        <th className="p-4 text-left">
                            Goal
                        </th>

                        <th className="p-4 text-left">
                            Calories
                        </th>

                        <th className="p-4 text-left">
                            Meal Plan
                        </th>

                        <th className="p-4 text-left">
                            Action
                        </th>

                    </tr>

                </thead>


                <tbody>

                    {diets.map((diet) => (

                        <tr
                            key={diet.id}
                            className="border-b"
                        >

                            <td className="p-4">
                                {diet.id}
                            </td>

                            <td className="p-4">
                                {diet.member_id}
                            </td>

                            <td className="p-4">
                                {diet.goal}
                            </td>

                            <td className="p-4">
                                {diet.daily_calories}
                            </td>

                            <td className="p-4">
                                {diet.meal_plan}
                            </td>


                            <td className="p-4 flex gap-2">

                                <button

                                    className="bg-blue-500 text-white px-4 py-2 rounded"

                                    onClick={() => {

                                        setEditId(diet.id)

                                        setFormData({

                                            member_id: diet.member_id,

                                            goal: diet.goal,

                                            daily_calories:
                                                diet.daily_calories,

                                            meal_plan:
                                                diet.meal_plan
                                        })
                                    }}
                                >

                                    Edit

                                </button>


                                <button

                                    className="bg-red-500 text-white px-4 py-2 rounded"

                                    onClick={() =>
                                        deleteDiet(diet.id)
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


export default DietPage