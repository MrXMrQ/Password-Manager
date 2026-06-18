<script lang="ts">
    import { goto } from "$app/navigation";
    import { PUBLIC_API_URL } from "$env/static/public";

    let username = $state("");
    let password = $state("");
    let website = $state("");
    let errorMessage = $state("");
    let successMessage = $state("");
    let isSubmitting = $state(false);
    let showPassword = $state(false);

    async function addPassword(event: SubmitEvent) {
        event.preventDefault();
        errorMessage = "";
        successMessage = "";

        if (!username.trim() || !password.trim()) {
            errorMessage = "Username and password are required.";
            return;
        }

        const token = localStorage.getItem("userToken");
        if (!token) { goto("/login"); return; }

        isSubmitting = true;
        try {
            const response = await fetch(`${PUBLIC_API_URL}/add-password`, {
                method: "POST",
                headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
                body: JSON.stringify({ username: username.trim(), password, website: website.trim() || null })
            });

            if (response.status === 401) { localStorage.removeItem("userToken"); goto("/login"); return; }

            if (!response.ok) {
                const err = await response.json();
                errorMessage = err.error || "Failed to create password";
                return;
            }

            successMessage = "Password saved successfully!";
            username = "";
            password = "";
            website = "";
        } catch (error) {
            console.error("Network error while adding password:", error);
            errorMessage = "Connection to server failed.";
        } finally {
            isSubmitting = false;
        }
    }
</script>

<div class="page">
    <div class="card">
        <div class="card-header">
            <div class="header-icon">
                <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 5v14M5 12h14"/>
                </svg>
            </div>
            <div>
                <h2 class="card-title">Add Password</h2>
                <p class="card-subtitle">Save a new login credential</p>
            </div>
        </div>

        <form onsubmit={addPassword}>
            <div class="field">
                <label for="add-website" class="label">
                    Website
                    <span class="tag-optional">optional</span>
                </label>
                <input id="add-website" type="text" class="input" bind:value={website} placeholder="e.g. github.com" />
            </div>

            <div class="field">
                <label for="add-username" class="label">
                    Username / Email
                    <span class="tag-required">*</span>
                </label>
                <input id="add-username" type="text" class="input" bind:value={username} placeholder="e.g. john@example.com" required />
            </div>

            <div class="field">
                <label for="add-password" class="label">
                    Password
                    <span class="tag-required">*</span>
                </label>
                <div class="input-wrapper">
                    <input
                        id="add-password"
                        type={showPassword ? "text" : "password"}
                        class="input"
                        bind:value={password}
                        placeholder="••••••••••"
                        required
                    />
                    <button type="button" class="toggle-btn"
                        onclick={() => (showPassword = !showPassword)}
                        aria-label={showPassword ? "Hide password" : "Show password"}>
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
                </div>
            </div>

            {#if errorMessage}
                <div class="alert alert-error">{errorMessage}</div>
            {/if}
            {#if successMessage}
                <div class="alert alert-success">{successMessage}</div>
            {/if}

            <button type="submit" class="btn-submit" disabled={isSubmitting}>
                {isSubmitting ? "Saving..." : "Save Password"}
            </button>
        </form>
    </div>
</div>

<style>
    .page { max-width: 560px; margin: 0 auto; }

    .card {
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-xl);
        padding: 32px;
        box-shadow: var(--shadow-sm);
    }

    .card-header {
        display: flex;
        align-items: center;
        gap: 14px;
        margin-bottom: 28px;
        padding-bottom: 24px;
        border-bottom: 1px solid var(--color-border);
    }

    .header-icon {
        width: 44px;
        height: 44px;
        border-radius: var(--radius-md);
        background-color: var(--color-primary-muted);
        color: var(--color-primary);
        display: flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }

    .card-title { font-size: 17px; font-weight: 500; color: var(--color-text); margin: 0; }
    .card-subtitle { font-size: 13px; color: var(--color-text-secondary); margin: 2px 0 0; }

    form { display: flex; flex-direction: column; gap: 18px; }

    .field { display: flex; flex-direction: column; gap: 6px; }

    .label {
        font-size: 13px;
        font-weight: 500;
        color: var(--color-text-secondary);
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .tag-required { color: var(--color-error); font-size: 12px; }
    .tag-optional { color: var(--color-text-disabled); font-size: 11px; font-weight: 400; }

    .input-wrapper { position: relative; }

    .input {
        width: 100%;
        padding: 11px 14px;
        background-color: var(--color-surface-variant);
        border: 1.5px solid var(--color-border);
        border-radius: var(--radius-md);
        font-size: 14px;
        color: var(--color-text);
        outline: none;
        transition: border-color 0.15s, box-shadow 0.15s;
    }

    .input:focus {
        border-color: var(--color-primary);
        background-color: var(--color-surface);
        box-shadow: 0 0 0 3px var(--color-primary-muted);
    }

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
    }
    .toggle-btn:hover { color: var(--color-text); }

    .alert {
        padding: 10px 14px;
        border-radius: var(--radius-md);
        font-size: 13px;
    }

    .alert-error {
        background-color: var(--color-error-bg);
        border: 1px solid var(--color-error-border);
        color: var(--color-error);
    }

    .alert-success {
        background-color: var(--color-success-bg);
        border: 1px solid var(--color-success-border);
        color: var(--color-success);
    }

    .btn-submit {
        width: 100%;
        background-color: var(--color-primary);
        color: var(--color-on-primary);
        border: none;
        border-radius: var(--radius-full);
        padding: 12px;
        font-size: 14px;
        font-weight: 500;
        cursor: pointer;
        margin-top: 4px;
        letter-spacing: 0.2px;
        transition: background-color 0.15s, transform 0.1s;
    }

    .btn-submit:hover:not(:disabled) { background-color: var(--color-primary-hover); }
    .btn-submit:disabled { opacity: 0.6; cursor: not-allowed; }
</style>
