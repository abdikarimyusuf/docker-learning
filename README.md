# 🚀 Flask-Redis-App & Multi-Stage Docker Compose

Containerized a Flask web application with Redis using Docker Compose and a multi-stage Dockerfile for lightweight, production-ready images.

---

## 📦 Project Structure

### Application Setup

- `app/app.py` → Flask web server
- `templates/index.html` → Front-end HTML
- `requirements.txt` → Python dependencies

### Containerization

- `Dockerfile` → Multi-stage build (Builder + Runtime)
- `docker-compose.yml` → Multi-container orchestration
- `redis_data (volume)` → Persistent Redis storage

---

## ⚠️ Initial Problem

- Large Docker image size during builds
- Repeated dependency installations
- Flask container not connecting to Redis initially

_Reason: The build process included unnecessary files and dependencies, and Redis was not networked properly._

---

## 🛠️ Solution: Multi-Stage Build & Docker Compose Networking

### Multi-Stage Dockerfile

**Stage 1 – Builder**
- Installs dependencies inside a temporary container.
- Avoids polluting the final image.

**Stage 2 – Runtime**
- Copies only the built files and installed libraries.
- Produces a smaller, faster image.


---

### Docker Compose Integration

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


---

## 🔎 Verification

- `docker ps` → Check both containers are running
- `docker logs web` → View Flask app logs
- `docker exec -it redis redis-cli` → Inspect Redis data
- `curl http://localhost:5002/count` → Verify visit counter works

---

## 🏆 Key Learnings

- Multi-stage Docker builds create smaller, faster, and more secure images.
- Docker Compose simplifies multi-container management.
- Networking and dependencies can be orchestrated automatically.
- Volumes ensure data persistence for Redis.
- Combining Flask and Redis builds the foundation for scalable microservices.

---

## 🌟 Author

**Abdikarim Yusuf**  
DevOps Enthusiast | Cloud Learner | Automation Lover  
[LinkedIn](#) | [GitHub](#)




