# Password Manager

A self-hosted password manager with a Python/Flask backend and a SvelteKit frontend.

---

## Deployment

### Prerequisites

- [Docker](https://docs.docker.com/get-docker/) and Docker Compose installed on the target machine

### Setup

1. Clone the repository

   ```bash
   git clone <repository-url>
   cd Password-Manager
   ```

2. Open `docker-compose.yml` and fill in the required values

   | Variable | Description | How to generate |
   |---|---|---|
   | `SECRET_FLASK_KEY` | Flask session secret | `openssl rand -hex 32` |
   | `SECRET_JWT_KEY` | JWT signing secret | `openssl rand -hex 32` |
   | `ENCRYPTION_KEY` | Fernet key for encrypting stored passwords | `python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"` |
   | `PUBLIC_API_URL` | URL the browser uses to reach the API | Your server IP or domain + backend port, e.g. `http://192.168.1.100:5000` |

3. Start the application

   ```bash
   docker compose up -d --build
   ```

   The frontend is available at `http://your-server-ip:3000`.
   The backend API is available at `http://your-server-ip:5000`.

### Updating

```bash
git pull
docker compose up -d --build
```

> If `PUBLIC_API_URL` changed, a rebuild is required (`--build`). For changes to secrets only, a restart is sufficient (`docker compose up -d`).

---

## Local Development

### Prerequisites

- Python 3.11+
- Node.js 20+

### Setup

1. Copy the environment template and fill in the values

   ```bash
   cp .env.example .env
   ```

   Open `.env` and set all required values. See the comments in `.env.example` for instructions on generating each value.

2. Install backend dependencies

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r reqirements.txt
   ```

3. Install frontend dependencies

   ```bash
   cd app
   npm install
   ```

4. Start the backend

   ```bash
   # from the project root, with .venv active
   python server.py
   ```

5. Start the frontend dev server

   ```bash
   cd app
   npm run dev
   ```

   The frontend dev server is available at `http://localhost:5173`.
   Set `PUBLIC_API_URL=http://localhost:5000` in your `.env` for local development.