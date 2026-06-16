<script lang="ts">
    import { onMount } from 'svelte';
    import { goto } from '$app/navigation';
    import { PUBLIC_API_URL } from '$env/static/public';
    import ListItem from './ListItem.svelte';

    interface PasswordData {
        id: number;
        username: string;
        password: string;
        website: string;
        uuid: string;
    }

    let passwords = $state<PasswordData[]>([]);
    let isLoading = $state(false);

    async function getPasswords() {
        const token = localStorage.getItem('userToken');

        if (!token) {
            goto('/login');
            return;
        }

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
                goto('/login');
                return;
            }

            if (!response.ok) {
                console.error("Fehler beim Laden der Passwörter");
                return;
            }

            const data = await response.json();
            passwords = data.passwords;

        } catch (error) {
            console.error("Netzwerkfehler:", error);
        } finally {
            isLoading = false;
        }
    }

    function handleEdit(id: number) {
        console.log(`Eintrag mit ID ${id} soll editiert werden.`);
    }

    function handleDelete(id: number) {
        console.log(`Eintrag mit ID ${id} soll gelöscht werden.`);
    }

    onMount(() => {
        getPasswords();
    });
</script>

<div class="password-list-container">
    <div class="header">
        <h2>Deine Passwörter ({passwords.length})</h2>
        <button onclick={getPasswords} class="btn-refresh" disabled={isLoading}>
            {isLoading ? 'Lädt...' : 'Aktualisieren'}
        </button>
    </div>

    <div class="list-wrapper">
        {#if passwords.length === 0 && !isLoading}
            <p class="empty-state">Noch keine Passwörter gespeichert.</p>
        {:else}
            {#each passwords as p}
                <ListItem 
                    id={p.id}
                    username={p.username}
                    password_val={p.password}
                    website={p.website}
                    onDelete={handleDelete}
                    onEdit={handleEdit}
                />
            {/each}
        {/if}
    </div>
</div>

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

    .btn-refresh:hover {
        opacity: 0.9;
    }

    .btn-refresh:disabled {
        opacity: 0.5;
        cursor: not-allowed;
    }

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