import {

  BrowserRouter,

  Routes,

  Route

} from "react-router-dom"

import LoginPage from "./pages/LoginPage"
import RegisterPage from "./pages/RegisterPage"
import DashboardPage from "./pages/DashboardPage"
import MembersPage from "./pages/MembersPage"
import TrainersPage from "./pages/TrainersPage"
import AttendancePage from "./pages/AttendancePage"
import DietPlansPage from "./pages/DietPlansPage"
import MembershipPage from "./pages/MembershipPage"
import PaymentsPage from "./pages/PaymentsPage"
import ChatbotPage from "./pages/ChatbotPage"
import FaceRecognitionPage from "./pages/FaceRecognitionPage"
import ProtectedRoute from "./components/ProtectedRoute"




function App() {

  return (

    <BrowserRouter>

      <Routes>

        <Route
          path="/"
          element={<LoginPage />}
        />


        <Route
          path="/register"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <RegisterPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/dashboard"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <DashboardPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/members"
          element={
            <ProtectedRoute allowedRoles={["admin", "trainer"]}>
              <MembersPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/trainers"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <TrainersPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/attendance"
          element={
            <ProtectedRoute allowedRoles={["admin", "trainer"]}>
              <AttendancePage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/diet-plans"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <DietPlansPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/memberships"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <MembershipPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/payments"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <PaymentsPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/chatbot"
          element={
            <ProtectedRoute allowedRoles={["admin", "trainer", "member"]}>
              <ChatbotPage />
            </ProtectedRoute>
          }
        />


        <Route
          path="/face-recognition"
          element={
            <ProtectedRoute allowedRoles={["admin"]}>
              <FaceRecognitionPage />
            </ProtectedRoute>
          }
        />


      </Routes>

    </BrowserRouter>
  )
}


export default App