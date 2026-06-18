<script lang="ts">
    import PasswortListe from '../password-list/PasswordList.svelte';
    import PasswordGenerator from '../password-gen/PasswordGenerator.svelte';
    import PasswordAdder from '../password-add/PasswordAdder.svelte';
    import { activeTab } from '$lib/activeTabStore';
</script>

<div class="dashboard-layout">
    
    <nav class="sidebar">
        <div class="logo">🔒 Password Manager</div>
        
        <button 
            class="nav-btn" 
            class:active={$activeTab === 0} 
            onclick={() => activeTab.set(0)}
        >
            Meine Passwörter
        </button>
        
        <button 
            class="nav-btn" 
            class:active={$activeTab === 1} 
            onclick={() => activeTab.set(1)}
        >
            Password Generator
        </button>

        <button 
            class="nav-btn" 
            class:active={$activeTab === 2} 
            onclick={() => activeTab.set(2)}
        >
            + Password
        </button>
    </nav>

    <main class="content-area">
        {#if $activeTab === 0}
            <PasswortListe />
        {:else if $activeTab === 1}
            <PasswordGenerator />
        {:else if $activeTab === 2}
            <PasswordAdder />
        {/if}
    </main>

</div>

<style>
    .dashboard-layout {
        display: flex;
        width: 100vw;
        height: 100vh;
        background-color: #000000;
        color: #e2e8f0;
        overflow: hidden;
    }

    .sidebar {
        width: 260px;
        background-color: #111214;
        border-right: 1px solid rgba(255, 255, 255, 0.05);
        display: flex;
        flex-direction: column;
        padding: 24px 16px;
        gap: 12px;
        box-sizing: border-box;
    }

    .logo {
        font-size: 18px;
        font-weight: 500;
        margin-bottom: 24px;
        padding-left: 12px;
        color: #a8c7fa;
    }

    .nav-btn {
        width: 100%;
        background: none;
        border: none;
        padding: 12px 16px;
        border-radius: 8px;
        color: #94a3b8;
        font-size: 15px;
        font-weight: 500;
        text-align: left;
        cursor: pointer;
        transition: all 0.2s ease;
    }

    .nav-btn:hover {
        background-color: rgba(255, 255, 255, 0.03);
        color: #ffffff;
    }

    .nav-btn.active {
        background-color: #1e2530;
        color: #a8c7fa;
    }

    .content-area {
        flex: 1;
        padding: 40px;
        overflow-y: auto;
        box-sizing: border-box;
    }
</style>