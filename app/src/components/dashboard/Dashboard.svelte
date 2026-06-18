<script lang="ts">
    import Header from "../banner/Banner.svelte";
    import Navbar from "./Navbar.svelte";
</script>

<div class="app-shell">
    <Header />
    <Navbar />
</div>

<style>
    .app-shell {
        display: flex;
        flex-direction: column;
        height: 100vh;
        overflow: hidden;
        background-color: var(--color-bg);
    }
</style>
