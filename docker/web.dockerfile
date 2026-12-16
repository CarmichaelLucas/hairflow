FROM node:22.12-alpine

ENV NODE_OPTIONS="--max-old-space-size=4096"
WORKDIR /app

COPY ./web/hairflow/package.json ./
COPY ./web/hairflow/package-lock.json ./

RUN corepack enable || true
RUN npm ci

COPY ./web/hairflow/ ./

EXPOSE 5173