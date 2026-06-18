<script lang="ts">
    import { searchQuery } from "$lib/searchStore";
    import { activeTab } from "$lib/activeTabStore";

    function handleInput() {
        if ($searchQuery.trim()) activeTab.set(0);
    }
</script>

<div class="search-container">
    <svg class="search-icon" xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="11" cy="11" r="8"/>
        <line x1="21" y1="21" x2="16.65" y2="16.65"/>
    </svg>

    <input
        type="text"
        placeholder="Search by website..."
        bind:value={$searchQuery}
        oninput={handleInput}
        class="search-input"
    />

    {#if $searchQuery}
        <button type="button" class="btn-clear" onclick={() => searchQuery.set("")} aria-label="Clear search">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                <path d="M18 6 6 18M6 6l12 12"/>
            </svg>
        </button>
    {/if}
</div>

<style>
    .search-container {
        position: relative;
        display: flex;
        align-items: center;
        background-color: var(--color-surface-variant);
        border: 1.5px solid var(--color-border);
        border-radius: var(--radius-full);
        padding: 0 14px;
        width: 440px;
        transition: border-color 0.15s, box-shadow 0.15s;
    }

    .search-container:focus-within {
        border-color: var(--color-primary);
        background-color: var(--color-surface);
        box-shadow: 0 0 0 3px var(--color-primary-muted);
    }

    .search-icon {
        color: var(--color-text-secondary);
        flex-shrink: 0;
        margin-right: 10px;
        pointer-events: none;
    }

    .search-input {
        flex: 1;
        background: transparent;
        border: none;
        color: var(--color-text);
        font-size: 14px;
        padding: 9px 0;
        outline: none;
        min-width: 0;
    }

    .search-input::placeholder { color: var(--color-text-disabled); }

    .btn-clear {
        background: transparent;
        border: none;
        color: var(--color-text-secondary);
        cursor: pointer;
        padding: 4px;
        margin-left: 6px;
        border-radius: var(--radius-full);
        display: flex;
        align-items: center;
        transition: color 0.1s, background-color 0.1s;
    }

    .btn-clear:hover {
        color: var(--color-text);
        background-color: var(--color-border);
    }
</style>
