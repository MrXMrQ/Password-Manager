# Password Manager

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![Svelte](https://img.shields.io/badge/SvelteKit-FF3E00?style=flat-square&logo=svelte&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-blue?style=flat-square)

Password manager for your own server, built with Flask and SvelteKit.

> [!NOTE]
> Finished side project from 2026. It works as it is, but it has not been security audited.

---

## About

I wanted a password manager where the data stays on my own hardware. This project was my first time building a full stack app with authentication, encrypted storage and a Docker deployment. Along the way I learned how JWT sessions, password hashing and symmetric encryption fit together.

*Built to learn, not to compete. Mature and audited password managers already exist and are the better choice for real use. This project is not meant to replace them.*

---

## Features

- Account registration and login with JWT sessions and a visible session timer
- Stored passwords encrypted on the server with Fernet (AES)
- Login passwords hashed, email addresses stored only as HMAC
- Add, edit, delete and search entries
- Import existing passwords from a CSV file
- Built in password generator
- Light and dark theme

---

## Tech

Python 3.11 · Flask · SQLAlchemy · SQLite · SvelteKit (Svelte 5, TypeScript) · Docker Compose

---

## Getting Started

### Run with Docker

1. Clone the repository

   ```bash
   git clone https://github.com/MrXMrQ/Password-Manager.git
   cd Password-Manager
   ```

2. Fill in the values in `docker-compose.yml` (see [Configuration](#configuration))
3. Start it

   ```bash
   docker compose up -d --build
   ```

→ Frontend: `http://<server-ip>:3000`
→ API: `http://<server-ip>:5000`

### Local Development

Requires Python 3.11+ and Node.js 20+.

```bash
cp .env.example .env            # fill in all values
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python server.py                # API on :5000

cd app && npm install
npm run dev                     # frontend on :5173
```

---

## Configuration

| Variable | Purpose | How to generate |
|---|---|---|
| `SECRET_FLASK_KEY` | Flask session secret | `openssl rand -hex 32` |
| `SECRET_JWT_KEY` | JWT signing secret | `openssl rand -hex 32` |
| `ENCRYPTION_KEY` | Fernet key for stored passwords | `python3 -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"` |
| `PUBLIC_API_URL` | URL the browser uses to reach the API | e.g. `http://192.168.1.100:5000` |

> [!WARNING]
> If you lose `ENCRYPTION_KEY`, all stored passwords are lost. Run it behind HTTPS if it is reachable from outside your network.

---

## Project Structure

```
server.py           Flask API (auth, CRUD, CSV import)
app/                SvelteKit frontend
documentation/      notes on frontend and server
docker-compose.yml  deployment
```

---

## Status

| Area | State | Note |
|---|---|---|
| Core features | ✓ Done | Accounts, encrypted storage, CSV import, generator |
| Deployment | ✓ Done | Docker Compose |
| Security audit | ✗ Not done | Use at your own risk |
| Browser extension, autofill | ✗ Not planned | Out of scope for this project |
| Development | ✓ Finished | No new features planned |

---

## Screenshots

<p align="center">
  <img src="docs/login-search.gif" alt="Sign in, reveal a password and search by website" width="100%">
</p>

| Password generator | Add an entry, light and dark theme |
|---|---|
| ![Password generator](docs/generator.gif) | ![Add an entry](docs/add-entry.gif) |

| Sign in | Password list |
|---|---|
| ![Sign in](docs/login.png) | ![Password list](docs/dashboard.png) |
| **Light theme** | **Edit entry** |
| ![Light theme](docs/dashboard-light.png) | ![Edit entry](docs/edit.png) |
| **Generator** | **CSV import** |
| ![Generator](docs/generator.png) | ![CSV import](docs/csv-import.png) |

> All entries in the screenshots are demo data.

---

## License

[MIT](LICENSE) © 2026 MrXMrQ
