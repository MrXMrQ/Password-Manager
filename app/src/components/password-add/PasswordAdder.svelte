<script lang="ts">
    import { goto } from "$app/navigation";
    import { PUBLIC_API_URL } from '$env/static/public';

    let username = $state('');
    let password = $state('');
    let website = $state('');

    let errorMessage = $state('');
    let successMessage = $state('');
    let isSubmitting = $state(false);

    async function addPassword(event: SubmitEvent) {
        event.preventDefault();
        
        errorMessage = '';
        successMessage = '';

        if (!username.trim() || !password.trim()) {
            errorMessage = 'Username und Passwort sind Pflichtfelder!';
            return;
        }

        const token = localStorage.getItem('userToken');
        if (!token) {
            goto('/login');
            return;
        }

        isSubmitting = true;

        const websiteValue = website.trim() ? website.trim() : 'Keine Angabe';

        try {
            const response = await fetch(`${PUBLIC_API_URL}/add-password`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json', 
                    'Authorization': `Bearer ${token}` 
                },
                body: JSON.stringify({
                    username: username.trim(),
                    password: password,
                    website: websiteValue
                })
            });

            if (response.status === 401) {
                localStorage.removeItem('userToken');
                goto('/login');
                return;
            }

            if (!response.ok) {
                const errorData = await response.json();
                errorMessage = errorData.error || "Fehler beim Erstellen des Passwortes";
                return;
            }

            successMessage = "Passwort erfolgreich hinzugefügt!";
            
            username = '';
            password = '';
            website = '';

        } catch (error) {
            console.error("Netzwerkfehler:", error);
            errorMessage = "Verbindung zum Server fehlgeschlagen.";
        } finally {
            isSubmitting = false;
        }
    }
</script>

<div class="add-password-container">
    <h2>Neues Passwort anlegen</h2>
    
    <form onsubmit={addPassword}>
        <div class="input-group">
            <label for="new-username">Username / E-Mail *</label>
            <input 
                type="text" 
                id="new-username" 
                bind:value={username} 
                placeholder="z.B. max.mustermann"
                required
            />
        </div>

        <div class="input-group">
            <label for="new-password">Passwort *</label>
            <input 
                type="password" 
                id="new-password" 
                bind:value={password} 
                placeholder="••••••••••••"
                required
            />
        </div>

        <div class="input-group">
            <label for="new-website">Website (Optional)</label>
            <input 
                type="text" 
                id="new-website" 
                bind:value={website} 
                placeholder="z.B. github.com (wird sonst zu 'Keine Angabe')"
            />
        </div>

        {#if errorMessage}
            <div class="message error">{errorMessage}</div>
        {/if}
        {#if successMessage}
            <div class="message success">{successMessage}</div>
        {/if}

        <button type="submit" class="btn-submit" disabled={isSubmitting}>
            {isSubmitting ? 'Wird gespeichert...' : 'Passwort speichern'}
        </button>
    </form>
</div>

<style>
    .add-password-container {
        max-width: 500px;
        margin: 0 auto;
        background: #111214;
        padding: 32px;
        border-radius: 24px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 24px 64px rgba(0, 0, 0, 0.5);
    }

    h2 {
        margin: 0 0 24px 0;
        font-size: 24px;
        color: #e2e8f0;
        text-align: left;
    }

    form {
        display: flex;
        flex-direction: column;
        gap: 20px;
    }

    .input-group {
        display: flex;
        flex-direction: column;
        align-items: flex-start;
        gap: 8px;
        width: 100%;
    }

    .input-group label {
        color: #94a3b8;
        font-size: 14px;
        font-weight: 500;
    }

    .input-group input {
        width: 100%;
        padding: 14px 16px;
        background: #1e2530;
        border: 1px solid transparent;
        border-radius: 8px;
        font-size: 16px;
        color: #ffffff;
        outline: none;
        box-sizing: border-box;
        transition: border-color 0.2s, background-color 0.2s;
    }

    .input-group input:focus {
        background: #242d3a;
        border-color: #a8c7fa;
    }

    .message {
        padding: 12px 16px;
        border-radius: 8px;
        font-size: 14px;
        text-align: left;
    }

    .message.error {
        background: rgba(248, 113, 113, 0.1);
        color: #f87171;
        border: 1px solid rgba(248, 113, 113, 0.2);
    }

    .message.success {
        background: rgba(52, 168, 83, 0.1);
        color: #34a853;
        border: 1px solid rgba(52, 168, 83, 0.2);
    }

    .btn-submit {
        width: 100%;
        background-color: #a8c7fa;
        color: #041e49;
        border: none;
        padding: 14px;
        border-radius: 100px;
        font-size: 16px;
        font-weight: 500;
        cursor: pointer;
        margin-top: 8px;
        transition: background-color 0.2s;
    }

    .btn-submit:hover:not(:disabled) {
        background-color: #c2dbff;
    }

    .btn-submit:disabled {
        opacity: 0.6;
        cursor: not-allowed;
    }
</style>