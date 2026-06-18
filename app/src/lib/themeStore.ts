import { writable } from 'svelte/store';
import { browser } from '$app/environment';

type Theme = 'light' | 'dark';

function createThemeStore() {
    const { subscribe, set, update } = writable<Theme>('dark');

    return {
        subscribe,
        init() {
            if (!browser) return;
            const saved = localStorage.getItem('theme') as Theme | null;
            const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
            const resolved: Theme = saved ?? (prefersDark ? 'dark' : 'light');
            set(resolved);
            document.documentElement.classList.toggle('dark', resolved === 'dark');
        },
        toggle() {
            update((current) => {
                const next: Theme = current === 'dark' ? 'light' : 'dark';
                if (browser) {
                    localStorage.setItem('theme', next);
                    document.documentElement.classList.toggle('dark', next === 'dark');
                }
                return next;
            });
        }
    };
}

export const theme = createThemeStore();
