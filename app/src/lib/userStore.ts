import { writable } from 'svelte/store';

export interface User {
    email: string;
}

export const userStore = writable<User | null>(null);

// Initialize user from localStorage if available
if (typeof window !== 'undefined') {
    const storedEmail = localStorage.getItem('userEmail');
    if (storedEmail) {
        userStore.set({ email: storedEmail });
    }
}
