<script lang="ts">
    import { searchQuery } from '$lib/searchStore';
    import { activeTab } from '$lib/activeTabStore';

    function handleInput() {
        if ($searchQuery.trim()) activeTab.set(0);
    }
</script>

<div class="search-input-container">
    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="search-icon"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>

    <input
        type="text"
        placeholder="Nach Website suchen..."
        bind:value={$searchQuery}
        oninput={handleInput}
        class="search-bar"
    />

    {#if $searchQuery}
        <button type="button" class="btn-clear" onclick={() => searchQuery.set('')} aria-label="Suche leeren">✕</button>
    {/if}
</div>

<style>
    .search-input-container {
        position: relative;
        display: flex;
        align-items: center;
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 4px 14px;
        transition: border-color 0.2s, box-shadow 0.2s;
    }

    .search-input-container:focus-within {
        border-color: #38bdf8;
        box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.15);
    }

    .search-icon {
        color: #64748b;
        margin-right: 12px;
        pointer-events: none;
    }

    .search-bar {
        width: 100%;
        background: transparent;
        border: none;
        color: #f8fafc;
        font-size: 16px;
        padding: 10px 0;
        outline: none;
    }

    .search-bar::placeholder {
        color: #64748b;
    }

    .btn-clear {
        background: transparent;
        border: none;
        color: #94a3b8;
        font-size: 14px;
        cursor: pointer;
        padding: 4px 8px;
        margin-left: 8px;
        border-radius: 4px;
        transition: color 0.1s, background-color 0.1s;
    }

    .btn-clear:hover {
        color: #f1f5f9;
        background-color: #334155;
    }
</style>