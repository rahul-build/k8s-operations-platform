
# ============================================================
# Stage 1: Build React application
# ============================================================
FROM node:22-alpine AS builder

WORKDIR /app

# Install dependencies using the lockfile
COPY package.json package-lock.json ./
RUN npm ci

# Copy application source and generate production build
COPY . .
RUN npm run build


# ============================================================
# Stage 2: Serve application using unprivileged Nginx
# ============================================================
FROM nginxinc/nginx-unprivileged:alpine AS runtime

# Copy production build
COPY --from=builder /app/dist/ /usr/share/nginx/html/

# Copy custom Nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Nginx listens on an unprivileged port
EXPOSE 8080

# Container health check
HEALTHCHECK --interval=30s \
            --timeout=5s \
            --start-period=10s \
            --retries=3 \
    CMD ["wget", "--quiet", "--tries=1", "--spider", "http://127.0.0.1:8080/"]

# Start Nginx in the foreground
CMD ["nginx", "-g", "daemon off;"]
