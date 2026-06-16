<script lang="ts">
    import Timer from "./Timer.svelte";
    import Searchbar from "./Searchbar.svelte";


</script>

<div>
    <div class="header">
        <h1> LOGO </h1>
        <Searchbar />
        <button> Upload btn </button>
        <button> Dark / Light mode </button>
        <button> Account btn </button>
        <Timer />
    </div>
</div>

<style>
    .header {
        background-color: blue;
        display: flex;
        gap: 30px
    }
</style>