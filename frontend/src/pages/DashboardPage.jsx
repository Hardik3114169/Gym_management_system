// File Use: This file defines the Dashboard Page component.
// It fetches and displays statistics like total members, revenue, etc.

import { useEffect, useState } from "react"
import API from "../services/api"
import MainLayout from "../layouts/MainLayout"

function DashboardPage() {
    const [stats, setStats] = useState({
        total_members: 0,
        total_revenue: 0,
        active_memberships: 0,
        pending_payments: 0,
        today_attendance: 0
    })

        // Fetch dashboard stats when the component loads.
    useEffect(() => {
        const fetchStats = async () => {
            try {
                const response = await API.get("/dashboard/stats")
                setStats(response.data)
            } catch (error) {
                console.error("Failed to fetch dashboard stats:", error)
            }
        }
        fetchStats()
    }, [])

    return (
        <MainLayout>
            <div className="p-6">

                <h1 className="text-3xl font-bold mb-6">
                    AI Gym Dashboard
                </h1>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">


                    <div className="bg-white rounded-2xl shadow p-6">

                        <h2 className="text-lg font-semibold text-gray-600">
                            Total Members
                        </h2>

                        <p className="text-4xl font-bold mt-4">
                            {stats.total_members}
                        </p>
                    </div>


                    <div className="bg-white rounded-2xl shadow p-6">

                        <h2 className="text-lg font-semibold text-gray-600">
                            Revenue
                        </h2>

                        <p className="text-4xl font-bold mt-4">
                            ₹ {stats.total_revenue}
                        </p>
                    </div>


                    <div className="bg-white rounded-2xl shadow p-6">

                        <h2 className="text-lg font-semibold text-gray-600">
                            Active Memberships
                        </h2>

                        <p className="text-4xl font-bold mt-4">
                            {stats.active_memberships}
                        </p>
                    </div>


                    <div className="bg-white rounded-2xl shadow p-6">

                        <h2 className="text-lg font-semibold text-gray-600">
                            Pending Payments
                        </h2>

                        <p className="text-4xl font-bold mt-4 text-red-500">
                            {stats.pending_payments}
                        </p>
                    </div>


                    <div className="bg-white rounded-2xl shadow p-6">

                        <h2 className="text-lg font-semibold text-gray-600">
                            Today's Attendance
                        </h2>

                        <p className="text-4xl font-bold mt-4 text-green-600">
                            {stats.today_attendance}
                        </p>
                    </div>

                </div>

            </div >
        </MainLayout>
    )
}


export default DashboardPage