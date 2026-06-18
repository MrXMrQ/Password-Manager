<script lang="ts">
    import { onMount } from 'svelte';
    import { goto } from '$app/navigation';
    import { PUBLIC_API_URL } from '$env/static/public';
    import ListItem from './ListItem.svelte';
    import EditPasswordModal from './EditPasswordModal.svelte';
    import { searchQuery } from '$lib/searchStore';
    import { passwordRefreshTrigger } from '$lib/passwordRefreshStore';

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
        $searchQuery.trim()
            ? passwords.filter(p => p.website.toLowerCase().includes($searchQuery.toLowerCase().trim()))
            : passwords
    );

    let isEditModalOpen = $state(false);
    let selectedPassword = $state<PasswordData | null>(null);

    async function getPasswords() {
        const token = localStorage.getItem('userToken');
        if (!token) return goto('/login');

        isLoading = true;
        try {
            const response = await fetch(`${PUBLIC_API_URL}/get-password-list`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                }
            });

            if (response.status === 401) {
                localStorage.removeItem('userToken');
                return goto('/login');
            }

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
        if (item) {
            selectedPassword = item;
            isEditModalOpen = true;
        }
    }

    function closeEditModal() {
        isEditModalOpen = false;
        selectedPassword = null;
    }

    async function handleEditSubmit(payload: Record<string, string | number>) {
        const token = localStorage.getItem('userToken');
        if (!token) return goto('/login');

        try {
            const response = await fetch(`${PUBLIC_API_URL}/edit-password`, {
                method: 'PATCH',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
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
        const token = localStorage.getItem('userToken');
        if (!token) return goto('/login');

        try {
            const response = await fetch(`${PUBLIC_API_URL}/remove-password`, {
                method: 'DELETE',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                },
                body: JSON.stringify({ id })
            });

            if (!response.ok) throw new Error("Failed to delete password");
        } catch (error) {
            console.error("Network error while deleting password:", error);
        } finally {
            await getPasswords();
        }
    }

    onMount(() => {
        getPasswords();
    });

    $effect(() => {
        // Only refresh on updates, not on initial mount
        if ($passwordRefreshTrigger > 0) {
            getPasswords();
        }
    });
</script>

<div class="password-list-container">
    <div class="header">
        <h2>Your Passwords ({filteredPasswords.length})</h2>
        <button onclick={getPasswords} class="btn-refresh" disabled={isLoading}>
            {isLoading ? 'Loading...' : 'Refresh'}
        </button>
    </div>

    <div class="list-wrapper">
        {#if filteredPasswords.length === 0 && !isLoading}
            <p class="empty-state">
                {$searchQuery ? 'No matching entries found.' : 'No passwords stored yet.'}
            </p>
        {:else}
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
        {/if}
    </div>
</div>

<EditPasswordModal
    isOpen={isEditModalOpen}
    password={selectedPassword}
    onClose={closeEditModal}
    onSubmit={handleEditSubmit}
/>

<style>
    .password-list-container {
        max-width: 800px;
        margin: 0 auto;
        display: flex;
        flex-direction: column;
        gap: 24px;
    }

    .header {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    h2 {
        margin: 0;
        font-size: 24px;
        color: #e2e8f0;
    }

    .btn-refresh {
        background-color: #a8c7fa;
        color: #041e49;
        border: none;
        padding: 10px 18px;
        border-radius: 100px;
        font-weight: 500;
        cursor: pointer;
        transition: opacity 0.2s;
    }

    .btn-refresh:hover { opacity: 0.9; }
    .btn-refresh:disabled { opacity: 0.5; cursor: not-allowed; }

    .list-wrapper {
        display: flex;
        flex-direction: column;
        gap: 14px;
    }

    .empty-state {
        color: #94a3b8;
        font-style: italic;
        text-align: center;
        padding: 40px;
    }
</style>
