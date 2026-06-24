# === Stage 1: Build ===
FROM node:20-alpine AS builder
WORKDIR /build

ARG PUBLIC_API_URL
ENV PUBLIC_API_URL=$PUBLIC_API_URL

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

# === Stage 2: Production ===
FROM node:20-alpine
WORKDIR /app

COPY --from=builder /build/build ./build
COPY --from=builder /build/package.json ./
COPY --from=builder /build/package-lock.json ./

RUN npm ci --omit=dev

EXPOSE 3000
ENV HOST=0.0.0.0
CMD ["node", "build/index.js"]
