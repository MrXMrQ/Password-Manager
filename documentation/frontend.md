# Frontend Documentation

Built with SvelteKit 2, Svelte 5 (runes mode), and TypeScript. Bundled with Vite and served via a Node.js adapter in production.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| SvelteKit 2 | Framework and routing |
| Svelte 5 (runes) | Reactivity (`$state`, `$props`, `$derived`) |
| TypeScript | Type safety |
| Vite | Build tool |
| `@sveltejs/adapter-node` | Production Node.js server |

---

## Routes

| Path | Description |
|---|---|
| `/` | Redirects to `/login` |
| `/login` | Login form |
| `/register` | Registration form |
| `/dashboard` | Main application view (protected) |

Authentication state is checked client-side via `localStorage`. If no token is found, the dashboard redirects back to `/login`.

---

## Pages

### Login (`/login`)

Email and password form. On success, the JWT token and email are written to `localStorage` and the user is redirected to `/dashboard`.

### Register (`/register`)

Registration form with the same fields. On success, redirects to `/login`.

### Dashboard (`/dashboard`)

The main view after login. Composed of:
- **Banner** — top bar with all global controls
- **Navbar** — tab navigation between views

The dashboard has two tabs:
1. **Password List** — view, search, add, edit, delete, and export passwords
2. **Password Generator** — generate a new random password

---

## Components

### Banner

The top bar rendered on the dashboard. Contains:

- **Searchbar** — filters the password list in real time via `searchStore`
- **Timer** — counts down to JWT expiry and logs the user out automatically
- **CSV Upload** — opens a file picker, parses the selected CSV, and sends it to `POST /upload-csv`
- **Account Menu** — shows the current user email, logout button, and delete account option
- **Theme Toggle** — switches between light and dark mode
- **Print / Export** — fetches all passwords and opens a formatted print dialog

### Password List

Displays all stored passwords as a list. Each item shows website, username, and a masked password with a reveal toggle.

Actions per item:
- **Copy password** to clipboard
- **Edit** — opens `EditPasswordModal`
- **Delete** — sends `DELETE /remove-password` and refreshes the list

### Password Adder

Inline form to add a new entry. Calls `POST /add-password` and triggers a list refresh via `passwordRefreshStore`.

### Edit Password Modal

Overlay form that pre-fills the selected entry's fields. Calls `PATCH /edit-password` on submit.

### Password Generator

Configurable random password generator.

| Option | Default |
|---|---|
| Length | 16 |
| Uppercase | on |
| Lowercase | on |
| Numbers | on |
| Symbols | on |

Generation uses `window.crypto.getRandomValues` — no `Math.random()`. Each active character set guarantees at least one character in the result. The remaining characters are filled randomly and the result is shuffled.

---

## State Management

Global state is managed with Svelte stores.

| Store | File | Purpose |
|---|---|---|
| `userStore` | `lib/userStore.ts` | Holds the current user's email. Initialized from `localStorage` on load. |
| `theme` | `lib/themeStore.ts` | Light/dark mode. Reads from `localStorage`, falls back to `prefers-color-scheme`. |
| `activeTab` | `lib/activeTabStore.ts` | Tracks the active dashboard tab (0 = list, 1 = generator). |
| `searchStore` | `lib/searchStore.ts` | Shared search query string between Searchbar and PasswordList. |
| `passwordRefreshStore` | `lib/passwordRefreshStore.ts` | Incrementing counter — components subscribe and re-fetch when it changes. |

---

## Authentication

The JWT token is stored in `localStorage` under `userToken`. It is attached to all API calls as:

```
Authorization: Bearer <token>
```

The `Timer` component reads the token's expiry (`exp` claim) on mount and starts a countdown. When the timer reaches zero, the token and user data are removed from `localStorage` and the user is redirected to `/login`.

---

## Theme System

The theme is implemented with CSS custom properties on `:root` and a `.dark` class on `<html>`. All colors, shadows, and radii are defined as variables in `+layout.svelte`. The `themeStore` adds or removes the `.dark` class and persists the preference to `localStorage`.

---

## Environment Variables

| Variable | Scope | Description |
|---|---|---|
| `PUBLIC_API_URL` | Build-time | Base URL of the backend API. Baked into the bundle at build time. |