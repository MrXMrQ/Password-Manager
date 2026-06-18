<script lang="ts">
    import { goto } from "$app/navigation";
    import { onDestroy, onMount } from "svelte";
    import { userStore } from "../../lib/userStore";

    let timeRemaining = $state(0);
    let intervalId: any;

    function getTokenExpiration(token: string): number | null {
        try {
            const payloadBase64 = token.split('.')[1];
            const payloadJson = atob(payloadBase64); 
            const payload = JSON.parse(payloadJson);
            return payload.exp * 1000;
        } catch (e) {
            return null;
        }
    }

    function updateTimer() {
        const token = localStorage.getItem('userToken')

        if (!token) {
            logout()
            return;
        }

        const expirationTime = getTokenExpiration(token);

        if (!expirationTime) {
            logout();
            return;
        }

        const now = Date.now();
        const difference = expirationTime - now;

        if (difference <= 0) {
            logout()
        } else {
            timeRemaining = Math.floor(difference / 1000)
        }
    }

    function logout() {
        clearInterval(intervalId)
        localStorage.removeItem('userToken');
        localStorage.removeItem('userEmail');
        userStore.set(null);
        goto('/login')
    }

    let formattedTime = $derived(() => {
        if (timeRemaining <= 0) return "00:00";
        const minutes = Math.floor(timeRemaining / 60);
        const seconds = timeRemaining % 60;
        return `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
    });

    onMount(() => {
        updateTimer();
        intervalId = setInterval(updateTimer, 1000);
    });

    onDestroy(() => {
        if (intervalId) clearInterval(intervalId);
    });
</script>

<div>
    <div class="session-timer" class:warning={timeRemaining < 60}>
        <svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke-width="1.5" stroke="currentColor" class="timer-icon">
            <path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z" />
        </svg>
        <span>Sitzung läuft ab in: <strong>{formattedTime()}</strong></span>
    </div>

    <button onclick={logout} class="btn-logout">Abmelden</button>
</div>

<style> 
    .session-timer {
        display: flex;
        align-items: center;
        gap: 8px;
        background: #1e2530;
        padding: 8px 16px;
        border-radius: 100px;
        font-size: 14px;
        color: #94a3b8;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }

    .session-timer strong {
        color: #a8c7fa;
    }

    .timer-icon {
        width: 18px;
        height: 18px;
        color: #a8c7fa;
    }

    .session-timer.warning {
        border-color: #f87171;
        background: rgba(248, 113, 113, 0.05);
        color: #f87171;
    }
    .session-timer.warning strong, .session-timer.warning .timer-icon {
        color: #f87171;
    }

    .btn-logout {
        background: none;
        border: 1px solid #f87171;
        color: #f87171;
        padding: 8px 16px;
        border-radius: 100px;
        cursor: pointer;
        transition: all 0.2s;
    }

    .btn-logout:hover {
        background: rgba(248, 113, 113, 0.1);
    }
</style>