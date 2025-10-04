# Tech Standard: Express.js SSR with React Router 7

How to implement server-side rendering using Express.js with React Router 7.

## Overview

React Router 7 provides first-class support for server-side rendering (SSR) using Express.js. This enables:
- Fast initial page loads with server-rendered HTML
- SEO-friendly pages with complete content on first paint
- Progressive enhancement with client-side hydration
- Flexible deployment options (Node.js, Docker, serverless)

## Server Setup

### Basic Express Server

```typescript
// server.ts
import express from "express";
import { createRequestHandler } from "@react-router/express";

const app = express();

// Serve static assets
app.use(express.static("build/client", {
  maxAge: "1y",
  immutable: true
}));

// Handle all routes with React Router
app.all("*", createRequestHandler({
  build: await import("./build/server/index.js"),
}));

const port = process.env.PORT || 3000;
app.listen(port, () => {
  console.log(`Express server listening on port ${port}`);
});
```

### Production Server with Error Handling

```typescript
// server.ts
import express from "express";
import compression from "compression";
import morgan from "morgan";
import { createRequestHandler } from "@react-router/express";

const app = express();

// Production middleware
app.use(compression()); // Gzip compression
app.use(morgan("combined")); // Request logging

// Trust proxy headers (for Railway, ECS)
app.set("trust proxy", 1);

// Health check endpoint (for ECS/Railway)
app.get("/health", (req, res) => {
  res.status(200).json({ status: "healthy" });
});

// Serve static assets with caching
app.use("/assets", express.static("build/client/assets", {
  maxAge: "1y",
  immutable: true
}));

// Serve public files (manifest, icons, etc.)
app.use(express.static("build/client", {
  maxAge: "1h"
}));

// React Router request handler
app.all("*", createRequestHandler({
  build: await import("./build/server/index.js"),
  getLoadContext: (req) => ({
    // Pass Express request context to loaders/actions
    requestId: req.headers["x-request-id"],
    userAgent: req.headers["user-agent"],
  }),
}));

// Global error handler
app.use((err: Error, req: express.Request, res: express.Response, next: express.NextFunction) => {
  console.error("Server error:", err);
  res.status(500).json({
    error: "Internal server error",
    message: process.env.NODE_ENV === "development" ? err.message : undefined
  });
});

const port = process.env.PORT || 3000;
app.listen(port, () => {
  console.log(`Server running on http://localhost:${port}`);
});
```

## SSR Request Handling

### Request Flow

```typescript
// 1. Express receives request
// 2. createRequestHandler processes it through React Router
// 3. Route loaders execute on server
// 4. HTML rendered with data
// 5. Client hydrates with same data

// app/routes/projects.tsx
import type { Route } from "./+types/projects";

export async function loader({ request, context }: Route.LoaderArgs) {
  // Access Express request context
  console.log("Request ID:", context.requestId);

  // Server-side data loading
  const projects = await db.project.findMany({
    orderBy: { createdAt: "desc" },
    take: 20
  });

  return { projects };
}

export default function Projects({ loaderData }: Route.ComponentProps) {
  const { projects } = loaderData;
  // Initial render happens on server
  // Client hydrates with same data
  return (
    <div>
      {projects.map(project => (
        <ProjectCard key={project.id} project={project} />
      ))}
    </div>
  );
}
```

### Streaming SSR (React 18)

```typescript
// server.ts - Enable streaming responses
import { renderToPipeableStream } from "react-dom/server";

app.all("*", async (req, res) => {
  const { pipe } = renderToPipeableStream(
    <RouterProvider />,
    {
      onShellReady() {
        // Start streaming HTML to client
        res.setHeader("Content-Type", "text/html");
        pipe(res);
      },
      onError(error) {
        console.error("SSR error:", error);
        res.status(500);
      }
    }
  );
});
```

## Environment Configuration

### Development vs Production

```typescript
// server.ts
const isDevelopment = process.env.NODE_ENV === "development";

if (isDevelopment) {
  // Development mode: Vite dev server
  const vite = await import("vite");
  const viteDevServer = await vite.createServer({
    server: { middlewareMode: true }
  });

  app.use(viteDevServer.middlewares);

  app.all("*", async (req, res, next) => {
    const build = await viteDevServer.ssrLoadModule("virtual:react-router/server-build");
    return createRequestHandler({ build })(req, res, next);
  });
} else {
  // Production mode: Pre-built assets
  app.all("*", createRequestHandler({
    build: await import("./build/server/index.js")
  }));
}
```

### Environment Variables

```bash
# Server configuration
NODE_ENV=production
PORT=3000
HOST=0.0.0.0

# Database
DATABASE_URL=postgresql://user:pass@host:5432/db

# Session/Auth
SESSION_SECRET=min-32-chars-for-cookie-signing

# OAuth (server-side only)
GOOGLE_CLIENT_SECRET=secret
MICROSOFT_CLIENT_SECRET=secret

# Client-side safe (exposed via VITE_ prefix)
VITE_GOOGLE_CLIENT_ID=client-id
VITE_BASE_URL=https://{product}.railway.app
```

### Type-Safe Environment

```typescript
// lib/env.server.ts (server-only file)
import { z } from "zod";

const envSchema = z.object({
  NODE_ENV: z.enum(["development", "production", "test"]),
  DATABASE_URL: z.string().url(),
  SESSION_SECRET: z.string().min(32),
  PORT: z.string().default("3000"),
});

export const env = envSchema.parse(process.env);
```

## Middleware Integration

### Body Parsing

```typescript
import express from "express";

app.use(express.json()); // Parse JSON bodies
app.use(express.urlencoded({ extended: true })); // Parse form data

// Access in React Router actions
export async function action({ request }: Route.ActionArgs) {
  // Body already parsed by Express middleware
  const formData = await request.formData();
  // Process form data
}
```

### CORS Configuration

```typescript
import cors from "cors";

app.use(cors({
  origin: process.env.VITE_BASE_URL,
  credentials: true, // Allow cookies
  methods: ["GET", "POST", "PUT", "DELETE"],
}));
```

### Security Headers

```typescript
import helmet from "helmet";

app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      scriptSrc: ["'self'", "'unsafe-inline'"],
      styleSrc: ["'self'", "'unsafe-inline'"],
      imgSrc: ["'self'", "data:", "https:"],
    }
  },
  hsts: {
    maxAge: 31536000, // 1 year
    includeSubDomains: true,
  }
}));
```

### Request Logging

```typescript
import morgan from "morgan";

// Development: Detailed logging
if (process.env.NODE_ENV === "development") {
  app.use(morgan("dev"));
}

// Production: JSON logs for CloudWatch
if (process.env.NODE_ENV === "production") {
  app.use(morgan("combined", {
    stream: {
      write: (message) => {
        console.log(JSON.stringify({
          level: "info",
          type: "http",
          message: message.trim()
        }));
      }
    }
  }));
}
```

## Error Handling

### Global Error Handler

```typescript
// Error handler must be last middleware
app.use((err: Error, req: express.Request, res: express.Response, next: express.NextFunction) => {
  console.error("Unhandled error:", err);

  // Don't leak error details in production
  const isDev = process.env.NODE_ENV === "development";

  res.status(500).json({
    error: "Internal server error",
    message: isDev ? err.message : undefined,
    stack: isDev ? err.stack : undefined,
  });
});
```

### React Router Error Boundaries

```typescript
// app/root.tsx
export function ErrorBoundary() {
  const error = useRouteError();

  if (isRouteErrorResponse(error)) {
    return (
      <div>
        <h1>{error.status} {error.statusText}</h1>
        <p>{error.data}</p>
      </div>
    );
  }

  return (
    <div>
      <h1>Unexpected Error</h1>
      <p>Something went wrong.</p>
    </div>
  );
}
```

## Production Deployment

### Build Process

```bash
# Build for production
npm run build

# Output structure:
# build/
#   client/           # Static assets for CDN/nginx
#   server/           # Server bundle for Node.js
```

### Dockerfile for ECS/Railway

```dockerfile
# {product}-webapp/Dockerfile
FROM node:20-alpine AS base

WORKDIR /app

# Install dependencies
FROM base AS deps
COPY package*.json ./
RUN npm ci --production=false

# Build application
FROM base AS build
COPY --from=deps /app/node_modules ./node_modules
COPY . .
RUN npm run build

# Production runtime
FROM base AS runner
ENV NODE_ENV=production

COPY --from=build /app/build ./build
COPY --from=build /app/package*.json ./
RUN npm ci --production

# Health check for ECS/Railway
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD node -e "require('http').get('http://localhost:3000/health', (r) => process.exit(r.statusCode === 200 ? 0 : 1))"

EXPOSE 3000
CMD ["npm", "start"]
```

### Start Script

```json
{
  "scripts": {
    "dev": "react-router dev",
    "build": "react-router build",
    "start": "node --import ./server.ts"
  }
}
```

### Health Checks for ECS

```typescript
// Health check endpoint with dependency checks
app.get("/health", async (req, res) => {
  try {
    // Check database connection
    await db.$queryRaw`SELECT 1`;

    res.status(200).json({
      status: "healthy",
      timestamp: new Date().toISOString(),
      uptime: process.uptime(),
      memory: process.memoryUsage(),
    });
  } catch (error) {
    res.status(503).json({
      status: "unhealthy",
      error: error instanceof Error ? error.message : "Unknown error"
    });
  }
});
```

## Performance Optimization

### Compression

```typescript
import compression from "compression";

// Compress all responses
app.use(compression({
  level: 6, // Balance between speed and compression
  threshold: 1024, // Only compress responses > 1KB
}));
```

### Static Asset Caching

```typescript
// Long-term caching for versioned assets
app.use("/assets", express.static("build/client/assets", {
  maxAge: "1y",
  immutable: true,
  etag: false, // Not needed with immutable
}));

// Short-term caching for unversioned files
app.use(express.static("build/client", {
  maxAge: "1h",
  etag: true,
}));
```

### Resource Hints

```typescript
// app/root.tsx - Add preload/prefetch hints
export function links() {
  return [
    { rel: "preconnect", href: "https://fonts.googleapis.com" },
    { rel: "dns-prefetch", href: "https://api.{product}.com" },
  ];
}
```

## Monitoring & Logging

### Structured Logging

```typescript
// lib/logger.ts
export function log(level: "info" | "error" | "warn", message: string, meta?: object) {
  console.log(JSON.stringify({
    level,
    message,
    timestamp: new Date().toISOString(),
    ...meta
  }));
}

// Usage in server
app.use((req, res, next) => {
  log("info", "HTTP request", {
    method: req.method,
    path: req.path,
    userAgent: req.headers["user-agent"],
  });
  next();
});
```

### Error Tracking

```typescript
// Integrate with error tracking service
app.use((err: Error, req: express.Request, res: express.Response, next: express.NextFunction) => {
  // Send to Sentry/CloudWatch/etc
  if (process.env.SENTRY_DSN) {
    // Sentry.captureException(err);
  }

  // Log to stdout (captured by CloudWatch)
  log("error", "Unhandled exception", {
    error: err.message,
    stack: err.stack,
    path: req.path,
  });

  res.status(500).json({ error: "Internal server error" });
});
```

## Testing

### Integration Tests

```typescript
// tests/server.test.ts
import request from "supertest";
import { app } from "../server";

describe("Express Server", () => {
  it("should render home page", async () => {
    const response = await request(app).get("/");
    expect(response.status).toBe(200);
    expect(response.text).toContain("<!DOCTYPE html>");
  });

  it("should respond to health check", async () => {
    const response = await request(app).get("/health");
    expect(response.status).toBe(200);
    expect(response.body.status).toBe("healthy");
  });

  it("should handle 404 routes", async () => {
    const response = await request(app).get("/non-existent");
    expect(response.status).toBe(404);
  });
});
```

## References

- React Router SSR: https://reactrouter.com/start/framework/rendering
- Express.js: https://expressjs.com/
- @react-router/express: https://www.npmjs.com/package/@react-router/express
- Helmet security: https://helmetjs.github.io/
- Compression: https://github.com/expressjs/compression
