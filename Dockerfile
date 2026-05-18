# Stage 1: Build Frontend
FROM node:20 AS build-stage
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm install --legacy-peer-deps
COPY frontend/ ./
RUN npm run build

# Stage 2: Run Backend
FROM python:3.11.9 
WORKDIR /app

# Install cmake for dlib and system libraries for OpenCV
RUN apt-get update && apt-get install -y cmake libgl1-mesa-glx libglib2.0-0

COPY requirements.txt ./
RUN pip install --no-cache-dir --default-timeout=1000 -r requirements.txt

# Copy backend files
COPY . .

# Copy built frontend from stage 1
COPY --from=build-stage /app/frontend/dist ./frontend/dist

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
