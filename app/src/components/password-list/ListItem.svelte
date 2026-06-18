<script lang="ts">
    interface Props {
        id: number;
        username: string;
        password_val: string;
        website: string;
        onDelete: (id: number) => void;
        onEdit: (id: number) => void;
    }

    let { id, username, password_val, website, onDelete, onEdit }: Props = $props();
    let showPassword = $state(false);
</script>

<div class="list-item">
    <div class="info-group">
        <span class="website-label">{website || 'No website'}</span>
        <div class="credentials">
            <span class="username-text">User: {username}</span>
            <span class="password-text">
                PW: {showPassword ? password_val : '••••••••'}
                <button type="button" class="btn-toggle-view" onclick={() => showPassword = !showPassword}
                    aria-label={showPassword ? 'Hide password' : 'Show password'}>
                    {showPassword ? 'Hide' : 'Show'}
                </button>
            </span>
        </div>
    </div>

    <div class="item-actions">
        <button onclick={() => onEdit(id)} class="btn-edit">Edit</button>
        <button onclick={() => onDelete(id)} class="btn-delete">Delete</button>
    </div>
</div>

<style>
    .list-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        background: #1e2530;
        padding: 16px 20px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        transition: transform 0.2s, border-color 0.2s;
    }

    .list-item:hover {
        border-color: rgba(168, 199, 250, 0.3);
        transform: translateY(-2px);
    }

    .info-group {
        display: flex;
        flex-direction: column;
        gap: 6px;
        text-align: left;
    }

    .website-label {
        font-size: 16px;
        font-weight: 500;
        color: #a8c7fa;
    }

    .credentials {
        display: flex;
        gap: 16px;
        font-size: 14px;
        color: #94a3b8;
    }

    .password-text {
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .btn-toggle-view {
        background: none;
        border: none;
        cursor: pointer;
        padding: 0;
        font-size: 14px;
    }

    .item-actions {
        display: flex;
        gap: 12px;
    }

    .btn-edit, .btn-delete {
        border: none;
        padding: 8px 14px;
        border-radius: 6px;
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.2s;
    }

    .btn-edit {
        background-color: #344256;
        color: #ffffff;
    }

    .btn-edit:hover {
        background-color: #41526d;
    }

    .btn-delete {
        background-color: rgba(248, 113, 113, 0.1);
        color: #f87171;
        border: 1px solid rgba(248, 113, 113, 0.2);
    }

    .btn-delete:hover {
        background-color: rgba(248, 113, 113, 0.2);
    }
</style>