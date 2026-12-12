# RAGMind Frontend

React + TypeScript + Vite + Tailwind CSS frontend for RAGMind.

## Prerequisites

- Node.js 22+
- Docker & Docker Compose (optional, for containerized setup)

## Environment Variables

Create a `.env` file in `frontend/` (used by both local runs and `compose.yml`). Include your configuration such as:

```env
VITE_API_URL=http://localhost:8000/api/v1 // your backend API URL
```

## Running Locally

```bash
cd frontend
npm install
npm run dev
```

The app will be available at `http://localhost:5173`.

## Available Scripts

- `npm run dev` — Start the Vite development server
- `npm run build` — Type-check with `tsc -b` and build for production
- `npm run lint` — Run ESLint
- `npm run preview` — Preview the production build locally

## Running with Docker

From the repository root:

```bash
docker compose up --build
```

The frontend will be available at `http://localhost:5173`.
