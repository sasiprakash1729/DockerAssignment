# Docker Hands-On Assignment

**Course:** DevOps / Containerization Fundamentals
**Student:** Sasiprakash Rajendhiran

## Folder Structure
- `part1/` - Basic Docker CLI commands and container lifecycle
- `part2/` - Custom images (`static-site` on Nginx Alpine and `flask-app` on Python slim/Alpine)
- `part3/` - Named volumes (`mydata`) and bind mounts (`:ro` and live edits)
- `part4/` - Default vs. user-defined bridge network (`mynet`) and MySQL network isolation
- `part5/` - Docker Compose single-service and multi-container Flask + Redis visit counter

## How to Run Part 5 (Docker Compose)
1. Go to `part5` and copy `.env.example` to `.env`.
2. Set `REDIS_PASSWORD` in `.env` (never commit `.env`).
3. Run `docker compose up -d --build` and open `http://localhost:5000`.
4. Stop and remove containers plus volumes with `docker compose down -v`.
