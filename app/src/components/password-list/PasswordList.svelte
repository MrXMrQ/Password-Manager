<script lang="ts">
    import { onMount } from "svelte";
    import { goto } from "$app/navigation";
    import { PUBLIC_API_URL } from "$env/static/public";
    import ListItem from "./ListItem.svelte";
    import EditPasswordModal from "./EditPasswordModal.svelte";
    import { searchQuery } from "$lib/searchStore";
    import { passwordRefreshTrigger } from "$lib/passwordRefreshStore";

    interface PasswordData {
        id: number;
        username: string;
        password: string;
        website: string;
        uuid: string;
    }

    let passwords = $state<PasswordData[]>([]);
    let isLoading = $state(false);

    const filteredPasswords = $derived(
        (() => {
            const q = $searchQuery.trim().toLowerCase();
            if (!q) return passwords;
            return passwords.filter(p =>
                p.website.toLowerCase().includes(q) ||
                p.username.toLowerCase().includes(q)
            );
        })()
    );

    let isEditModalOpen = $state(false);
    let selectedPassword = $state<PasswordData | null>(null);

    async function getPasswords() {
        const token = localStorage.getItem("userToken");
        if (!token) return goto("/login");
        isLoading = true;
        try {
            const response = await fetch(`${PUBLIC_API_URL}/get-password-list`, {
                method: "GET",
                headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` }
            });
            if (response.status === 401) { localStorage.removeItem("userToken"); return goto("/login"); }
            if (!response.ok) throw new Error("Failed to load passwords");
            const data = await response.json();
            passwords = data.passwords;
        } catch (error) {
            console.error("Network error loading passwords:", error);
        } finally {
            isLoading = false;
        }
    }

    function openEditModal(id: number) {
        const item = passwords.find(p => p.id === id);
        if (item) { selectedPassword = item; isEditModalOpen = true; }
    }

    function closeEditModal() { isEditModalOpen = false; selectedPassword = null; }

    async function handleEditSubmit(payload: Record<string, string | number>) {
        const token = localStorage.getItem("userToken");
        if (!token) return goto("/login");
        try {
            const response = await fetch(`${PUBLIC_API_URL}/edit-password`, {
                method: "PATCH",
                headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
                body: JSON.stringify(payload)
            });
            if (!response.ok) throw new Error("Failed to update password");
            closeEditModal();
            await getPasswords();
        } catch (error) {
            console.error("Network error while editing password:", error);
        }
    }

    async function handleDelete(id: number) {
        const token = localStorage.getItem("userToken");
        if (!token) return goto("/login");
        try {
            const response = await fetch(`${PUBLIC_API_URL}/remove-password`, {
                method: "DELETE",
                headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
                body: JSON.stringify({ id })
            });
            if (!response.ok) throw new Error("Failed to delete password");
        } catch (error) {
            console.error("Network error while deleting password:", error);
        } finally {
            await getPasswords();
        }
    }

    onMount(() => { getPasswords(); });

    $effect(() => {
        // Only refresh on updates, not on initial mount
        if ($passwordRefreshTrigger > 0) getPasswords();
    });
</script>

<div class="list-page">
    <div class="list-header">
        <div class="header-left">
            <div class="header-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                    <path d="m9 12 2 2 4-4"/>
                </svg>
            </div>
            <div>
                <h1 class="card-title">My Passwords</h1>
                <p class="card-subtitle">
                    {filteredPasswords.length}
                    {filteredPasswords.length === 1 ? "entry" : "entries"}
                    {$searchQuery ? "found" : "stored"}
                </p>
            </div>
        </div>
        <button onclick={getPasswords} class="btn-refresh" disabled={isLoading}>
            <svg xmlns="http://www.w3.org/2000/svg" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class:spin={isLoading}>
                <path d="M21 12a9 9 0 1 1-9-9c2.52 0 4.93 1 6.74 2.74L21 8"/>
                <path d="M21 3v5h-5"/>
            </svg>
            {isLoading ? "Loading..." : "Refresh"}
        </button>
    </div>

    {#if isLoading && passwords.length === 0}
        <div class="state-container">
            <div class="spinner"></div>
            <p class="state-label">Loading passwords...</p>
        </div>
    {:else if filteredPasswords.length === 0}
        <div class="state-container">
            <div class="empty-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
                    <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
                </svg>
            </div>
            <p class="state-title">{$searchQuery ? "No matching entries" : "No passwords yet"}</p>
            <p class="state-label">{$searchQuery ? "Try a different search term." : "Add your first password to get started."}</p>
        </div>
    {:else}
        <div class="list">
            {#each filteredPasswords as p (p.id)}
                <ListItem
                    id={p.id}
                    username={p.username}
                    password_val={p.password}
                    website={p.website}
                    onDelete={handleDelete}
                    onEdit={openEditModal}
                />
            {/each}
        </div>
    {/if}
</div>

<EditPasswordModal
    isOpen={isEditModalOpen}
    password={selectedPassword}
    onClose={closeEditModal}
    onSubmit={handleEditSubmit}
/>

<style>
    .list-page { max-width: 820px; margin: 0 auto; }

    .list-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        padding-bottom: 24px;
        border-bottom: 1px solid var(--color-border);
        margin-bottom: 24px;
    }

    .header-left {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .header-icon {
        width: 44px;
        height: 44px;
        border-radius: var(--radius-md);
        background-color: var(--color-primary-muted);
        color: var(--color-primary);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .card-title {
        font-size: 17px;
        font-weight: 500;
        color: var(--color-text);
        margin: 0;
    }

    .card-subtitle {
        font-size: 13px;
        color: var(--color-text-secondary);
        margin: 2px 0 0;
    }

    .btn-refresh {
        display: flex;
        align-items: center;
        gap: 6px;
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        color: var(--color-text-secondary);
        padding: 8px 16px;
        border-radius: var(--radius-full);
        font-size: 13px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.15s, color 0.15s;
    }

    .btn-refresh:hover:not(:disabled) {
        background-color: var(--color-surface-variant);
        color: var(--color-text);
    }

    .btn-refresh:disabled { opacity: 0.5; cursor: not-allowed; }

    .list { display: flex; flex-direction: column; gap: 8px; }

    .state-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        padding: 80px 24px;
        gap: 12px;
        text-align: center;
    }

    .spinner {
        width: 32px;
        height: 32px;
        border: 3px solid var(--color-border);
        border-top-color: var(--color-primary);
        border-radius: 50%;
        animation: spin 0.8s linear infinite;
        transition: none;
    }

    .empty-icon {
        width: 64px;
        height: 64px;
        border-radius: var(--radius-xl);
        background-color: var(--color-surface-variant);
        display: flex;
        align-items: center;
        justify-content: center;
        color: var(--color-text-disabled);
    }

    .state-title { font-size: 15px; font-weight: 500; color: var(--color-text); }
    .state-label { font-size: 13px; color: var(--color-text-secondary); }

    @keyframes spin { to { transform: rotate(360deg); } }
    :global(.spin) { animation: spin 1s linear infinite; transition: none; }
</style>
