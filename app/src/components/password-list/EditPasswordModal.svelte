<script lang="ts">
    interface PasswordData {
        id: number;
        username: string;
        password: string;
        website: string;
        uuid: string;
    }

    interface Props {
        isOpen: boolean;
        password: PasswordData | null;
        onClose: () => void;
        onSubmit: (payload: Record<string, string | number>) => Promise<void>;
    }

    let { isOpen, password, onClose, onSubmit }: Props = $props();

    let editForm = $state({
        username: '',
        password: '',
        website: ''
    });

    $effect(() => {
        if (password) {
            editForm = {
                username: password.username,
                password: password.password,
                website: password.website
            };
        }
    });

    async function handleSubmit(e: SubmitEvent) {
        e.preventDefault();
        if (!password) return;

        const payload: Record<string, string | number> = { id: password.id };
        let hasChanges = false;

        (Object.keys(editForm) as Array<keyof typeof editForm>).forEach((key) => {
            if (editForm[key] !== password![key]) {
                payload[key] = editForm[key];
                hasChanges = true;
            }
        });

        if (!hasChanges) {
            onClose();
            return;
        }

        await onSubmit(payload);
    }
</script>

{#if isOpen}
    <div
        class="modal-backdrop"
        role="button"
        tabindex="-1"
        onclick={onClose}
        onkeydown={(e) => { if (e.key === 'Escape') onClose(); }}
    >
        <div
            class="modal-content"
            role="presentation"
            onclick={(e) => e.stopPropagation()}
        >
            <h3>Edit Password</h3>
            <p class="modal-subtitle">Only modified fields will be updated.</p>

            <form onsubmit={handleSubmit}>
                <div class="input-group">
                    <label for="edit-website">Website / Service</label>
                    <input id="edit-website" type="text" bind:value={editForm.website} placeholder="e.g. google.com" required />
                </div>

                <div class="input-group">
                    <label for="edit-username">Username / Email</label>
                    <input id="edit-username" type="text" bind:value={editForm.username} placeholder="Username" required />
                </div>

                <div class="input-group">
                    <label for="edit-password">Password</label>
                    <input id="edit-password" type="text" bind:value={editForm.password} placeholder="Secure password" required />
                </div>

                <div class="modal-actions">
                    <button type="button" class="btn-secondary" onclick={onClose}>Cancel</button>
                    <button type="submit" class="btn-primary">Save</button>
                </div>
            </form>
        </div>
    </div>
{/if}

<style>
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
