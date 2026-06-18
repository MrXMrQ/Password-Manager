<script lang="ts">
    import { PUBLIC_API_URL } from "$env/static/public";
    import { passwordRefreshTrigger } from "$lib/passwordRefreshStore";

    let fileInput = $state<HTMLInputElement | null>(null);
    let isUploading = $state(false);
    let uploadProgress = $state(0);
    let uploadStatus = $state("");
    let uploadError = $state("");

    async function handleCsvUpload(event: Event) {
        const input = event.target as HTMLInputElement;
        if (!input.files || input.files.length === 0) return;

        const reader = new FileReader();
        reader.onload = async (e) => {
            const text = e.target?.result as string;
            if (!text) return;

            const lines = text.split("\n");
            const toUpload: Array<{ username: string; website: string; password: string }> = [];

            // Strip surrounding quotes from a CSV field and unescape doubled quotes
            function unquote(val: string): string {
                const v = val.trim();
                if (v.startsWith('"') && v.endsWith('"')) return v.slice(1, -1).replace(/""/g, '"');
                if (v.startsWith("'") && v.endsWith("'")) return v.slice(1, -1);
                return v;
            }

            const headers = lines[0].split(/[,;]/).map(c => unquote(c).toLowerCase());
            const ui = headers.findIndex(c => c.includes("username") || c.includes("user") || c === "login" || c === "name");
            const pi = headers.findIndex(c => c.includes("password") || c.includes("passwort") || c === "pw");
            const wi = headers.findIndex(c => c.includes("website") || c.includes("url") || c.includes("site") || c === "href");

            const hasHeader = ui !== -1 || pi !== -1 || wi !== -1;
            const start = hasHeader ? 1 : 0;

            for (let i = start; i < lines.length; i++) {
                const parts = lines[i].trim().split(/[,;]/).map(p => unquote(p));
                if (parts.length < 2) continue;
                const username = hasHeader ? (ui >= 0 ? parts[ui] || "" : "") : parts[1] || "";
                const password = hasHeader ? (pi >= 0 ? parts[pi] || "" : "") : parts[2] || "";
                const website  = hasHeader ? (wi >= 0 ? parts[wi] || "" : "") : parts[0] || "";
                if (username && password) toUpload.push({ username, password, website });
            }

            if (toUpload.length === 0) {
                uploadError = "No valid entries found in CSV (required: username, password)";
                input.value = "";
                return;
            }

            isUploading = true;
            uploadProgress = 0;
            uploadStatus = `0/${toUpload.length} uploaded`;
            uploadError = "";

            try {
                const token = localStorage.getItem("userToken");
                if (!token) { uploadError = "Authentication required."; isUploading = false; input.value = ""; return; }

                const res = await fetch(`${PUBLIC_API_URL}/upload-csv`, {
                    method: "POST",
                    headers: { "Content-Type": "application/json", "Authorization": `Bearer ${token}` },
                    body: JSON.stringify({ passwords: toUpload })
                });

                const result = await res.json();
                if (!res.ok) { uploadError = result.error || "Upload failed"; isUploading = false; input.value = ""; return; }

                const added = result.added || toUpload.length;
                uploadProgress = (added / toUpload.length) * 100;
                uploadStatus = `${added}/${toUpload.length} uploaded`;
                if (result.errors?.length) uploadError = `${result.errors.length} error(s):\n${result.errors.slice(0, 3).join("\n")}`;

                passwordRefreshTrigger.update(v => v + 1);
                setTimeout(() => { isUploading = false; uploadProgress = 0; uploadStatus = ""; input.value = ""; }, 3000);
            } catch (error) {
                console.error("CSV upload failed:", error);
                uploadError = "Connection to server failed";
                isUploading = false;
                input.value = "";
            }
        };
        reader.readAsText(input.files[0]);
    }
</script>

<input type="file" accept=".csv" bind:this={fileInput} onchange={handleCsvUpload} style="display: none;" />

<button class="btn-upload" onclick={() => fileInput?.click()} title="Upload CSV" disabled={isUploading}>
    <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
        <polyline points="17 8 12 3 7 8"/>
        <line x1="12" y1="3" x2="12" y2="15"/>
    </svg>
    <span>{isUploading ? "Uploading..." : "Upload"}</span>
</button>

{#if isUploading}
    <div class="toast">
        <div class="progress-track">
            <div class="progress-fill" style="width: {uploadProgress}%"></div>
        </div>
        <p class="toast-status">{uploadStatus}</p>
        {#if uploadError}
            <p class="toast-error">{uploadError}</p>
        {/if}
    </div>
{/if}

<style>
    .btn-upload {
        display: flex;
        align-items: center;
        gap: 6px;
        background-color: var(--color-surface-variant);
        border: 1px solid var(--color-border);
        color: var(--color-text-secondary);
        padding: 7px 14px;
        border-radius: var(--radius-md);
        font-size: 13px;
        font-weight: 500;
        cursor: pointer;
        transition: background-color 0.15s, color 0.15s;
    }

    .btn-upload:hover:not(:disabled) {
        background-color: var(--color-border);
        color: var(--color-text);
    }

    .btn-upload:disabled { opacity: 0.5; cursor: not-allowed; }

    .toast {
        position: fixed;
        bottom: 24px;
        right: 24px;
        width: 280px;
        background-color: var(--color-surface);
        border: 1px solid var(--color-border);
        border-radius: var(--radius-lg);
        padding: 16px;
        box-shadow: var(--shadow-lg);
        z-index: 500;
    }

    .progress-track {
        width: 100%;
        height: 4px;
        background-color: var(--color-border);
        border-radius: 2px;
        overflow: hidden;
        margin-bottom: 10px;
    }

    .progress-fill {
        height: 100%;
        background: var(--color-primary);
        border-radius: 2px;
        transition: width 0.3s ease;
    }

    .toast-status { margin: 0; font-size: 12px; color: var(--color-text-secondary); text-align: center; }
    .toast-error { margin: 6px 0 0; font-size: 11px; color: var(--color-error); white-space: pre-wrap; word-break: break-word; }
</style>
