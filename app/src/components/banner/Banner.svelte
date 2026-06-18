<script lang="ts">
    import Timer from "./Timer.svelte";
    import Searchbar from "./Searchbar.svelte";
    import AccountMenu from "./AccountMenu.svelte";
    import CsvUploadButton from "./CsvUploadButton.svelte";
</script>

<header class="header-container">
    <div class="header-content">

        <div class="logo-area">
            <svg class="logo-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M12 22C17.5228 22 22 17.5228 22 12C22 6.47715 17.5228 2 12 2C6.47715 2 2 6.47715 2 12C2 17.5228 6.47715 22 12 22Z" stroke="#38bdf8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                <path d="M12 6V12L16 14" stroke="#f8fafc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
            <span class="logo-text">PassVault</span>
        </div>

        <div class="search-area">
            <Searchbar />
        </div>

        <div class="actions-area">
            <CsvUploadButton />

            <button class="btn-icon-only" title="Toggle theme">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
            </button>

            <Timer />

            <AccountMenu />
        </div>

    </div>
</header>

<style>
    .header-container {
        background-color: #1e293b;
        border-bottom: 1px solid #334155;
        padding: 0 24px;
        height: 70px;
        display: flex;
        align-items: center;
        position: relative;
        font-family: system-ui, sans-serif;
    }

    .header-content {
        width: 100%;
        max-width: 1400px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: 200px 1fr 340px;
        align-items: center;
    }

    .logo-area {
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .logo-icon {
        width: 32px;
        height: 32px;
    }

    .logo-text {
        font-size: 18px;
        font-weight: 700;
        color: #f8fafc;
        letter-spacing: 0.5px;
    }

    .search-area {
        display: flex;
        justify-content: center;
        width: 100%;
        max-width: 600px;
        margin: 0 auto;
    }

    .actions-area {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        gap: 16px;
    }

    .btn-icon-only {
        background: transparent;
        border: none;
        color: #94a3b8;
        padding: 8px;
        border-radius: 8px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        transition: color 0.2s, background-color 0.2s;
    }
    .btn-icon-only:hover { color: #f1f5f9; background-color: #334155; }
</style>

