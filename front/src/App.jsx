import { BrowserRouter, Routes, Route } from "react-router-dom";
import RevelarAsignacion from "./pages/RevelarAsignacion";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route
          path="/app/intercambios/:id_intercambio/participantes/:id_participante/generar"
          element={<RevelarAsignacion />}
        />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
