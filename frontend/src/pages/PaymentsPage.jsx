// File Use: This file defines the Payments Page component.
// It fetches and displays a list of payments in a table.

import { useEffect, useState } from "react"

import API from "../services/api"

import MainLayout from "../layouts/MainLayout"


const PaymentsPage = () => {

    const [payments, setPayments] = useState([])


        // Function to fetch payments from the backend.
    const fetchPayments = async () => {

        try {

            const response = await API.get("/payments")

            setPayments(response.data)

        } catch (error) {

            console.log(error)
        }
    }


    useEffect(() => {

        fetchPayments()

    }, [])


    return (

        <MainLayout>

            <h1 className="text-4xl font-bold mb-6">
                Payments
            </h1>


            <table className="w-full bg-white rounded-xl shadow">

                <thead>

                    <tr className="border-b">

                        <th className="p-4 text-left">Member ID</th>
                        <th className="p-4 text-left">Amount</th>
                        <th className="p-4 text-left">Status</th>
                        <th className="p-4 text-left">Payment Date</th>

                    </tr>

                </thead>


                <tbody>

                    {payments.map((payment) => (

                        <tr
                            key={payment.id}
                            className="border-b"
                        >

                            <td className="p-4">
                                {payment.member_id}
                            </td>

                            <td className="p-4">
                                ₹ {payment.amount}
                            </td>

                            <td className="p-4">

                                <span
                                    className={`px-3 py-1 rounded ${payment.status === "Paid"
                                        ? "bg-green-200 text-green-800"
                                        : "bg-red-200 text-red-800"
                                        }`}
                                >
                                    {payment.status}
                                </span>

                            </td>

                            <td className="p-4">

                                {new Date(payment.payment_date).toLocaleDateString()}

                            </td>

                        </tr>
                    ))}

                </tbody>

            </table>

        </MainLayout>
    )
}


export default PaymentsPage 