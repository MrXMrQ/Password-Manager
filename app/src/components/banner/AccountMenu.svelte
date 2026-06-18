<script lang="ts">
    import { goto } from "$app/navigation";
    import { userStore } from "../../lib/userStore";
    import { PUBLIC_API_URL } from '$env/static/public';

    let isAccountCardOpen = $state(false);
    let isDeleteModalOpen = $state(false);

    function getGreeting(): string {
        const hour = new Date().getHours();
        if (hour >= 5 && hour < 12) return "Good morning!";
        if (hour >= 12 && hour < 18) return "Good afternoon!";
        return "Good evening!";
    }

    function getInitials(email: string): string {
        return email.slice(0, 2).toUpperCase();
    }

    let user = $state({
        greeting: getGreeting(),
        email: "",
        initials: ""
    });

    $effect(() => {
        if ($userStore?.email) {
            user = {
                greeting: getGreeting(),
                email: $userStore.email,
                initials: getInitials($userStore.email)
            };
        }
    });

    async function confirmDeleteAccount() {
        const token = localStorage.getItem('userToken');
        if (!token) {
            goto("/login");
            return;
        }

        try {
            const response = await fetch(`${PUBLIC_API_URL}/delete-user`, {
                method: 'DELETE',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                }
            });

            if (!response.ok) {
                const errorData = await response.json();
                console.error("Failed to delete account:", errorData);
                alert(`Error: ${errorData.error || 'Account could not be deleted'}`);
                isDeleteModalOpen = false;
                return;
            }

            localStorage.removeItem('userToken');
            localStorage.removeItem('userEmail');
            userStore.set(null);
            isDeleteModalOpen = false;
            isAccountCardOpen = false;
            goto("/login");
        } catch (error) {
            console.error("Server connection failed during account deletion:", error);
            alert("Could not connect to the server. Please try again later.");
            isDeleteModalOpen = false;
        }
    }
</script>

<div class="account-menu-wrapper">
    <button
        class="btn-avatar"
        onclick={() => isAccountCardOpen = !isAccountCardOpen}
        aria-label="Open account menu"
    >
        {user.initials}
    </button>

    {#if isAccountCardOpen}
        <div
            class="account-card"
            role="presentation"
            onclick={(e) => e.stopPropagation()}
        >
            <p class="greeting">{user.greeting}</p>
            <p class="email">{user.email}</p>

            <div class="status-badge">
                <span class="status-dot"></span> Logged in
            </div>

            <hr />

            <button class="btn-danger" onclick={() => isDeleteModalOpen = true}>
                Delete account
            </button>
        </div>
    {/if}
</div>

{#if isDeleteModalOpen}
    <div
        class="modal-backdrop"
        role="button"
        tabindex="-1"
        onclick={() => isDeleteModalOpen = false}
        onkeydown={(e) => { if (e.key === 'Escape') isDeleteModalOpen = false; }}
    >
        <div class="modal-content" role="presentation" onclick={(e) => e.stopPropagation()}>
            <h3>Delete account?</h3>
            <p>Are you absolutely sure? This action cannot be undone and all your saved passwords will be permanently lost.</p>

            <div class="modal-actions">
                <button type="button" class="btn-secondary" onclick={() => isDeleteModalOpen = false}>Cancel</button>
                <button type="button" class="btn-confirm-delete" onclick={confirmDeleteAccount}>Yes, delete permanently</button>
            </div>
        </div>
    </div>
{/if}

<style>
    .btn-avatar {
        background-color: #0284c7;
        color: #ffffff;
        border: none;
        width: 38px;
        height: 38px;
        border-radius: 50%;
        font-weight: 600;
        font-size: 14px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 0 0 2px transparent;
        transition: box-shadow 0.2s;
    }
    .btn-avatar:hover { box-shadow: 0 0 0 2px #38bdf8; }

    .account-menu-wrapper {
        position: relative;
    }

    .account-card {
        position: absolute;
        top: 48px;
        right: 0;
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 20px;
        width: 260px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4);
        z-index: 100;
        text-align: center;
    }

    .account-card .greeting {
        margin: 0;
        font-size: 16px;
        font-weight: 600;
        color: #f8fafc;
    }

    .account-card .email {
        margin: 4px 0 12px 0;
        font-size: 13px;
        color: #94a3b8;
    }

    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background-color: rgba(16, 185, 129, 0.1);
        color: #10b981;
        padding: 4px 10px;
        border-radius: 100px;
        font-size: 12px;
        font-weight: 500;
    }

    .status-dot {
        width: 6px;
        height: 6px;
        background-color: #10b981;
        border-radius: 50%;
    }

    .account-card hr {
        border: 0;
        height: 1px;
        background-color: #334155;
        margin: 16px 0;
    }

    .btn-danger {
        width: 100%;
        background-color: rgba(239, 68, 68, 0.1);
        border: 1px solid rgba(239, 68, 68, 0.2);
        color: #f87171;
        padding: 8px 12px;
        border-radius: 6px;
        font-size: 13px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.2s, color 0.2s;
    }
    .btn-danger:hover { background-color: #ef4444; color: #ffffff; }

    .modal-backdrop {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background-color: rgba(15, 23, 42, 0.6);
        backdrop-filter: blur(4px);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 1000;
    }

    .modal-content {
        background-color: #1e293b;
        border: 1px solid #334155;
        padding: 24px;
        border-radius: 12px;
        max-width: 400px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.5);
    }

    .modal-content h3 { margin: 0 0 10px 0; color: #f8fafc; }
    .modal-content p { font-size: 14px; color: #cbd5e1; line-height: 1.5; margin: 0 0 24px 0; }

    .modal-actions {
        display: flex;
        justify-content: flex-end;
        gap: 12px;
    }

    .btn-secondary {
        background-color: #334155;
        color: #cbd5e1;
        border: none;
        padding: 10px 16px;
        border-radius: 6px;
        cursor: pointer;
        font-weight: 500;
    }
    .btn-secondary:hover { background-color: #475569; }

    .btn-confirm-delete {
        background-color: #ef4444;
        color: white;
        border: none;
        padding: 10px 16px;
        border-radius: 6px;
        cursor: pointer;
        font-weight: 500;
    }
    .btn-confirm-delete:hover { background-color: #dc2626; }
</style>
