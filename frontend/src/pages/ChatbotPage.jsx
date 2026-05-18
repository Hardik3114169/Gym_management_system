// File Use: This file defines the AI Chatbot Page component.
// It allows users to chat with the AI model and see streaming responses.

import { useState } from "react"



import MainLayout from "../layouts/MainLayout"


const ChatbotPage = () => {

    const [message, setMessage] = useState("")

    const [messages, setMessages] = useState([])


        // Function to send message to AI and handle the streaming response.
    const askAI = async () => {

        try {

            if (!message.trim()) return


            const currentMessage = message


            setMessages((prev) => [

                ...prev,

                {
                    role: "user",
                    content: currentMessage
                },

                {
                    role: "assistant",
                    content: ""
                }
            ])


            setMessage("")


            const response = await fetch(

                `/chatbot-stream?message=${currentMessage}`
            )


            const reader = response.body.getReader()

            const decoder = new TextDecoder()

            let done = false


            while (!done) {

                const result = await reader.read()

                done = result.done


                const chunk = decoder.decode(

                    result.value || new Uint8Array()
                )


                setMessages((prev) => {

                    const updated = [...prev]

                    updated[updated.length - 1].content += chunk

                    return updated
                })
            }

        } catch (error) {

            console.log(error)
        }
    }


    return (

        <MainLayout>

            <h1 className="text-5xl font-bold mb-8">

                AI Gym Chatbot

            </h1>


            <div className="bg-white p-8 rounded-2xl shadow">

                <textarea

                    placeholder="Ask fitness question..."

                    className="w-full border p-4 rounded h-44"

                    value={message}

                    onChange={(e) =>
                        setMessage(e.target.value)
                    }
                />


                <button

                    onClick={askAI}

                    className="bg-black text-white px-8 py-4 rounded mt-6"
                >

                    Ask AI

                </button>


                <div className="mt-8 space-y-4">

                    {messages.map((msg, index) => (

                        <div

                            key={index}

                            className={`p-4 rounded-xl max-w-[80%]

            ${msg.role === "user"

                                    ? "bg-black text-white ml-auto"

                                    : "bg-gray-200 text-black"

                                }`}
                        >

                            <p>

                                {msg.content}

                            </p>

                        </div>
                    ))}
                </div>

            </div>

        </MainLayout>
    )
}


export default ChatbotPage