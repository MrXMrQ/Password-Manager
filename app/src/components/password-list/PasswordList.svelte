<script lang="ts">
    import { onMount } from 'svelte';
    import { goto } from '$app/navigation';
    import { PUBLIC_API_URL } from '$env/static/public';
    import ListItem from './ListItem.svelte';
    import { searchQuery } from '$lib/searchStore';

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
    let editForm = $state({
        username: '',
        password: '',
        website: ''
    });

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

            if (!response.ok) throw new Error("Fehler beim Laden");
            const data = await response.json();
            passwords = data.passwords;
        } catch (error) {
            console.error("Netzwerkfehler:", error);
        } finally {
            isLoading = false;
        }
    }

    function openEditModal(id: number) {
        const item = passwords.find(p => p.id === id);
        if (item) {
            selectedPassword = item;
            editForm = {
                username: item.username,
                password: item.password,
                website: item.website
            };
            isEditModalOpen = true;
        }
    }

    function closeEditModal() {
        isEditModalOpen = false;
        selectedPassword = null;
    }

    async function handleEditSubmit(e: SubmitEvent) {
        e.preventDefault();
        if (!selectedPassword) return;

        const token = localStorage.getItem('userToken');
        if (!token) return goto('/login');

        const payload: Record<string, any> = { id: selectedPassword.id };
        let hasChanges = false;

        (Object.keys(editForm) as Array<keyof typeof editForm>).forEach(key => {
            if (editForm[key] !== selectedPassword![key]) {
                payload[key] = editForm[key];
                hasChanges = true;
            }
        });

        if (!hasChanges) {
            closeEditModal();
            return;
        }

        try {
            const response = await fetch(`${PUBLIC_API_URL}/edit-password`, {
                method: 'PATCH',
                headers: {
                    'Content-Type': 'application/json', 
                    'Authorization': `Bearer ${token}` 
                },
                body: JSON.stringify(payload)
            });

            if (!response.ok) throw new Error("Fehler beim Updaten");
            
            closeEditModal();
            await getPasswords();
        } catch (error) {
            console.error("Netzwerkfehler beim Editieren:", error);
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

            if (!response.ok) throw new Error(`Fehler beim Löschen`);
        } catch (error) {
            console.error("Netzwerkfehler:", error);
        } finally {
            await getPasswords();
        }
    }

    onMount(() => {
        getPasswords();
    });
</script>

<div class="password-list-container">
    <div class="header">
        <h2>Deine Passwörter ({filteredPasswords.length})</h2>
        <button onclick={getPasswords} class="btn-refresh" disabled={isLoading}>
            {isLoading ? 'Lädt...' : 'Aktualisieren'}
        </button>
    </div>

    <div class="list-wrapper">
        {#if filteredPasswords.length === 0 && !isLoading}
            <p class="empty-state">
                {$searchQuery ? 'Keine passenden Einträge gefunden.' : 'Noch keine Passwörter gespeichert.'}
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

{#if isEditModalOpen}
    <div 
        class="modal-backdrop" 
        role="button"
        tabindex="-1"
        onclick={closeEditModal}
        onkeydown={(e) => { if (e.key === 'Escape') closeEditModal(); }}
    >
        <div 
            class="modal-content" 
            role="presentation" 
            onclick={(e) => e.stopPropagation()}
        >
            <h3>Passwort bearbeiten</h3>
            <p class="modal-subtitle">Ändere nur die Felder, die du aktualisieren möchtest.</p>
            
            <form onsubmit={handleEditSubmit}>
                <div class="input-group">
                    <label for="edit-website">Website / Dienst</label>
                    <input id="edit-website" type="text" bind:value={editForm.website} placeholder="z.B. google.com" required />
                </div>

                <div class="input-group">
                    <label for="edit-username">Benutzername / E-Mail</label>
                    <input id="edit-username" type="text" bind:value={editForm.username} placeholder="Name" required />
                </div>

                <div class="input-group">
                    <label for="edit-password">Passwort</label>
                    <input id="edit-password" type="text" bind:value={editForm.password} placeholder="Sicheres Passwort" required />
                </div>

                <div class="modal-actions">
                    <button type="button" class="btn-secondary" onclick={closeEditModal}>Abbrechen</button>
                    <button type="submit" class="btn-primary">Speichern</button>
                </div>
            </form>
        </div>
    </div>
{/if}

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

    .modal-backdrop {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background-color: rgba(15, 23, 42, 0.75);
        backdrop-filter: blur(4px);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 1000;
        cursor: default;
    }

    .modal-content {
        background-color: #1e293b;
        border: 1px solid #334155;
        padding: 32px;
        border-radius: 16px;
        width: 100%;
        max-width: 450px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.2);
    }

    .modal-content h3 {
        margin: 0 0 6px 0;
        color: #f8fafc;
        font-size: 20px;
    }

    .modal-subtitle {
        margin: 0 0 24px 0;
        color: #94a3b8;
        font-size: 14px;
    }

    .input-group {
        display: flex;
        flex-direction: column;
        gap: 8px;
        margin-bottom: 20px;
    }

    .input-group label {
        color: #cbd5e1;
        font-size: 14px;
        font-weight: 500;
    }

    .input-group input {
        background-color: #0f172a;
        border: 1px solid #475569;
        color: #f8fafc;
        padding: 12px 16px;
        border-radius: 8px;
        font-size: 15px;
        transition: border-color 0.2s;
    }

    .input-group input:focus {
        outline: none;
        border-color: #38bdf8;
    }

    .modal-actions {
        display: flex;
        justify-content: flex-end;
        gap: 12px;
        margin-top: 28px;
    }

    .btn-primary, .btn-secondary {
        border: none;
        padding: 12px 20px;
        border-radius: 8px;
        font-weight: 500;
        font-size: 14px;
        cursor: pointer;
        transition: background-color 0.2s;
    }

    .btn-primary {
        background-color: #38bdf8;
        color: #0f172a;
    }
    .btn-primary:hover { background-color: #7dd3fc; }

    .btn-secondary {
        background-color: #334155;
        color: #cbd5e1;
    }
    .btn-secondary:hover { background-color: #475569; }
</style>