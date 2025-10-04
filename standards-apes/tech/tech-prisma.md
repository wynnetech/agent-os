# Tech Standard: Prisma ORM

How to use Prisma ORM for database access in webapp projects.

## Overview

**Prisma** is the primary ORM for webapp database access in APES projects. It provides:
- Type-safe database queries
- Automatic TypeScript types from schema
- Migration management
- Database introspection
- Schema-first development

**Note**: Data services use SQLAlchemy Core, not Prisma. Webapp uses Prisma for the `public` schema, separate from data service schemas.

## Schema Definition

### Basic Schema Structure

```prisma
// prisma/schema.prisma
generator client {
  provider = "prisma-client-js"
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
}

// User model in public schema
model User {
  id        String   @id @default(cuid())
  email     String   @unique
  name      String?
  createdAt DateTime @default(now())
  updatedAt DateTime @updatedAt

  // Relations
  projects  Project[]
  sessions  Session[]

  @@map("users") // Maps to 'users' table in public schema
}

model Project {
  id          String   @id @default(cuid())
  name        String
  description String?
  status      String   @default("active")
  ownerId     String
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt

  // Relations
  owner       User     @relation(fields: [ownerId], references: [id], onDelete: Cascade)

  @@map("projects")
  @@index([ownerId])
  @@index([status])
}
```

### Schema Separation

```prisma
// Webapp uses public schema (default)
model User {
  id    String @id
  email String @unique
  @@map("users")
  @@schema("public") // Explicit, but public is default
}

// Data services use data schema (SQLAlchemy)
// Not defined in Prisma schema - managed separately
// See: standards-apes/tech/tech-sqlalchemy-core.md
```

### Common Field Patterns

```prisma
model Task {
  // Always use cuid() for IDs (URL-safe, sortable)
  id          String   @id @default(cuid())

  // Required fields
  title       String
  projectId   String

  // Optional fields (nullable)
  description String?
  dueDate     DateTime?

  // Enums for status fields
  status      TaskStatus @default(TODO)
  priority    Priority   @default(MEDIUM)

  // Timestamps on all models
  createdAt   DateTime   @default(now())
  updatedAt   DateTime   @updatedAt

  // Relations with cascade delete
  project     Project    @relation(fields: [projectId], references: [id], onDelete: Cascade)

  // Indexes for query performance
  @@index([projectId])
  @@index([status, priority])
  @@map("tasks")
}

enum TaskStatus {
  TODO
  IN_PROGRESS
  DONE
}

enum Priority {
  LOW
  MEDIUM
  HIGH
  URGENT
}
```

### Relation Patterns

```prisma
// One-to-Many (User has many Projects)
model User {
  id       String    @id @default(cuid())
  projects Project[]
  @@map("users")
}

model Project {
  id      String @id @default(cuid())
  ownerId String
  owner   User   @relation(fields: [ownerId], references: [id], onDelete: Cascade)
  @@map("projects")
}

// Many-to-Many (Projects and Tags)
model Project {
  id   String        @id @default(cuid())
  tags ProjectTag[]
  @@map("projects")
}

model Tag {
  id       String        @id @default(cuid())
  name     String        @unique
  projects ProjectTag[]
  @@map("tags")
}

model ProjectTag {
  projectId String
  tagId     String
  assignedAt DateTime @default(now())

  project   Project @relation(fields: [projectId], references: [id], onDelete: Cascade)
  tag       Tag     @relation(fields: [tagId], references: [id], onDelete: Cascade)

  @@id([projectId, tagId])
  @@map("project_tags")
}
```

## Migrations Workflow

### Creating Migrations

```bash
# Development: Create migration from schema changes
npx prisma migrate dev --name add_task_table

# Migration file created at:
# prisma/migrations/20240101000000_add_task_table/migration.sql

# This command also:
# 1. Applies migration to dev database
# 2. Regenerates Prisma Client
# 3. Updates TypeScript types
```

### Migration Files

```sql
-- prisma/migrations/20240101000000_add_task_table/migration.sql
CREATE TABLE "tasks" (
    "id" TEXT NOT NULL,
    "title" TEXT NOT NULL,
    "description" TEXT,
    "status" TEXT NOT NULL DEFAULT 'TODO',
    "projectId" TEXT NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "tasks_pkey" PRIMARY KEY ("id")
);

CREATE INDEX "tasks_projectId_idx" ON "tasks"("projectId");

ALTER TABLE "tasks" ADD CONSTRAINT "tasks_projectId_fkey"
  FOREIGN KEY ("projectId") REFERENCES "projects"("id") ON DELETE CASCADE ON UPDATE CASCADE;
```

### Production Migrations

```bash
# Production: Apply pending migrations (no generation)
npx prisma migrate deploy

# Check migration status
npx prisma migrate status

# Resolve failed migrations
npx prisma migrate resolve --applied 20240101000000_add_task_table
```

### Migration Best Practices

```bash
# ✅ Always review generated SQL before committing
cat prisma/migrations/20240101000000_add_task_table/migration.sql

# ✅ Test migrations on staging database first
DATABASE_URL="postgresql://..." npx prisma migrate deploy

# ✅ Never edit migration files after creation
# Instead: Create new migration to fix issues

# ✅ Use descriptive migration names
npx prisma migrate dev --name add_user_email_index
npx prisma migrate dev --name make_project_description_optional
```

## CRUD Operations

### Basic Queries

```typescript
import { db } from "@/lib/database";

// Create
export async function createProject(data: { name: string; ownerId: string }) {
  return await db.project.create({
    data: {
      name: data.name,
      ownerId: data.ownerId,
    },
  });
}

// Read one
export async function getProject(id: string) {
  return await db.project.findUnique({
    where: { id },
    include: {
      owner: {
        select: { id: true, name: true, email: true }
      }
    }
  });
}

// Read many with filters
export async function getProjects(ownerId: string, status?: string) {
  return await db.project.findMany({
    where: {
      ownerId,
      ...(status && { status })
    },
    orderBy: { createdAt: "desc" },
    take: 20,
  });
}

// Update
export async function updateProject(id: string, data: { name?: string; description?: string }) {
  return await db.project.update({
    where: { id },
    data,
  });
}

// Delete
export async function deleteProject(id: string) {
  return await db.project.delete({
    where: { id },
  });
}
```

### Advanced Queries

```typescript
// Nested creates (create related records)
export async function createProjectWithTasks(data: {
  name: string;
  ownerId: string;
  tasks: { title: string; description?: string }[];
}) {
  return await db.project.create({
    data: {
      name: data.name,
      ownerId: data.ownerId,
      tasks: {
        create: data.tasks,
      }
    },
    include: {
      tasks: true,
    }
  });
}

// Complex filters with OR/AND
export async function searchProjects(query: string, ownerId: string) {
  return await db.project.findMany({
    where: {
      ownerId,
      OR: [
        { name: { contains: query, mode: "insensitive" } },
        { description: { contains: query, mode: "insensitive" } },
      ],
    },
  });
}

// Aggregations
export async function getProjectStats(ownerId: string) {
  const stats = await db.project.groupBy({
    by: ["status"],
    where: { ownerId },
    _count: true,
  });

  return stats.reduce((acc, stat) => {
    acc[stat.status] = stat._count;
    return acc;
  }, {} as Record<string, number>);
}

// Pagination
export async function getPaginatedProjects(
  ownerId: string,
  page: number = 1,
  pageSize: number = 20
) {
  const skip = (page - 1) * pageSize;

  const [projects, total] = await Promise.all([
    db.project.findMany({
      where: { ownerId },
      skip,
      take: pageSize,
      orderBy: { createdAt: "desc" },
    }),
    db.project.count({ where: { ownerId } }),
  ]);

  return {
    projects,
    pagination: {
      page,
      pageSize,
      total,
      totalPages: Math.ceil(total / pageSize),
    },
  };
}
```

### Transactions

```typescript
// Use transactions for data consistency
export async function transferProjectOwnership(
  projectId: string,
  fromUserId: string,
  toUserId: string
) {
  return await db.$transaction(async (tx) => {
    // Verify current owner
    const project = await tx.project.findUnique({
      where: { id: projectId },
      select: { ownerId: true }
    });

    if (project?.ownerId !== fromUserId) {
      throw new Error("Unauthorized");
    }

    // Update project owner
    const updatedProject = await tx.project.update({
      where: { id: projectId },
      data: { ownerId: toUserId },
    });

    // Log ownership transfer
    await tx.auditLog.create({
      data: {
        action: "TRANSFER_OWNERSHIP",
        projectId,
        fromUserId,
        toUserId,
      }
    });

    return updatedProject;
  });
}
```

## Type Safety with TypeScript

### Generated Types

```typescript
// Prisma automatically generates types from schema
import { Prisma, Project, User, TaskStatus } from "@prisma/client";

// Use generated types
type ProjectWithOwner = Prisma.ProjectGetPayload<{
  include: { owner: true };
}>;

type ProjectWithTasks = Prisma.ProjectGetPayload<{
  include: { tasks: true };
}>;

// Create custom input types
type CreateProjectInput = Prisma.ProjectCreateInput;
type UpdateProjectInput = Prisma.ProjectUpdateInput;

// Partial updates
type PartialProject = Partial<Project>;
```

### Custom Query Types

```typescript
// Type-safe query result helpers
export async function getProjectWithDetails(id: string) {
  return await db.project.findUnique({
    where: { id },
    include: {
      owner: {
        select: { id: true, name: true, email: true }
      },
      tasks: {
        where: { status: "TODO" },
        orderBy: { createdAt: "desc" },
        take: 10,
      }
    }
  });
}

// TypeScript infers the exact return type
type ProjectDetails = Awaited<ReturnType<typeof getProjectWithDetails>>;
// Result:
// {
//   id: string;
//   name: string;
//   description: string | null;
//   owner: { id: string; name: string | null; email: string };
//   tasks: Task[];
// } | null
```

### Validation with Zod

```typescript
import { z } from "zod";

// Schema for input validation
const CreateProjectSchema = z.object({
  name: z.string().min(1).max(100),
  description: z.string().max(500).optional(),
  ownerId: z.string().cuid(),
});

// Use in React Router action
export async function action({ request }: Route.ActionArgs) {
  const formData = await request.formData();

  const result = CreateProjectSchema.safeParse({
    name: formData.get("name"),
    description: formData.get("description"),
    ownerId: formData.get("ownerId"),
  });

  if (!result.success) {
    return { errors: result.error.flatten() };
  }

  const project = await db.project.create({
    data: result.data,
  });

  return redirect(`/projects/${project.id}`);
}
```

## Testing with Prisma

### Test Database Setup

```typescript
// tests/setup.ts
import { db } from "@/lib/database";

export async function setupTestDb() {
  // Clean database before tests
  await db.task.deleteMany();
  await db.project.deleteMany();
  await db.user.deleteMany();
}

export async function teardownTestDb() {
  await db.$disconnect();
}

// tests/project.test.ts
import { describe, it, expect, beforeEach } from "vitest";
import { setupTestDb } from "./setup";

describe("Project CRUD", () => {
  beforeEach(async () => {
    await setupTestDb();
  });

  it("should create project", async () => {
    const user = await db.user.create({
      data: { email: "test@example.com", name: "Test User" }
    });

    const project = await db.project.create({
      data: {
        name: "Test Project",
        ownerId: user.id,
      }
    });

    expect(project.name).toBe("Test Project");
    expect(project.ownerId).toBe(user.id);
  });
});
```

### Mock Prisma Client

```typescript
// tests/mocks/prisma.ts
import { PrismaClient } from "@prisma/client";
import { mockDeep, mockReset, DeepMockProxy } from "vitest-mock-extended";

export type MockPrisma = DeepMockProxy<PrismaClient>;

export const mockPrisma = mockDeep<PrismaClient>();

beforeEach(() => {
  mockReset(mockPrisma);
});

// tests/project.service.test.ts
import { mockPrisma } from "./mocks/prisma";

it("should get project by id", async () => {
  const mockProject = {
    id: "123",
    name: "Test Project",
    ownerId: "456",
  };

  mockPrisma.project.findUnique.mockResolvedValue(mockProject);

  const result = await getProject("123");

  expect(result).toEqual(mockProject);
  expect(mockPrisma.project.findUnique).toHaveBeenCalledWith({
    where: { id: "123" }
  });
});
```

## Database Configuration

### Connection Setup

```typescript
// lib/database.ts
import { PrismaClient } from "@prisma/client";

// Singleton pattern for Prisma Client
const globalForPrisma = globalThis as unknown as {
  prisma: PrismaClient | undefined;
};

export const db =
  globalForPrisma.prisma ??
  new PrismaClient({
    log: process.env.NODE_ENV === "development" ? ["query", "error", "warn"] : ["error"],
  });

if (process.env.NODE_ENV !== "production") {
  globalForPrisma.prisma = db;
}

// Graceful shutdown
process.on("beforeExit", async () => {
  await db.$disconnect();
});
```

### Connection Pooling

```prisma
// prisma/schema.prisma
datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
  // Connection pooling with PgBouncer
  // directUrl = env("DIRECT_DATABASE_URL") // For migrations
}
```

```bash
# .env
# Standard connection (pooled via Railway/RDS Proxy)
DATABASE_URL="postgresql://user:pass@host:5432/db?pgbouncer=true&connection_limit=10"

# Direct connection for migrations (bypasses pooler)
DIRECT_DATABASE_URL="postgresql://user:pass@host:5432/db"
```

### Performance Tuning

```typescript
// Configure connection pool
const db = new PrismaClient({
  datasources: {
    db: {
      url: process.env.DATABASE_URL,
    },
  },
  // Log slow queries in development
  log: [
    { emit: "event", level: "query" },
    { emit: "stdout", level: "error" },
  ],
});

// Log slow queries (> 100ms)
db.$on("query", (e) => {
  if (e.duration > 100) {
    console.warn("Slow query detected:", {
      query: e.query,
      duration: `${e.duration}ms`,
    });
  }
});
```

## Best Practices

### Query Optimization

```typescript
// ❌ Bad: N+1 query problem
const projects = await db.project.findMany();
for (const project of projects) {
  const owner = await db.user.findUnique({ where: { id: project.ownerId } });
  // This executes N separate queries
}

// ✅ Good: Use include to fetch relations
const projects = await db.project.findMany({
  include: { owner: true },
});

// ✅ Even better: Select only needed fields
const projects = await db.project.findMany({
  select: {
    id: true,
    name: true,
    owner: {
      select: { id: true, name: true }
    }
  }
});
```

### Error Handling

```typescript
import { Prisma } from "@prisma/client";

export async function createUser(email: string, name: string) {
  try {
    return await db.user.create({
      data: { email, name },
    });
  } catch (error) {
    if (error instanceof Prisma.PrismaClientKnownRequestError) {
      // Unique constraint violation
      if (error.code === "P2002") {
        throw new Error("Email already exists");
      }
      // Foreign key constraint violation
      if (error.code === "P2003") {
        throw new Error("Referenced record does not exist");
      }
    }
    throw error;
  }
}
```

### Soft Deletes

```prisma
model Project {
  id        String    @id @default(cuid())
  name      String
  deletedAt DateTime? // Null = active, not null = deleted
  @@map("projects")
}
```

```typescript
// Soft delete
export async function softDeleteProject(id: string) {
  return await db.project.update({
    where: { id },
    data: { deletedAt: new Date() },
  });
}

// Query only active records
export async function getActiveProjects() {
  return await db.project.findMany({
    where: { deletedAt: null },
  });
}
```

## References

- Prisma docs: https://www.prisma.io/docs
- Prisma schema reference: https://www.prisma.io/docs/reference/api-reference/prisma-schema-reference
- Prisma Client API: https://www.prisma.io/docs/reference/api-reference/prisma-client-reference
- Migrations: https://www.prisma.io/docs/concepts/components/prisma-migrate
- PostgreSQL standards: `standards-apes/tech/tech-postgresql.md`
