<script lang="ts">
    import { goto } from "$app/navigation";
    import { onDestroy, onMount } from "svelte";
    import { userStore } from "../../lib/userStore";

    let timeRemaining = $state(0);
    let intervalId: ReturnType<typeof setInterval> | undefined;

    function getTokenExpiration(token: string): number | null {
        try {
            const payload = JSON.parse(atob(token.split(".")[1]));
            return payload.exp * 1000;
        } catch {
            return null;
        }
    }

    function updateTimer() {
        const token = localStorage.getItem("userToken");
        if (!token) { logout(); return; }
        const exp = getTokenExpiration(token);
        if (!exp) { logout(); return; }
        const diff = exp - Date.now();
        if (diff <= 0) { logout(); } else { timeRemaining = Math.floor(diff / 1000); }
    }

    function logout() {
        clearInterval(intervalId);
        localStorage.removeItem("userToken");
        localStorage.removeItem("userEmail");
        userStore.set(null);
        goto("/login");
    }

    const formattedTime = $derived(() => {
        if (timeRemaining <= 0) return "00:00";
        const m = Math.floor(timeRemaining / 60);
        const s = timeRemaining % 60;
        return `${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`;
    });

    onMount(() => { updateTimer(); intervalId = setInterval(updateTimer, 1000); });
    onDestroy(() => { if (intervalId) clearInterval(intervalId); });
</script>

<div class="timer-group">
    <div class="session-chip" class:warning={timeRemaining > 0 && timeRemaining < 60}>
        <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <circle cx="12" cy="12" r="10"/>
            <polyline points="12 6 12 12 16 14"/>
        </svg>
        <span>{formattedTime()}</span>
    </div>

    <button onclick={logout} class="btn-logout" title="Log out" aria-label="Log out">
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
            <polyline points="16 17 21 12 16 7"/>
            <line x1="21" y1="12" x2="9" y2="12"/>
        </svg>
    </button>
</div>

<style>
    .timer-group {
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .session-chip {
        display: flex;
        align-items: center;
        gap: 5px;
        background-color: var(--color-surface-variant);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-full);
        padding: 5px 10px;
        font-size: 12px;
        font-weight: 500;
        color: var(--color-text-secondary);
        white-space: nowrap;
        transition: border-color 0.2s, background-color 0.2s;
    }

    .session-chip.warning {
        border-color: var(--color-error-border);
        color: var(--color-error);
        background-color: var(--color-error-bg);
    }

    .btn-logout {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 32px;
        height: 32px;
        background: transparent;
        border: none;
        border-radius: var(--radius-full);
        color: var(--color-text-secondary);
        cursor: pointer;
        transition: background-color 0.15s, color 0.15s;
    }

    .btn-logout:hover {
        background-color: var(--color-error-bg);
        color: var(--color-error);
    }
</style>
