<script lang="ts">
    import { goto } from "$app/navigation";
    import { userStore } from "../../lib/userStore";
    import { PUBLIC_API_URL } from "$env/static/public";

    let isOpen = $state(false);
    let isDeleteModalOpen = $state(false);

    function getGreeting(): string {
        const h = new Date().getHours();
        if (h >= 5 && h < 12) return "Good morning!";
        if (h >= 12 && h < 18) return "Good afternoon!";
        return "Good evening!";
    }

    function getInitials(email: string): string {
        return email.slice(0, 2).toUpperCase();
    }

    let user = $state({ greeting: getGreeting(), email: "", initials: "?" });

    $effect(() => {
        if ($userStore?.email) {
            user = { greeting: getGreeting(), email: $userStore.email, initials: getInitials($userStore.email) };
        }
    });

    async function confirmDeleteAccount() {
        const token = localStorage.getItem("userToken");
        if (!token) { goto("/login"); return; }

        try {
            const response = await fetch(`${PUBLIC_API_URL}/delete-user`, {
                method: "DELETE",
                headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` }
            });

            if (!response.ok) {
                const err = await response.json();
                console.error("Failed to delete account:", err);
                alert(`Error: ${err.error || "Account could not be deleted"}`);
                isDeleteModalOpen = false;
                return;
            }

            localStorage.removeItem("userToken");
            localStorage.removeItem("userEmail");
            userStore.set(null);
            isDeleteModalOpen = false;
            isOpen = false;
            goto("/login");
        } catch (error) {
            console.error("Server connection failed during account deletion:", error);
            alert("Could not connect to the server. Please try again later.");
            isDeleteModalOpen = false;
        }
    }
</script>

<div class="wrapper">
    <button class="avatar-btn" onclick={() => (isOpen = !isOpen)} aria-label="Open account menu">
        {user.initials}
    </button>

    {#if isOpen}
        <div class="dropdown" role="presentation" onclick={(e) => e.stopPropagation()}>
            <div class="dropdown-header">
                <div class="avatar-lg">{user.initials}</div>
                <div>
                    <p class="greeting">{user.greeting}</p>
                    <p class="email">{user.email}</p>
                </div>
            </div>

            <div class="status-row">
                <span class="status-dot"></span>
                <span class="status-text">Logged in</span>
            </div>

            <div class="dropdown-divider"></div>

            <button class="btn-danger-outline" onclick={() => (isDeleteModalOpen = true)}>
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="3 6 5 6 21 6"/>
                    <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
                </svg>
                Delete account
            </button>
        </div>
    {/if}
</div>

{#if isDeleteModalOpen}
    <div class="backdrop" role="button" tabindex="-1"
        onclick={() => (isDeleteModalOpen = false)}
        onkeydown={(e) => { if (e.key === "Escape") isDeleteModalOpen = false; }}>
        <div class="modal" role="presentation" onclick={(e) => e.stopPropagation()}>
            <div class="modal-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/>
                    <line x1="12" y1="9" x2="12" y2="13"/>
                    <line x1="12" y1="17" x2="12.01" y2="17"/>
                </svg>
            </div>
            <h3 class="modal-title">Delete account?</h3>
            <p class="modal-body">This action is permanent and cannot be undone. All your saved passwords will be lost.</p>
            <div class="modal-actions">
                <button class="btn-secondary" onclick={() => (isDeleteModalOpen = false)}>Cancel</button>
                <button class="btn-danger" onclick={confirmDeleteAccount}>Delete permanently</button>
            </div>
        </div>
    </div>
{/if}

<style>
    .wrapper { position: relative; }

    .avatar-btn {
        width: 36px;
        height: 36px;
        border-radius: var(--radius-full);
        background-color: var(--color-primary);
        color: var(--color-on-primary);
        border: none;
        font-weight: 600;
        font-size: 13px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: box-shadow 0.15s;
    }

    .avatar-btn:hover { box-shadow: 0 0 0 3px var(--color-primary-muted); }

    .dropdown {
        position: absolute;
        top: calc(100% + 10px);
        right: 0;
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-xl);
        padding: 20px;
        width: 280px;
        box-shadow: var(--shadow-lg);
        z-index: 300;
    }

    .dropdown-header {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 16px;
    }

    .avatar-lg {
        width: 44px;
        height: 44px;
        border-radius: var(--radius-full);
        background-color: var(--color-primary);
        color: var(--color-on-primary);
        font-weight: 600;
        font-size: 16px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
        transition: none;
    }

    .greeting { margin: 0; font-size: 14px; font-weight: 500; color: var(--color-text); }
    .email { margin: 2px 0 0; font-size: 12px; color: var(--color-text-secondary); word-break: break-all; }

    .status-row {
        display: flex;
        align-items: center;
        gap: 8px;
        margin-bottom: 16px;
    }

    .status-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background-color: var(--color-success);
        flex-shrink: 0;
        transition: none;
    }

    .status-text { font-size: 12px; color: var(--color-text-secondary); }

    .dropdown-divider { height: 1px; background-color: var(--color-border); margin-bottom: 16px; }

    .btn-danger-outline {
        width: 100%;
        display: flex;
        align-items: center;
        gap: 8px;
        background-color: var(--color-error-bg);
        border: 1px solid var(--color-error-border);
        color: var(--color-error);
        padding: 9px 14px;
        border-radius: var(--radius-md);
        font-size: 13px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.15s;
    }

    .btn-danger-outline:hover { background-color: var(--color-error); color: white; border-color: var(--color-error); }

    /* Modal */
    .backdrop {
        position: fixed;
        inset: 0;
        background-color: rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(4px);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 1000;
    }

    .modal {
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-xl);
        padding: 32px;
        max-width: 400px;
        width: 90%;
        text-align: center;
        box-shadow: var(--shadow-xl);
    }

    .modal-icon {
        width: 52px;
        height: 52px;
        border-radius: var(--radius-full);
        background-color: var(--color-error-bg);
        color: var(--color-error);
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 20px;
        transition: none;
    }

    .modal-title { font-size: 18px; font-weight: 500; color: var(--color-text); margin: 0 0 10px; }
    .modal-body { font-size: 14px; color: var(--color-text-secondary); line-height: 1.6; margin: 0 0 28px; }

    .modal-actions { display: flex; gap: 10px; justify-content: center; }

    .btn-secondary {
        background-color: var(--color-surface-variant);
        color: var(--color-text-secondary);
        border: 1px solid var(--color-border);
        padding: 10px 20px;
        border-radius: var(--radius-full);
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.15s;
    }
    .btn-secondary:hover { background-color: var(--color-border); }

    .btn-danger {
        background-color: var(--color-error);
        color: white;
        border: none;
        padding: 10px 20px;
        border-radius: var(--radius-full);
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: opacity 0.15s;
    }
    .btn-danger:hover { opacity: 0.88; }
</style>
