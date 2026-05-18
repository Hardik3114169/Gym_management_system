// File Use: This file defines the Attendance Page component.
// It allows users to view attendance history and mark attendance via face recognition.

import MainLayout from "../layouts/MainLayout"
import { useState, useEffect } from "react"
import API from "../services/api"


const AttendancePage = () => {

    const [attendance, setAttendance] = useState([])
    const [loading, setLoading] = useState(true)
    const [user, setUser] = useState(null)
    const [stream, setStream] = useState(null)

    const today = new Date().toLocaleDateString('en-CA')

        // Function to fetch attendance records from the backend.
    const fetchAttendance = async () => {
        try {
            const response = await API.get("/attendance")
            setAttendance(response.data)
        } catch (error) {
            console.log(error)
        } finally {
            setLoading(false)
        }
    }

    useEffect(() => {
        fetchAttendance()
        const fetchUser = async () => {
            try {
                const response = await API.get("/me")
                setUser(response.data)
            } catch (error) {
                console.log(error)
            }
        }
        fetchUser()
    }, [])

    const todayRecords = attendance.filter(
        (a) => a.date === today
    )

    const historyRecords = attendance.filter(
        (a) => a.date !== today
    )

    const formatTime = (dt) => {
        if (!dt) return "—"
        return new Date(dt).toLocaleTimeString([], {
            hour: "2-digit",
            minute: "2-digit"
        })
    }

    return (

        <MainLayout>

            <h1 className="text-4xl font-bold mb-8">
                Attendance
            </h1>

            {user && (user.role === "member" || user.role === "trainer") && (
                <div className="bg-white rounded-xl shadow p-6 mb-8">
                    <h2 className="text-2xl font-bold mb-4">Mark Your Attendance</h2>
                    <div className="flex flex-col gap-4 items-center">
                        <div className="relative w-64 h-64 bg-gray-100 rounded-lg overflow-hidden">
                            <video
                                id="video"
                                className="w-full h-full object-cover"
                                autoPlay
                                playsInline
                            ></video>
                            <canvas id="canvas" className="hidden" width="640" height="480"></canvas>
                        </div>
                        <div className="flex gap-4">
                            <button
                                className="bg-black text-white px-4 py-2 rounded"
                                onClick={async () => {
                                    try {
                                        const str = await navigator.mediaDevices.getUserMedia({ video: true })
                                        document.getElementById("video").srcObject = str
                                        setStream(str)
                                    } catch (err) {
                                        console.error(err)
                                        alert("Could not access camera")
                                    }
                                }}
                            >
                                Start Camera
                            </button>
                            <button
                                className="bg-blue-500 text-white px-4 py-2 rounded"
                                onClick={async () => {
                                    const video = document.getElementById("video")
                                    const canvas = document.getElementById("canvas")
                                    const context = canvas.getContext("2d")
                                    context.drawImage(video, 0, 0, 640, 480)
                                    const imageData = canvas.toDataURL("image/jpeg")
                                    
                                    try {
                                        const res = await API.post("/face-attendance", { image: imageData })
                                        alert(res.data.message)
                                        fetchAttendance()
                                        // Stop stream
                                        if (stream) {
                                            stream.getTracks().forEach(track => track.stop())
                                            setStream(null)
                                        }
                                    } catch (err) {
                                        console.error(err)
                                        alert("Error marking attendance")
                                    }
                                }}
                            >
                                Verify Face
                            </button>
                        </div>
                    </div>
                </div>
            )}

            {loading ? (
                <p className="text-gray-500">Loading...</p>
            ) : (
                <>
                    {/* Today's Attendance */}
                    <div className="bg-white rounded-xl shadow p-6 mb-8">

                        <h2 className="text-2xl font-bold mb-4">
                            Today's Attendance
                        </h2>

                        {todayRecords.length === 0 ? (
                            <p className="text-gray-400">No attendance records for today.</p>
                        ) : (
                            <table className="w-full text-left">
                                <thead>
                                    <tr className="bg-gray-100 text-gray-600 text-sm">
                                        <th className="p-3">Member ID</th>
                                        <th className="p-3">Date</th>
                                        <th className="p-3">Check In</th>
                                        <th className="p-3">Check Out</th>
                                        <th className="p-3">Status</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {todayRecords.map((a) => (
                                        <tr key={a.id} className="border-b hover:bg-gray-50">
                                            <td className="p-3">{a.member_id}</td>
                                            <td className="p-3">{a.date}</td>
                                            <td className="p-3 text-green-600 font-medium">
                                                {formatTime(a.check_in_time)}
                                            </td>
                                            <td className="p-3 text-orange-500 font-medium">
                                                {formatTime(a.check_out_time)}
                                            </td>
                                            <td className="p-3">
                                                {a.check_out_time ? (
                                                    <span className="bg-gray-200 text-gray-700 px-2 py-1 rounded text-xs">
                                                        Completed
                                                    </span>
                                                ) : (
                                                    <span className="bg-green-100 text-green-700 px-2 py-1 rounded text-xs">
                                                        Checked In
                                                    </span>
                                                )}
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        )}
                    </div>

                    {/* Attendance History */}
                    <div className="bg-white rounded-xl shadow p-6">

                        <h2 className="text-2xl font-bold mb-4">
                            Attendance History
                        </h2>

                        {historyRecords.length === 0 ? (
                            <p className="text-gray-400">No past attendance records.</p>
                        ) : (
                            <table className="w-full text-left">
                                <thead>
                                    <tr className="bg-gray-100 text-gray-600 text-sm">
                                        <th className="p-3">Member ID</th>
                                        <th className="p-3">Date</th>
                                        <th className="p-3">Check In</th>
                                        <th className="p-3">Check Out</th>
                                        <th className="p-3">Status</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {historyRecords.map((a) => (
                                        <tr key={a.id} className="border-b hover:bg-gray-50">
                                            <td className="p-3">{a.member_id}</td>
                                            <td className="p-3">{a.date}</td>
                                            <td className="p-3 text-green-600 font-medium">
                                                {formatTime(a.check_in_time)}
                                            </td>
                                            <td className="p-3 text-orange-500 font-medium">
                                                {formatTime(a.check_out_time)}
                                            </td>
                                            <td className="p-3">
                                                {a.check_out_time ? (
                                                    <span className="bg-gray-200 text-gray-700 px-2 py-1 rounded text-xs">
                                                        Completed
                                                    </span>
                                                ) : (
                                                    <span className="bg-yellow-100 text-yellow-700 px-2 py-1 rounded text-xs">
                                                        No Checkout
                                                    </span>
                                                )}
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        )}
                    </div>
                </>
            )}
        </MainLayout>
    )
}


export default AttendancePage