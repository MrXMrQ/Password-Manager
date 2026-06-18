<script lang="ts">
    import PasswordList from "../password-list/PasswordList.svelte";
    import PasswordGenerator from "../password-gen/PasswordGenerator.svelte";
    import PasswordAdder from "../password-add/PasswordAdder.svelte";
    import { activeTab } from "$lib/activeTabStore";
</script>

<div class="app-body">
    <nav class="sidebar">
        <button class="nav-item" class:active={$activeTab === 0} onclick={() => activeTab.set(0)}>
            <svg class="nav-icon" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                <path d="m9 12 2 2 4-4"/>
            </svg>
            <span>My Passwords</span>
        </button>

        <button class="nav-item" class:active={$activeTab === 1} onclick={() => activeTab.set(1)}>
            <svg class="nav-icon" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/>
            </svg>
            <span>Generator</span>
        </button>

        <button class="nav-item" class:active={$activeTab === 2} onclick={() => activeTab.set(2)}>
            <svg class="nav-icon" xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"/>
                <path d="M12 8v8M8 12h8"/>
            </svg>
            <span>Add Password</span>
        </button>
    </nav>

    <main class="content-area">
        <!-- Sticky orb canvas: sticks to top of scroll container so orbs
             stay visible in the viewport even when content scrolls -->
        <div class="bg-canvas" aria-hidden="true">
            <div class="orb orb-a"></div>
            <div class="orb orb-b"></div>
            <div class="orb orb-c"></div>
        </div>

        <div class="content-inner">
            {#if $activeTab === 0}
                <PasswordList />
            {:else if $activeTab === 1}
                <PasswordGenerator />
            {:else if $activeTab === 2}
                <PasswordAdder />
            {/if}
        </div>
    </main>
</div>

<style>
    .app-body {
        display: flex;
        flex: 1;
        overflow: hidden;
    }

    .sidebar {
        width: 240px;
        background-color: var(--color-surface);
        border-right: 1px solid var(--color-border);
        padding: 12px 10px;
        display: flex;
        flex-direction: column;
        gap: 2px;
        overflow-y: auto;
        flex-shrink: 0;
    }

    .nav-item {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 10px 14px;
        border: none;
        border-radius: var(--radius-md);
        background: transparent;
        color: var(--color-text-secondary);
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        text-align: left;
        width: 100%;
        transition: background-color 0.15s, color 0.15s;
    }

    .nav-item:hover:not(.active) {
        background-color: var(--color-surface-variant);
        color: var(--color-text);
    }

    .nav-item.active {
        background-color: var(--color-primary-muted);
        color: var(--color-primary);
    }

    .nav-icon {
        flex-shrink: 0;
    }

    .content-area {
        flex: 1;
        overflow-y: auto;
        background-color: var(--color-bg);
        position: relative;
    }

    /* ── Animated background orbs ─────────────────────────────────────────── */

    /* sticky + height:0 keeps the canvas anchored to the visible top of the
       scroll container; overflow:visible lets the absolutely-placed orbs show */
    .bg-canvas {
        position: sticky;
        top: 0;
        height: 0;
        overflow: visible;
        pointer-events: none;
        z-index: 0;
    }

    .orb {
        position: absolute;
        border-radius: 50%;
        filter: blur(90px);
        will-change: transform;
    }

    .orb-a {
        width: 620px;
        height: 520px;
        background: radial-gradient(circle, var(--orb-a), transparent 70%);
        top: -80px;
        right: -60px;
        animation: float-a 24s ease-in-out infinite alternate;
    }

    .orb-b {
        width: 520px;
        height: 460px;
        background: radial-gradient(circle, var(--orb-b), transparent 70%);
        top: 160px;
        left: -80px;
        animation: float-b 30s ease-in-out infinite alternate;
    }

    .orb-c {
        width: 400px;
        height: 360px;
        background: radial-gradient(circle, var(--orb-c), transparent 70%);
        top: 80px;
        left: 38%;
        animation: float-c 20s ease-in-out infinite alternate;
    }

    @keyframes float-a {
        from { transform: translate(0,    0)    scale(1);    }
        to   { transform: translate(-70px, 80px) scale(1.12); }
    }

    @keyframes float-b {
        from { transform: translate(0,    0)     scale(1);   }
        to   { transform: translate(60px, -70px) scale(0.9); }
    }

    @keyframes float-c {
        from { transform: translate(0,    0)    scale(1);    }
        to   { transform: translate(40px, 70px) scale(1.08); }
    }

    /* actual tab content sits above the orbs */
    .content-inner {
        position: relative;
        z-index: 1;
        padding: 36px 40px;
    }
</style>
