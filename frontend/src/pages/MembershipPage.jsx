// File Use: This file defines the Membership Plans Page component.
// It allows admins to view, add, edit, and delete membership plans.

import { useEffect, useState } from "react"

import API from "../services/api"

import MainLayout from "../layouts/MainLayout"


const MembershipPage = () => {

    const [plans, setPlans] = useState([])

    const [editId, setEditId] = useState(null)

    const [formData, setFormData] = useState({

        plan_name: "",

        price: "",

        duration_months: ""
    })


        // Function to fetch membership plans from the backend.
    const fetchPlans = async () => {

        try {

            const response = await API.get("/membership-plans")

            setPlans(response.data)

        } catch (error) {

            console.log(error)
        }
    }


    useEffect(() => {

        fetchPlans()

    }, [])


        // Function to add a new membership plan.
    const addPlan = async (e) => {

        e.preventDefault()

        try {

            await API.post(
                "/membership-plans",
                formData
            )

            alert("Membership Plan Added")

            fetchPlans()

            setFormData({

                plan_name: "",

                price: "",

                duration_months: ""
            })

        } catch (error) {

            console.log(error)
        }
    }


        // Function to delete a membership plan.
    const deletePlan = async (id) => {

        try {

            await API.delete(
                `/membership-plans/${id}`
            )

            fetchPlans()

        } catch (error) {

            console.log(error)
        }
    }


        // Function to update an existing membership plan.
    const updatePlan = async (id) => {

        try {

            await API.put(

                `/membership-plans/${id}`,

                formData
            )

            alert("Membership Updated")

            fetchPlans()

            setEditId(null)

        } catch (error) {

            console.log(error)
        }
    }


    return (

        <MainLayout>

            <h1 className="text-4xl font-bold mb-6">

                Membership Plans

            </h1>


            <form

                onSubmit={(e) => {

                    e.preventDefault()

                    if (editId) {

                        updatePlan(editId)

                    } else {

                        addPlan(e)
                    }
                }}

                className="bg-white p-6 rounded-xl shadow mb-8"
            >

                <div className="grid grid-cols-3 gap-4">

                    <input
                        type="text"
                        placeholder="Plan Name"
                        className="border p-3 rounded"
                        value={formData.plan_name}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                plan_name: e.target.value
                            })
                        }
                    />


                    <input
                        type="number"
                        placeholder="Price"
                        className="border p-3 rounded"
                        value={formData.price}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                price: e.target.value
                            })
                        }
                    />


                    <input
                        type="number"
                        placeholder="Duration Months"
                        className="border p-3 rounded"
                        value={formData.duration_months}
                        onChange={(e) =>
                            setFormData({
                                ...formData,
                                duration_months:
                                    e.target.value
                            })
                        }
                    />

                </div>


                <button
                    className="bg-black text-white px-6 py-3 rounded mt-4"
                >

                    {editId
                        ? "Update Plan"
                        : "Add Plan"}

                </button>

            </form>


            <table className="w-full bg-white rounded-xl shadow">

                <thead>

                    <tr className="border-b">

                        <th className="p-4 text-left">
                            ID
                        </th>

                        <th className="p-4 text-left">
                            Plan Name
                        </th>

                        <th className="p-4 text-left">
                            Price
                        </th>

                        <th className="p-4 text-left">
                            Duration
                        </th>

                        <th className="p-4 text-left">
                            Action
                        </th>

                    </tr>

                </thead>


                <tbody>

                    {plans.map((plan) => (

                        <tr
                            key={plan.id}
                            className="border-b"
                        >

                            <td className="p-4">
                                {plan.id}
                            </td>

                            <td className="p-4">
                                {plan.plan_name}
                            </td>

                            <td className="p-4">
                                ₹ {plan.price}
                            </td>

                            <td className="p-4">
                                {plan.duration_months} Months
                            </td>


                            <td className="p-4 flex gap-2">

                                <button

                                    className="bg-blue-500 text-white px-4 py-2 rounded"

                                    onClick={() => {

                                        setEditId(plan.id)

                                        setFormData({

                                            plan_name:
                                                plan.plan_name,

                                            price:
                                                plan.price,

                                            duration_months:
                                                plan.duration_months
                                        })
                                    }}
                                >

                                    Edit

                                </button>


                                <button

                                    className="bg-red-500 text-white px-4 py-2 rounded"

                                    onClick={() =>
                                        deletePlan(plan.id)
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


export default MembershipPage