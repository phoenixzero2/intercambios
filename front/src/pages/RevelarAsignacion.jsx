import { useEffect, useState, useRef } from "react";
import { useParams, useSearchParams } from "react-router-dom";

export default function RevelarAsignacion() {
  const { id_intercambio, id_participante } = useParams();
  const [searchParams] = useSearchParams();
  const creador = searchParams.get("creador");

  const [asignacion, setAsignacion] = useState(null);
  const [cargando, setCargando] = useState(true);
  const [error, setError] = useState(null);
  const [oculto, setOculto] = useState(false); // 1. Nuevo estado para ocultar el nombre

  const yaEjecutado = useRef(false);

  useEffect(() => {
    if (yaEjecutado.current) return;
    yaEjecutado.current = true;

    const revelarAsignacion = async () => {
      if (!creador) {
        setError("Falta el parámetro 'creador' en la URL.");
        setCargando(false);
        return;
      }

      try {
		const { protocol, hostname } = window.location;
        const endpoint = `${protocol}//${hostname}:8000/api/intercambios/${id_intercambio}/participantes/${id_participante}/asignaciones/revelar`;

        const response = await fetch(endpoint, {
          method: "PATCH",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            creador: creador,
          }),
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          throw new Error(errorData.detail || `Error HTTP: ${response.status}`);
        }

        const data = await response.json();
        setAsignacion(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setCargando(false);
      }
    };

    revelarAsignacion();
  }, [id_intercambio, id_participante, creador]);

  // 2. Temporizador de 20 segundos (20,000 ms) una vez que llega la asignación
  useEffect(() => {
    if (!asignacion) return;

    const temporizador = setTimeout(() => {
      setOculto(true);
      setAsignacion(null); // Borra el nombre del estado por seguridad
    }, 20000);

    // Limpia el temporizador si el usuario sale de la página antes de los 20s
    return () => clearTimeout(temporizador);
  }, [asignacion]);

  if (cargando) return <p style={{ padding: "2rem" }}>Revelando asignación...</p>;
  if (error) return <p style={{ padding: "2rem", color: "red" }}>Error: {error}</p>;

  // 3. Vista cuando ya pasaron los 20 segundos
  if (oculto) {
    return (
      <div style={{ padding: "2rem", textAlign: "center" }}>
        <h2>Tiempo agotado</h2>
        <p>Por privacidad, el nombre de tu amigo secreto se ha ocultado.</p>
      </div>
    );
  }

  return (
    <div style={{ padding: "2rem", textAlign: "center" }}>
      <h1>¡Resultado del Intercambio!</h1>
      <p>La persona asignada es:</p>
      <h2>{asignacion?.nombre || asignacion?.asignado_a || JSON.stringify(asignacion)}</h2>
      <p style={{ color: "gray", fontSize: "0.9rem" }}>
        Este resultado se ocultará automáticamente en 20 segundos.
      </p>
    </div>
  );
}
