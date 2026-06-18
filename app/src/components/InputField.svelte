<script lang="ts">
    interface Props {
        label: string;
        id: string;
        type?: "text" | "email" | "password";
        value: string;
        error?: string;
        placeholder?: string;
    }

    let { label, id, type = "text", value = $bindable(), error = "", placeholder = "" }: Props = $props();

    let showPassword = $state(false);
    let inputType = $derived(type === "password" ? (showPassword ? "text" : "password") : type);
</script>

<div class="field">
    <label for={id} class="label">{label}</label>
    <div class="input-wrapper">
        <input
            {id}
            type={inputType}
            bind:value
            {placeholder}
            class="input"
            class:error-input={!!error}
            autocomplete={type === "password" ? "current-password" : type === "email" ? "email" : "off"}
        />
        {#if type === "password"}
            <button
                type="button"
                class="toggle-btn"
                onclick={() => (showPassword = !showPassword)}
                aria-label={showPassword ? "Hide password" : "Show password"}
            >
                {#if showPassword}
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M9.88 9.88a3 3 0 1 0 4.24 4.24M10.73 5.08A10.43 10.43 0 0 1 12 5c7 0 10 7 10 7a13.16 13.16 0 0 1-1.67 2.68M6.61 6.61A13.526 13.526 0 0 0 2 12s3 7 10 7a9.74 9.74 0 0 0 5.39-1.61M2 2l20 20"/>
                    </svg>
                {:else}
                    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7z"/>
                        <circle cx="12" cy="12" r="3"/>
                    </svg>
                {/if}
            </button>
        {/if}
    </div>
    {#if error}
        <span class="error-text">{error}</span>
    {/if}
</div>

<style>
    .field {
        display: flex;
        flex-direction: column;
        gap: 6px;
        width: 100%;
    }

    .label {
        font-size: 13px;
        font-weight: 500;
        color: var(--color-text-secondary);
        text-align: left;
    }

    .input-wrapper {
        position: relative;
    }

    .input {
        width: 100%;
        padding: 12px 14px;
        background-color: var(--color-surface-variant);
        border: 1.5px solid var(--color-border);
        border-radius: var(--radius-md);
        font-size: 15px;
        color: var(--color-text);
        outline: none;
        transition: border-color 0.15s, box-shadow 0.15s;
    }

    .input:focus {
        border-color: var(--color-primary);
        background-color: var(--color-surface);
        box-shadow: 0 0 0 3px var(--color-primary-muted);
    }

    .input.error-input { border-color: var(--color-error); }
    .input.error-input:focus { box-shadow: 0 0 0 3px var(--color-error-bg); }
    .input::placeholder { color: var(--color-text-disabled); }

    .toggle-btn {
        position: absolute;
        right: 10px;
        top: 50%;
        transform: translateY(-50%);
        background: none;
        border: none;
        color: var(--color-text-secondary);
        cursor: pointer;
        padding: 4px;
        border-radius: 4px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .toggle-btn:hover { color: var(--color-text); }

    .error-text {
        font-size: 12px;
        color: var(--color-error);
        text-align: left;
    }
</style>
