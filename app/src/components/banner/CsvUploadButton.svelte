<script lang="ts">
    import { PUBLIC_API_URL } from '$env/static/public';
    import { passwordRefreshTrigger } from '$lib/passwordRefreshStore';

    let fileInput = $state<HTMLInputElement | null>(null);
    let isUploadInProgress = $state(false);
    let uploadProgress = $state(0);
    let uploadStatus = $state('');
    let uploadError = $state('');

    async function handleCsvUpload(event: Event) {
        const input = event.target as HTMLInputElement;
        if (!input.files || input.files.length === 0) return;

        const file = input.files[0];
        const reader = new FileReader();

        reader.onload = async (e) => {
            const text = e.target?.result as string;
            if (!text) return;

            const lines = text.split('\n');
            const passwordsToUpload: Array<{ username: string; website: string; password: string }> = [];

            const headerColumns = lines[0]
                .split(/[,;]/)
                .map((col) => col.trim().toLowerCase());

            const usernameIndex = headerColumns.findIndex(
                (col) => col.includes('username') || col.includes('user') || col === 'login' || col === 'name'
            );
            const passwordIndex = headerColumns.findIndex(
                (col) => col.includes('password') || col.includes('passwort') || col === 'pw'
            );
            const websiteIndex = headerColumns.findIndex(
                (col) => col.includes('website') || col.includes('url') || col.includes('site') || col === 'href'
            );

            const hasHeader = usernameIndex !== -1 || passwordIndex !== -1 || websiteIndex !== -1;
            const startIndex = hasHeader ? 1 : 0;

            for (let i = startIndex; i < lines.length; i++) {
                const line = lines[i].trim();
                if (!line) continue;

                const parts = line.split(/[,;]/).map((p) => p.trim());

                if (parts.length >= 2) {
                    let username = '';
                    let website = '';
                    let password = '';

                    if (hasHeader) {
                        username = usernameIndex >= 0 ? parts[usernameIndex] || '' : '';
                        website = websiteIndex >= 0 ? parts[websiteIndex] || '' : '';
                        password = passwordIndex >= 0 ? parts[passwordIndex] || '' : '';
                    } else {
                        // Fallback for headerless CSV: assume url, username, password column order
                        website = parts[0] || '';
                        username = parts[1] || '';
                        password = parts[2] || '';
                    }

                    if (username && password) {
                        passwordsToUpload.push({ username, website, password });
                    }
                }
            }

            if (passwordsToUpload.length === 0) {
                uploadError = 'No valid entries found in CSV (required columns: username, password)';
                input.value = '';
                return;
            }

            isUploadInProgress = true;
            uploadProgress = 0;
            uploadStatus = `0/${passwordsToUpload.length} uploaded`;
            uploadError = '';

            try {
                const token = localStorage.getItem('userToken');
                if (!token) {
                    uploadError = 'Authentication required. Please log in.';
                    isUploadInProgress = false;
                    input.value = '';
                    return;
                }

                const response = await fetch(`${PUBLIC_API_URL}/upload-csv`, {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'Authorization': `Bearer ${token}`
                    },
                    body: JSON.stringify({ passwords: passwordsToUpload })
                });

                const result = await response.json();

                if (!response.ok) {
                    uploadError = result.error || 'Upload failed';
                    isUploadInProgress = false;
                    input.value = '';
                    return;
                }

                const successCount = result.added || passwordsToUpload.length;
                uploadProgress = (successCount / passwordsToUpload.length) * 100;
                uploadStatus = `${successCount}/${passwordsToUpload.length} uploaded`;

                if (result.errors && result.errors.length > 0) {
                    uploadError = `${result.errors.length} error(s):\n${result.errors.slice(0, 3).join('\n')}`;
                }

                passwordRefreshTrigger.update((value) => value + 1);

                setTimeout(() => {
                    isUploadInProgress = false;
                    uploadProgress = 0;
                    uploadStatus = '';
                    input.value = '';
                }, 3000);
            } catch (error) {
                console.error("CSV upload failed:", error);
                uploadError = 'Connection to server failed';
                isUploadInProgress = false;
                input.value = '';
            }
        };

        reader.readAsText(file);
    }
</script>

<input
    type="file"
    accept=".csv"
    bind:this={fileInput}
    onchange={handleCsvUpload}
    style="display: none;"
/>

<button class="btn-icon-text" onclick={() => fileInput?.click()} title="Upload CSV file">
    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
        <polyline points="17 8 12 3 7 8"></polyline>
        <line x1="12" y1="3" x2="12" y2="15"></line>
    </svg>
    <span>{isUploadInProgress ? 'Uploading...' : 'Upload'}</span>
</button>

{#if isUploadInProgress}
    <div class="upload-progress-container">
        <div class="progress-bar">
            <div class="progress-fill" style="width: {uploadProgress}%"></div>
        </div>
        <p class="progress-text">{uploadStatus}</p>
        {#if uploadError}
            <p class="progress-error">{uploadError}</p>
        {/if}
    </div>
{/if}

<style>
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

    .upload-progress-container {
        position: fixed;
        bottom: 20px;
        right: 20px;
        background-color: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 16px;
        width: 300px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.4);
        z-index: 500;
    }

    .progress-bar {
        width: 100%;
        height: 8px;
        background-color: #334155;
        border-radius: 4px;
        overflow: hidden;
        margin-bottom: 12px;
    }

    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #0284c7, #38bdf8);
        transition: width 0.3s ease;
        border-radius: 4px;
    }

    .progress-text {
        margin: 0;
        font-size: 12px;
        color: #cbd5e1;
        text-align: center;
        font-weight: 500;
    }

    .progress-error {
        margin: 8px 0 0 0;
        font-size: 11px;
        color: #f87171;
        text-align: center;
        white-space: pre-wrap;
        word-break: break-word;
    }
</style>
