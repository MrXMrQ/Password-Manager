<script lang="ts">
    import Timer from "./Timer.svelte";
    import Searchbar from "./Searchbar.svelte";
    import { goto } from "$app/navigation";
    import { userStore } from "../../lib/userStore";
    import { PUBLIC_API_URL } from '$env/static/public';

    // --- States (Svelte 5 Runes) ---
    let isAccountCardOpen = $state(false);
    let isDeleteModalOpen = $state(false);
    let fileInput = $state<HTMLInputElement | null>(null);

    // Get greeting based on current time
    function getGreeting(): string {
        const hour = new Date().getHours();
        
        if (hour >= 5 && hour < 12) {
            return "Guten Morgen!";
        } else if (hour >= 12 && hour < 18) {
            return "Guten Mittag!";
        } else {
            return "Guten Abend!";
        }
    }

    // Get initials from email (first two letters)
    function getInitials(email: string): string {
        return email.slice(0, 2).toUpperCase();
    }

    // Dummy-User Daten (für das Google-Style Greeting)
    let user = $state({
        greeting: getGreeting(),
        email: "max.mustermann@gmail.com",
        initials: "MM"
    });

    // Subscribe to user store and update when user logs in
    $effect(() => {
        if ($userStore?.email) {
            user = {
                greeting: getGreeting(),
                email: $userStore.email,
                initials: getInitials($userStore.email)
            };
        }
    });

    // --- CSV Upload Logik ---
    function handleCsvUpload(event: Event) {
        const input = event.target as HTMLInputElement;
        if (!input.files || input.files.length === 0) return;

        const file = input.files[0];
        const reader = new FileReader();

        reader.onload = (e) => {
            const text = e.target?.result as string;
            if (!text) return;

            // Zeilen trennen
            const lines = text.split('\n');
            console.log(`--- Starte CSV-Import: ${file.name} ---`);
            
            lines.forEach((line, index) => {
                const trimmedLine = line.trim();
                if (trimmedLine) {
                    // Elemente der Zeile trennen (Komma oder Semikolon)
                    const elements = trimmedLine.split(/[;,]/);
                    console.log(`Zeile ${index + 1}:`, elements);
                }
            });
            console.log(`--- CSV-Import beendet ---`);
        };

        reader.readAsText(file);
        
        // Input zurücksetzen, damit dieselbe Datei direkt nochmal hochgeladen werden kann
        input.value = '';
    }

    // --- Account löschen Logik ---
    async function confirmDeleteAccount() {
        const token = localStorage.getItem('userToken');
        
        if (!token) {
            console.error("❌ Kein Token vorhanden!");
            goto("/login");
            return;
        }

        try {
            const response = await fetch(`${PUBLIC_API_URL}/delete-user`, {
                method: 'DELETE',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${token}`
                }
            });

            if (!response.ok) {
                const errorData = await response.json();
                console.error("❌ Fehler beim Löschen des Accounts:", errorData);
                alert(`Fehler: ${errorData.error || 'Account konnte nicht gelöscht werden'}`);
                isDeleteModalOpen = false;
                return;
            }

            const data = await response.json();
            console.log("🔥 ACCOUNT ERFOLGREICH GELÖSCHT:", data);
            
            // Clear user data
            localStorage.removeItem('userToken');
            localStorage.removeItem('userEmail');
            userStore.set(null);
            
            isDeleteModalOpen = false;
            isAccountCardOpen = false;
            
            goto("/login");
            
        } catch (error) {
            console.error("❌ Verbindung zum Server fehlgeschlagen:", error);
            alert("Verbindung zum Server fehlgeschlagen. Bitte versuche es später erneut.");
            isDeleteModalOpen = false;
        }
    }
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
            <input 
                type="file" 
                accept=".csv" 
                bind:this={fileInput} 
                onchange={handleCsvUpload} 
                style="display: none;" 
            />
            <button class="btn-icon-text" onclick={() => fileInput?.click()} title="CSV-Datei hochladen">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>
                <span>Upload</span>
            </button>

            <button class="btn-icon-only" title="Design-Modus wechseln">
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
            </button>

            <Timer />

            <div class="account-menu-wrapper">
                <button 
                    class="btn-avatar" 
                    onclick={() => isAccountCardOpen = !isAccountCardOpen}
                    aria-label="Account Menü öffnen"
                >
                    {user.initials}
                </button>

                {#if isAccountCardOpen}
                    <div 
                        class="account-card" 
                        role="presentation" 
                        onclick={(e) => e.stopPropagation()}
                    >
                        <p class="greeting">{user.greeting}</p>
                        <p class="email">{user.email}</p>
                        
                        <div class="status-badge">
                            <span class="status-dot"></span> Eingeloggt
                        </div>

                        <hr />

                        <button class="btn-danger" onclick={() => isDeleteModalOpen = true}>
                            Account löschen
                        </button>
                    </div>
                {/if}
            </div>
        </div>

    </div>
</header>

{#if isDeleteModalOpen}
    <div 
        class="modal-backdrop" 
        role="button"
        tabindex="-1"
        onclick={() => isDeleteModalOpen = false}
        onkeydown={(e) => { if (e.key === 'Escape') isDeleteModalOpen = false; }}
    >
        <div class="modal-content" role="presentation" onclick={(e) => e.stopPropagation()}>
            <h3>Account wirklich löschen?</h3>
            <p>Bist du dir absolut sicher? Diese Aktion kann nicht rückgängig gemacht werden und alle deine gespeicherten Passwörter gehen verloren.</p>
            
            <div class="modal-actions">
                <button type="button" class="btn-secondary" onclick={() => isDeleteModalOpen = false}>Abbrechen</button>
                <button type="button" class="btn-confirm-delete" onclick={confirmDeleteAccount}>Ja, unwiderruflich löschen</button>
            </div>
        </div>
    </div>
{/if}

<style>
    /* --- Header-Layout --- */
    .header-container {
        background-color: #1e293b; /* Dunkles Schiefergrau */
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
        grid-template-columns: 200px 1fr 340px; /* Garantiert perfekte Dreiteilung */
        align-items: center;
    }

    /* 1. Logo */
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

    /* 2. Searchbar in der Mitte zentriert */
    .search-area {
        display: flex;
        justify-content: center;
        width: 100%;
        max-width: 600px;
        margin: 0 auto;
    }

    /* 3. Actions rechts */
    .actions-area {
        display: flex;
        align-items: center;
        justify-content: flex-end;
        gap: 16px;
    }

    /* --- Buttons --- */
    .btn-icon-text {
        background-color: #334155;
        border: 1px solid #475569;
        color: #e2e8f0;
        padding: 8px 14px;
        border-radius: 8px;
        font-weight: 500;
        font-size: 14px;
        display: flex;
        align-items: center;
        gap: 8px;
        cursor: pointer;
        transition: background-color 0.2s;
    }
    .btn-icon-text:hover { background-color: #475569; }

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

    .btn-avatar {
        background-color: #0284c7;
        color: #ffffff;
        border: none;
        width: 38px;
        height: 38px;
        border-radius: 50%;
        font-weight: 600;
        font-size: 14px;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 0 0 2px transparent;
        transition: box-shadow 0.2s;
    }
    .btn-avatar:hover { box-shadow: 0 0 0 2px #38bdf8; }

    /* --- Google-Style Account Dropdown --- */
    .account-menu-wrapper {
        position: relative;
    }

    .account-card {
        position: absolute;
        top: 48px;
        right: 0;
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 20px;
        width: 260px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4);
        z-index: 100;
        text-align: center;
    }

    .account-card .greeting {
        margin: 0;
        font-size: 16px;
        font-weight: 600;
        color: #f8fafc;
    }

    .account-card .email {
        margin: 4px 0 12px 0;
        font-size: 13px;
        color: #94a3b8;
    }

    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background-color: rgba(16, 185, 129, 0.1);
        color: #10b981;
        padding: 4px 10px;
        border-radius: 100px;
        font-size: 12px;
        font-weight: 500;
    }

    .status-dot {
        width: 6px;
        height: 6px;
        background-color: #10b981;
        border-radius: 50%;
    }

    .account-card hr {
        border: 0;
        height: 1px;
        background-color: #334155;
        margin: 16px 0;
    }

    .btn-danger {
        width: 100%;
        background-color: rgba(239, 68, 68, 0.1);
        border: 1px solid rgba(239, 68, 68, 0.2);
        color: #f87171;
        padding: 8px 12px;
        border-radius: 6px;
        font-size: 13px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.2s, color 0.2s;
    }
    .btn-danger:hover { background-color: #ef4444; color: #ffffff; }

    /* --- Modal Styles --- */
    .modal-backdrop {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        background-color: rgba(15, 23, 42, 0.6);
        backdrop-filter: blur(4px);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 1000;
    }

    .modal-content {
        background-color: #1e293b;
        border: 1px solid #334155;
        padding: 24px;
        border-radius: 12px;
        max-width: 400px;
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.5);
    }

    .modal-content h3 { margin: 0 0 10px 0; color: #f8fafc; }
    .modal-content p { font-size: 14px; color: #cbd5e1; line-height: 1.5; margin: 0 0 24px 0; }

    .modal-actions {
        display: flex;
        justify-content: flex-end;
        gap: 12px;
    }

    .btn-secondary {
        background-color: #334155;
        color: #cbd5e1;
        border: none;
        padding: 10px 16px;
        border-radius: 6px;
        cursor: pointer;
        font-weight: 500;
    }
    .btn-secondary:hover { background-color: #475569; }

    .btn-confirm-delete {
        background-color: #ef4444;
        color: white;
        border: none;
        padding: 10px 16px;
        border-radius: 6px;
        cursor: pointer;
        font-weight: 500;
    }
    .btn-confirm-delete:hover { background-color: #dc2626; }
</style>