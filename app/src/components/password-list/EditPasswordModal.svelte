<script lang="ts">
    interface PasswordData { id: number; username: string; password: string; website: string; uuid: string; }
    interface Props {
        isOpen: boolean;
        password: PasswordData | null;
        onClose: () => void;
        onSubmit: (payload: Record<string, string | number>) => Promise<void>;
    }

    let { isOpen, password, onClose, onSubmit }: Props = $props();

    let editForm = $state({ username: "", password: "", website: "" });

    $effect(() => {
        if (password) {
            editForm = { username: password.username, password: password.password, website: password.website };
        }
    });

    async function handleSubmit(e: SubmitEvent) {
        e.preventDefault();
        if (!password) return;

        const payload: Record<string, string | number> = { id: password.id };
        let hasChanges = false;

        (Object.keys(editForm) as Array<keyof typeof editForm>).forEach(key => {
            if (editForm[key] !== password![key]) { payload[key] = editForm[key]; hasChanges = true; }
        });

        if (!hasChanges) { onClose(); return; }
        await onSubmit(payload);
    }
</script>

{#if isOpen}
    <div class="backdrop" role="button" tabindex="-1"
        onclick={onClose} onkeydown={(e) => { if (e.key === "Escape") onClose(); }}>
        <div class="modal" role="presentation" onclick={(e) => e.stopPropagation()}>
            <div class="modal-header">
                <h3 class="modal-title">Edit Password</h3>
                <button type="button" class="btn-close" onclick={onClose} aria-label="Close">
                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M18 6 6 18M6 6l12 12"/>
                    </svg>
                </button>
            </div>
            <p class="modal-subtitle">Only modified fields will be updated.</p>

            <form onsubmit={handleSubmit}>
                <div class="field">
                    <label for="edit-website" class="label">Website / Service</label>
                    <input id="edit-website" type="text" class="input" bind:value={editForm.website} placeholder="e.g. google.com" required />
                </div>
                <div class="field">
                    <label for="edit-username" class="label">Username / Email</label>
                    <input id="edit-username" type="text" class="input" bind:value={editForm.username} placeholder="Username" required />
                </div>
                <div class="field">
                    <label for="edit-password" class="label">Password</label>
                    <input id="edit-password" type="text" class="input" bind:value={editForm.password} placeholder="Secure password" required />
                </div>

                <div class="modal-actions">
                    <button type="button" class="btn-secondary" onclick={onClose}>Cancel</button>
                    <button type="submit" class="btn-primary">Save changes</button>
                </div>
            </form>
        </div>
    </div>
{/if}

<style>
    .backdrop {
        position: fixed;
        inset: 0;
        background-color: rgba(0, 0, 0, 0.5);
        backdrop-filter: blur(6px);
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
        width: 100%;
        max-width: 460px;
        box-shadow: var(--shadow-xl);
    }

    .modal-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 6px;
    }

    .modal-title { font-size: 18px; font-weight: 500; color: var(--color-text); margin: 0; }
    .modal-subtitle { font-size: 13px; color: var(--color-text-secondary); margin: 0 0 24px; }

    .btn-close {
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

    .btn-close:hover { background-color: var(--color-surface-variant); color: var(--color-text); }

    form { display: flex; flex-direction: column; gap: 18px; }

    .field { display: flex; flex-direction: column; gap: 6px; }

    .label { font-size: 13px; font-weight: 500; color: var(--color-text-secondary); }

    .input {
        width: 100%;
        padding: 11px 14px;
        background-color: var(--color-surface-variant);
        border: 1.5px solid var(--color-border);
        border-radius: var(--radius-md);
        font-size: 14px;
        color: var(--color-text);
        outline: none;
        transition: border-color 0.15s, box-shadow 0.15s;
    }

    .input:focus {
        border-color: var(--color-primary);
        background-color: var(--color-surface);
        box-shadow: 0 0 0 3px var(--color-primary-muted);
    }

    .input::placeholder { color: var(--color-text-disabled); }

    .modal-actions {
        display: flex;
        justify-content: flex-end;
        gap: 10px;
        margin-top: 8px;
    }

    .btn-primary {
        background-color: var(--color-primary);
        color: var(--color-on-primary);
        border: none;
        padding: 10px 22px;
        border-radius: var(--radius-full);
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.15s;
    }
    .btn-primary:hover { background-color: var(--color-primary-hover); }

    .btn-secondary {
        background-color: var(--color-surface-variant);
        color: var(--color-text-secondary);
        border: 1px solid var(--color-border);
        padding: 10px 22px;
        border-radius: var(--radius-full);
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.15s;
    }
    .btn-secondary:hover { background-color: var(--color-border); }
</style>
