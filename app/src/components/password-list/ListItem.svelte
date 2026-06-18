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
    let copied = $state(false);

    const avatarColors = [
        "#1A73E8", "#EA4335", "#34A853", "#9C27B0",
        "#00838F", "#E91E63", "#F4511E", "#0288D1"
    ];

    function getAvatarColor(name: string): string {
        if (!name) return avatarColors[0];
        return avatarColors[name.toUpperCase().charCodeAt(0) % avatarColors.length];
    }

    const siteLetter = $derived((website || username || "?").charAt(0).toUpperCase());
    const avatarColor = $derived(getAvatarColor(website || username));

    async function copyPassword() {
        try {
            if (navigator.clipboard?.writeText) {
                await navigator.clipboard.writeText(password_val);
            } else {
                const ta = document.createElement('textarea');
                ta.value = password_val;
                ta.style.cssText = 'position:fixed;top:0;left:0;opacity:0;pointer-events:none';
                document.body.appendChild(ta);
                ta.focus();
                ta.select();
                document.execCommand('copy');
                document.body.removeChild(ta);
            }
            copied = true;
            setTimeout(() => (copied = false), 2000);
        } catch (err) {
            console.error('Copy failed:', err);
        }
    }
</script>

<div class="item">
    <div class="avatar" style="background-color: {avatarColor}">
        {siteLetter}
    </div>

    <div class="info">
        <span class="site">{website || "No website"}</span>
        <span class="user">{username}</span>
        <div class="pw-row">
            <span class="pw-text" class:revealed={showPassword}>{showPassword ? password_val : "••••••••"}</span>
            <button type="button" class="icon-btn sm" onclick={() => (showPassword = !showPassword)}
                aria-label={showPassword ? "Hide password" : "Show password"}>
                {#if showPassword}
                    <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61M2 2l20 20"/>
                    </svg>
                {:else}
                    <svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7z"/>
                        <circle cx="12" cy="12" r="3"/>
                    </svg>
                {/if}
            </button>
        </div>
    </div>

    <div class="actions">
        <button type="button" class="icon-btn" onclick={copyPassword}
            title={copied ? "Copied!" : "Copy password"} aria-label="Copy password">
            {#if copied}
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="color: var(--color-success)">
                    <path d="M20 6 9 17l-5-5"/>
                </svg>
            {:else}
                <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <rect width="14" height="14" x="8" y="8" rx="2" ry="2"/>
                    <path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>
                </svg>
            {/if}
        </button>

        <button type="button" class="icon-btn" onclick={() => onEdit(id)} title="Edit" aria-label="Edit">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"/>
                <path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"/>
            </svg>
        </button>

        <button type="button" class="icon-btn danger" onclick={() => onDelete(id)} title="Delete" aria-label="Delete">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="3 6 5 6 21 6"/>
                <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
            </svg>
        </button>
    </div>
</div>

<style>
    .item {
        display: flex;
        align-items: flex-start;
        gap: 14px;
        padding: 14px 16px;
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-lg);
        transition: border-color 0.15s, box-shadow 0.15s;
    }

    .item:hover {
        border-color: var(--color-border-medium);
        box-shadow: var(--shadow-sm);
    }

    .avatar {
        width: 40px;
        height: 40px;
        border-radius: var(--radius-md);
        flex-shrink: 0;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: 600;
        font-size: 16px;
        transition: none;
    }

    .info {
        flex: 1;
        min-width: 0;
        display: flex;
        flex-direction: column;
        gap: 3px;
    }

    .site {
        font-size: 15px;
        font-weight: 500;
        color: var(--color-text);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .user {
        font-size: 13px;
        color: var(--color-text-secondary);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    .pw-row {
        display: flex;
        align-items: center;
        gap: 4px;
        margin-top: 2px;
    }

    .pw-text {
        font-family: 'JetBrains Mono', 'Fira Code', 'Cascadia Code', monospace;
        font-size: 13.5px;
        font-weight: 500;
        color: var(--color-text-secondary);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        letter-spacing: 0.8px;
    }

    /* when password is visible, make it stand out clearly */
    .pw-text.revealed {
        color: var(--color-text);
        letter-spacing: 1.2px;
    }

    .actions {
        display: flex;
        align-items: center;
        gap: 2px;
        flex-shrink: 0;
        margin-top: 2px;
    }

    .icon-btn {
        display: flex;
        align-items: center;
        justify-content: center;
        width: 30px;
        height: 30px;
        background: transparent;
        border: none;
        border-radius: var(--radius-full);
        color: var(--color-text-secondary);
        cursor: pointer;
        transition: background-color 0.15s, color 0.15s;
    }

    .icon-btn.sm {
        width: 24px;
        height: 24px;
    }

    .icon-btn:hover {
        background-color: var(--color-surface-variant);
        color: var(--color-text);
    }

    .icon-btn.danger:hover {
        background-color: var(--color-error-bg);
        color: var(--color-error);
    }
</style>
