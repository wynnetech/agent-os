---
description: React Router v7 patterns for SSR web applications. Use when working with React Router routes, loaders, actions, TypeScript components, Prisma database queries, shadcn/ui components, or discussing frontend architecture patterns.
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-react-router

# React Router v7 Patterns

Technology-specific guidelines for React Router v7 including TypeScript, React, Prisma, and shadcn/ui patterns.

## Route Configuration

### routes.ts Pattern
```typescript
// app/routes.ts - Define routes using configuration API
import { type RouteConfig, route, index, layout } from "@react-router/dev/routes";

export default [
  layout("layouts/dashboard.tsx", [
    index("routes/home.tsx"),
    route("projects", "routes/projects.tsx", [
      index("routes/projects/index.tsx"),
      route(":projectId", "routes/projects/project.tsx"),
    ]),
  ]),
  route("about", "routes/about.tsx"),
] satisfies RouteConfig;
```

### Route File Structure
```
app/
├── routes.ts              # Route configuration
├── routes/
│   ├── home.tsx          # / route
│   ├── about.tsx         # /about route
│   └── projects/
│       ├── index.tsx     # /projects index
│       └── project.tsx   # /projects/:projectId
└── layouts/
    └── dashboard.tsx     # Shared layout
```

## Data Loading Patterns

### Loader with Type Safety
```typescript
import type { Route } from "./+types/project";

export async function loader({ params, request }: Route.LoaderArgs) {
  const projectId = z.string().uuid().parse(params.projectId);

  const project = await db.project.findUnique({
    where: { id: projectId },
    include: { tasks: true }
  });

  if (!project) {
    throw new Response('Project not found', { status: 404 });
  }

  return { project };
}

// Component receives typed loaderData
export default function ProjectPage({ loaderData }: Route.ComponentProps) {
  const { project } = loaderData;
  return <div>{project.name}</div>;
}
```

### Action with Intent Pattern
```typescript
import type { Route } from "./+types/project";
import { redirect } from "react-router";

export async function action({ request, params }: Route.ActionArgs) {
  const formData = await request.formData();
  const intent = formData.get('intent');

  switch (intent) {
    case 'create': {
      const result = await createProject(formData);
      if (!result.success) {
        return { errors: result.errors };
      }
      return redirect(`/projects/${result.data.id}`);
    }
    case 'delete': {
      await db.project.delete({ where: { id: params.projectId } });
      return redirect('/projects');
    }
    default:
      throw new Response('Invalid action', { status: 400 });
  }
}
```

## TypeScript Patterns

### Type Definitions
```typescript
// Use explicit return types
export function calculateTax(amount: number): number {
  return amount * 0.08;
}

// Use const assertions for immutable data
const PAYMENT_METHODS = ['credit', 'debit', 'paypal'] as const;
type PaymentMethod = typeof PAYMENT_METHODS[number];

// Prefer interfaces for object shapes
interface User {
  id: string;
  email: string;
  createdAt: Date;
}

// Use utility types for transformations
type CreateUserInput = Omit<User, 'id' | 'createdAt'>;
```

### Result Pattern for Error Handling
```typescript
type Result<T, E = Error> =
  | { success: true; data: T }
  | { success: false; error: E };

class ValidationError extends Error {
  constructor(
    message: string,
    public field: string,
    public code: string
  ) {
    super(message);
    this.name = 'ValidationError';
  }
}
```

## Component Patterns

### Component Structure Order
```typescript
interface ComponentProps {
  // Props interface at the top
}

export function ComponentName({ prop1, prop2 }: ComponentProps) {
  // 1. Hooks (useState, useEffect, etc.)
  // 2. Computed values and derived state
  // 3. Event handlers
  // 4. Effects
  // 5. Early returns/conditional rendering
  // 6. Main render
}
```

### shadcn/ui Usage
```typescript
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export function ProjectCard({ project }: { project: Project }) {
  return (
    <Card className="hover:shadow-md transition-shadow">
      <CardHeader>
        <CardTitle>{project.name}</CardTitle>
      </CardHeader>
      <CardContent>
        <p className="text-muted-foreground">{project.description}</p>
        <div className="flex gap-2 mt-4">
          <Button size="sm" variant="outline">Edit</Button>
          <Button size="sm" variant="destructive">Delete</Button>
        </div>
      </CardContent>
    </Card>
  );
}
```

## Database Patterns (Prisma)

### Schema Conventions
```prisma
model User {
  id        String   @id @default(cuid())
  email     String   @unique
  name      String?
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt

  projects Project[] @relation("UserProjects")

  @@map("users") // Map to snake_case table names
}
```

### Query Patterns
```typescript
// Reusable query functions with selected fields
export async function findProjectWithTasks(projectId: string) {
  return await db.project.findUnique({
    where: { id: projectId },
    include: {
      tasks: {
        orderBy: { createdAt: 'desc' },
        select: { id: true, title: true, status: true }
      }
    }
  });
}

// Transactions for data consistency
export async function createProjectWithTask(projectData, taskData) {
  return await db.$transaction(async (tx) => {
    const project = await tx.project.create({ data: projectData });
    const task = await tx.task.create({
      data: { ...taskData, projectId: project.id }
    });
    return { project, task };
  });
}
```

## Input Validation (Zod)

```typescript
import { z } from "zod";

const CreateProjectSchema = z.object({
  name: z.string().min(1, "Project name required").max(100),
  description: z.string().max(500).optional(),
});

export async function action({ request }: ActionFunctionArgs) {
  const formData = await request.formData();
  const result = CreateProjectSchema.safeParse({
    name: formData.get("name"),
    description: formData.get("description"),
  });

  if (!result.success) {
    return json({ errors: result.error.flatten() }, { status: 400 });
  }

  // Process valid data
}
```

## File Organization

### Folder Structure
```
app/
├── components/
│   ├── ui/              # shadcn/ui components
│   ├── project/         # Domain-specific components
│   └── layout/          # Layout components
├── lib/
│   ├── utils.ts         # General utilities (cn, etc.)
│   ├── auth.ts          # Authentication utilities
│   └── database.ts      # Database configuration
├── types/               # TypeScript definitions
├── hooks/               # Custom React hooks
└── routes/              # Route files
```

### Import Ordering
```typescript
// 1. React and external libraries
import React from 'react';
import { z } from 'zod';

// 2. Internal imports (absolute paths)
import { Button } from '@/components/ui/Button';
import { UserService } from '@/lib/UserService';

// 3. Relative imports
import { ProjectCardSkeleton } from './ProjectCardSkeleton';
```

## Session Management

```typescript
import { createCookieSessionStorage } from "react-router";

export const sessionStorage = createCookieSessionStorage({
  cookie: {
    name: "__session",
    httpOnly: true,
    maxAge: 60 * 60 * 24 * 7, // 7 days
    path: "/",
    sameSite: "lax",
    secrets: [process.env.SESSION_SECRET!],
    secure: process.env.NODE_ENV === "production",
  },
});
```

## Protected Routes

```typescript
export async function loader({ request }: LoaderFunctionArgs) {
  const user = await getAuthenticatedUser(request);
  if (!user) {
    throw redirect("/login?message=Please sign in to continue");
  }
  return json({ user });
}
```

## Performance

### Core Web Vitals Targets
- **LCP**: < 2.5s
- **FID**: < 100ms
- **CLS**: < 0.1

### Optimization Patterns
```typescript
// Code splitting
const Dashboard = lazy(() => import('./Dashboard'));

// Optimize queries - only select needed fields
const projects = await db.project.findMany({
  select: { id: true, name: true, status: true },
  take: 20,
  orderBy: { updatedAt: 'desc' }
});

// Caching headers
export function headers() {
  return { "Cache-Control": "public, max-age=300" };
}
```

## Related Skills

- **apes-terraform** - Infrastructure patterns
- **apes-aws** - AWS deployment patterns
