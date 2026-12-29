# Love Calculator

Enter two names to get a "love score" (just for fun). The last 10 results are shown on the page.

## Build and run
    docker compose up -d --build
Then open http://localhost:5000. Stop with `docker compose down`.

## Volume
Redis saves results to `/data`, which is stored in the named volume `love-data`.
The results remain after `docker compose down`. Using `down -v` deletes them.

## Container communication
Compose puts `web` and `redis` on the same network. The app connects to Redis
using the service name `redis` on port 6379.

## Docker Hub
https://hub.docker.com/r/momoshiki29/love-calculator
