// File Use: This file defines the Face Recognition Page component.
// It uses the webcam to capture a face and mark attendance.

import MainLayout from "../layouts/MainLayout"
import Webcam from "react-webcam"
import { useState, useRef } from "react"
import API from "../services/api"

const FaceRecognitionPage = () => {
    const [cameraOpen, setCameraOpen] = useState(false)
    const [statusMessage, setStatusMessage] = useState("")
    const webcamRef = useRef(null)

        // Function to capture image from webcam and send to backend for recognition.
    const captureFace = async () => {
        if (!webcamRef.current) return;
        
        const imageSrc = webcamRef.current.getScreenshot()
        if (!imageSrc) {
            setStatusMessage("Failed to capture image. Please try again.")
            return;
        }

        setStatusMessage("Processing face recognition...")

        try {
            const response = await API.post(
                "/face-attendance",
                {
                    image: imageSrc
                }
            )
            setStatusMessage(response.data.message)
            alert(response.data.message)
        } catch (error) {
            console.log(error)
            setStatusMessage("Error marking attendance. Please check connection.")
        }
    }

    return (
        <MainLayout>
            <div className="max-w-4xl mx-auto">
                <h1 className="text-4xl font-bold mb-6 text-gray-900">
                    Face Recognition Attendance
                </h1>
                
                <div className="bg-white p-8 rounded-2xl shadow-lg border border-gray-100 flex flex-col items-center">
                    <p className="text-gray-600 mb-6 text-center max-w-md">
                        Position yourself clearly in front of the camera and click "Mark Face Attendance" to check in or checkout.
                    </p>

                    {!cameraOpen ? (
                        <button
                            onClick={() => {
                                setCameraOpen(true)
                                setStatusMessage("")
                            }}
                            className="bg-black hover:bg-gray-800 text-white px-8 py-4 rounded-xl font-semibold shadow transition-all"
                        >
                            Open Camera
                        </button>
                    ) : (
                        <div className="w-full flex flex-col items-center gap-6">
                            <div className="relative border-4 border-black rounded-2xl overflow-hidden shadow-md max-w-md w-full aspect-video bg-gray-100">
                                <Webcam
                                    ref={webcamRef}
                                    audio={false}
                                    screenshotFormat="image/jpeg"
                                    className="w-full h-full object-cover"
                                    videoConstraints={{
                                        facingMode: "user"
                                    }}
                                />
                            </div>

                            <div className="flex gap-4">
                                <button
                                    onClick={captureFace}
                                    className="bg-green-600 hover:bg-green-700 text-white px-6 py-3 rounded-xl font-medium transition-all shadow"
                                >
                                    Mark Face Attendance
                                </button>
                                <button
                                    onClick={() => {
                                        setCameraOpen(false)
                                        setStatusMessage("")
                                    }}
                                    className="bg-red-600 hover:bg-red-700 text-white px-6 py-3 rounded-xl font-medium transition-all shadow"
                                >
                                    Close Camera
                                </button>
                            </div>
                        </div>
                    )}

                    {statusMessage && (
                        <div className={`mt-6 p-4 rounded-xl text-center font-medium max-w-md w-full ${
                            statusMessage.includes("successfully") || statusMessage.includes("successful")
                                ? "bg-green-50 text-green-800 border border-green-200"
                                : statusMessage.includes("already")
                                ? "bg-yellow-50 text-yellow-800 border border-yellow-200"
                                : "bg-red-50 text-red-800 border border-red-200"
                        }`}>
                            {statusMessage}
                        </div>
                    )}
                </div>
            </div>
        </MainLayout>
    )
}

export default FaceRecognitionPage