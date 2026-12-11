# ==========================================
# ETAPA 1: Compilación con Nuitka
# ==========================================
FROM python:3.12-slim-trixie AS builder

RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    g++ \
    patchelf \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /build

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt nuitka

COPY . .

# IMPORTANTE: Cambia "main.py" al final si tu archivo principal se llama distinto
RUN python -m nuitka \
	--standalone \
	--onefile \
	--follow-imports \
	--include-package=pydantic \
	--include-package=pydantic_settings \
	--include-package=uvicorn \
	--include-package=sqlalchemy \
	--output-filename=intercambios_app \
	src/main.py

# ==========================================
# ETAPA 2: Imagen final limpia (Sin código .py)
# ==========================================
FROM debian:trixie-slim 

WORKDIR /app

COPY --from=builder /build/intercambios_app /app/intercambios_app
RUN mkdir -p /app/src
COPY src/appsettings.json /app/src/appsettings.json

EXPOSE 8000

CMD ["./intercambios_app"]
