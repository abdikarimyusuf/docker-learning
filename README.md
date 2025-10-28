🚀 Flask-Redis-App & Multi-Stage-Docker-Compose

Containerized a Flask web application with Redis using Docker Compose and a multi-stage Dockerfile for lightweight, production-ready images.

📦 Project Structure
Phase 1: Application Setup

app/app.py → Flask web server

templates/index.html → Front-end HTML

requirements.txt → Python dependencies

Phase 2: Containerization

Dockerfile → Multi-stage build (Builder + Runtime)

docker-compose.yml → Multi-container orchestration

redis_data (volume) → Persistent Redis storage

⚠️ Initial Problem

Large Docker image size during builds

Repeated dependency installations

Flask container not connecting to Redis initially

Reason: The build process included unnecessary files and dependencies, and Redis was not networked properly.

🛠️ Solution: Multi-Stage Build & Docker Compose Networking
🚀 Deployment Phases
Phase 1 – Multi-Stage Dockerfile
Stage 1 – Builder

Installs dependencies inside a temporary container.

Avoids polluting the final image.

Stage 2 – Runtime

Copies only the built files and installed libraries.

Produces a smaller, faster image.

# ---------- Stage 1: Builder ----------
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# ---------- Stage 2: Final Image ----------
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH
COPY . .
EXPOSE 5002
CMD ["python", "app/app.py"]

Phase 2 – Docker Compose Integration

Manages both containers (Flask & Redis) with one command.

version: '3.9'

services:
  web:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "5002:5002"
    volumes:
      - .:/app
    depends_on:
      - redis
    networks:
      - mynetwork

  redis:
    image: redis:7.0
    container_name: redis
    volumes:
      - redis_data:/data
    ports:
      - "6379:6379"

volumes:
  redis_data:

networks:
  mynetwork:

✅ Final Workflow
Step	Description
docker compose up --build	Builds & starts both containers
Flask (web)	Serves app at port 5002
Redis (db)	Stores visit counts persistently
Shared network	Enables Flask ↔ Redis communication
/count endpoint	Increments visit counter in Redis
🧠 Behind the Scenes

When running docker compose up --build:

Docker Compose checks if the web image exists locally.

If not, it builds it using the multi-stage Dockerfile.

Redis is pulled directly from Docker Hub.

A bridge network (mynetwork) is created automatically.

Flask connects to Redis using the hostname redis.

Containers run in isolation but communicate over the shared network.

🧑‍💻 How to Use
🔹 Build & Start the App
docker compose up --build

🔹 Visit

Home page: http://localhost:5002

Counter page: http://localhost:5002/count

🔹 Stop & Remove Containers
docker compose down

🔹 Clean Up Unused Data
docker system prune -a --volumes

🔎 Verification

docker ps → Check both containers are running

docker logs web → View Flask app logs

docker exec -it redis redis-cli → Inspect Redis data

curl http://localhost:5002/count → Verify visit counter works

🏆 Key Learnings

Multi-stage Docker builds create smaller, faster, and more secure images.

Docker Compose simplifies multi-container management.

Networking and dependencies can be orchestrated automatically.

Volumes ensure data persistence for Redis.

Combining Flask and Redis builds the foundation for scalable microservices.

🌟 Author

Abdikarim Yusuf
DevOps Enthusiast | Cloud Learner | Automation Lover
LinkedIn
 | GitHub
