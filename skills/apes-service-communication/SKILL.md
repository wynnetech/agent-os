---
description: Service communication patterns for multi-tier APES architectures. Use when designing API contracts, choosing SSR vs client-side fetch, documenting endpoints in specs, or discussing webapp-to-data-api communication.
---

> **When using this Skill, start your response with:** 📚 Using skill: apes-service-communication

# Service Communication Patterns

Standardized patterns for API communication between services in multi-tier APES architectures.

## Endpoint Notation Standard

Use this notation in specs, ADRs, and code comments to clearly document API contracts:

### Format

```
[component:visibility] METHOD /path
```

### Component Types

- **`data-api`** - FastAPI service ({product}-data), handles business logic
- **`webapp`** - React Router 7 application ({product}-webapp), handles user interface

### Visibility Types

- **`internal`** - Private subnet only, service discovery DNS, VPC traffic only
- **`public`** - CloudFlare/ALB-accessible, requires security hardening
- **`ssr-loader`** - Server-side code only, not an HTTP endpoint

### Examples

```markdown
[data-api:internal] GET /api/v1/dashboard/{ba}/daily-pulse
[webapp:public] POST /api/chat/query
[webapp:ssr-loader] daily-pulse.tsx loader → data-api
```

### When to Use Each Notation

| Notation | Use When | Example |
|----------|----------|---------|
| `[data-api:internal]` | FastAPI endpoint, called by webapp only | Analytics endpoint |
| `[webapp:public]` | React Router route, browser-accessible | Chat/search proxy |
| `[webapp:ssr-loader]` | Server-side code, no public endpoint | Dashboard loader |

## Network Topology

```
┌──────────────────────────────────────────────────────────────┐
│ User's Browser (Public Internet)                             │
│                                                               │
│ Can Access:                                                   │
│   ✅ [webapp:public] routes (via CloudFlare)                 │
│                                                               │
│ Cannot Access:                                                │
│   ❌ [data-api:internal] endpoints (private subnet)          │
│   ❌ [webapp:ssr-loader] code (server-side only)             │
└──────────────────────────────────────────────────────────────┘
                        ↓
                  HTTPS via CloudFlare
                        ↓
┌──────────────────────────────────────────────────────────────┐
│ Webapp Service (ECS Fargate, Private Subnet)                 │
│                                                               │
│ Handles:                                                      │
│   • [webapp:public] routes → Browser requests                │
│   • [webapp:ssr-loader] code → Server-side rendering         │
│                                                               │
│ Can Access:                                                   │
│   ✅ [data-api:internal] via service discovery               │
│   ✅ PostgreSQL (Supabase)                                   │
└──────────────────────────────────────────────────────────────┘
                        ↓
            Internal DNS: data-api.{product}.internal:8000
                        ↓
┌──────────────────────────────────────────────────────────────┐
│ Data-API Service (ECS Fargate, Private Subnet)               │
│                                                               │
│ Provides:                                                     │
│   • [data-api:internal] endpoints (FastAPI)                  │
│   • Business logic, analytics, LLM orchestration             │
│                                                               │
│ Security:                                                     │
│   ❌ No public IP                                            │
│   ❌ No Application Load Balancer                            │
│   ✅ Service discovery only                                  │
│   ✅ VPC traffic only                                        │
└──────────────────────────────────────────────────────────────┘
```

## SSR vs Client-Side Decision Tree

```
┌─────────────────────────────────────────────────────────────┐
│ Is data needed for initial page render (above the fold)?    │
└─────────────────────────────────────────────────────────────┘
            │
     YES ───┴─── NO (data below fold / optional)
      │                    │
      ▼                    ▼
┌──────────────┐    ┌──────────────────────────────────┐
│ Use SSR      │    │ Consider client-side             │
│ (default)    │    │ (progressive enhancement)        │
└──────────────┘    └──────────────────────────────────┘
                                │
                                ▼
                    ┌───────────────────────────────────┐
                    │ Will operation take >1 second?    │
                    └───────────────────────────────────┘
                                │
                         NO ────┴──── YES
                          │              │
                          ▼              ▼
                    Use SSR       ┌─────────────────────────┐
                    (fast enough) │ Would blank page for    │
                                  │ >1s hurt UX?            │
                                  └─────────────────────────┘
                                          │
                                   NO ────┴──── YES
                                    │              │
                                    ▼              ▼
                            Use SSR          Use Client-Side
                         (accept slow)       (progressive load)
```

### Pattern Examples

**SSR (Default):**
- Dashboard metrics (<500ms, needed for render)
- User settings (<200ms, needed for page)
- List views (<300ms, initial content)

**Client-Side (Exception):**
- AI/LLM responses (3s generation, would block render)
- Chat queries (user-triggered, real-time)
- Search results (debounced input, progressive)

## Pattern A: SSR Loader (Default)

Use for 90% of features. Simple, secure, fast.

### Implementation

**Webapp Loader** (server-side):
```typescript
// app/routes/dashboard.tsx
// Notation: [webapp:ssr-loader] → [data-api:internal]

export async function loader({ params }: Route.LoaderArgs) {
  const computeService = getComputeService();

  // Call data-api internally (VPC traffic)
  const data = await computeService.getDashboard(params.id);

  return { data }; // Page renders with data ready
}

export default function Dashboard({ loaderData }: Route.ComponentProps) {
  const { data } = loaderData;
  return <div>{/* Render immediately */}</div>;
}
```

**Data-API Endpoint**:
```python
# Notation: [data-api:internal] GET /api/v1/dashboard/{id}

@router.get("/api/v1/dashboard/{id}")
async def get_dashboard(id: str, db = Depends(get_db)):
    """
    Called by: [webapp:ssr-loader] only
    Security: Internal VPC traffic only
    """
    return await db.get_dashboard(id)
```

## Pattern B: Client-Side Fetch (Exception)

Use only when SSR would hurt UX (>1s operations).

### Implementation

**Browser Component**:
```typescript
// app/components/NarrativeDisplay.tsx

function NarrativeDisplay({ id }: Props) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Calls: [webapp:public] GET /api/narrative/{id}
    fetch(`/api/narrative/${id}`)
      .then(res => res.json())
      .then(data => {
        setData(data);
        setLoading(false);
      });
  }, [id]);

  if (loading) return <Skeleton />;
  return <div>{data}</div>;
}
```

**Webapp API Route** (secure proxy):
```typescript
// app/routes/api.narrative.$id.tsx
// Notation: [webapp:public] GET /api/narrative/{id}

export async function loader({ params }: Route.LoaderArgs) {
  // 1. Input validation (required for public endpoints)
  if (!isValid(params.id)) {
    return Response.json({ error: "Invalid" }, { status: 400 });
  }

  // 2. Call data-api internally
  try {
    const computeService = getComputeService();
    const data = await computeService.getNarrative(params.id);

    return Response.json({ data }, {
      headers: { "Cache-Control": "public, max-age=3600" }
    });
  } catch (error) {
    return Response.json({ error: "Failed" }, { status: 500 });
  }
}
```

## Security Requirements

### For [data-api:internal]

- No public IP, no ALB
- Service discovery via AWS Cloud Map
- VPC trust model (no authentication)
- Input validation still required

### For [webapp:public]

Required hardening:
- Input validation (all parameters)
- Error sanitization (no stack traces)
- Rate limiting (recommended)
- Cache headers (performance)

## Spec Notation Examples

### SSR Pattern
```markdown
### API Contracts

**Endpoint**: [data-api:internal] GET /api/v1/dashboard/{id}
**Access Pattern**: [webapp:ssr-loader] dashboard.tsx loader
**Security**: Internal-only, VPC trust
**Performance**: Target <500ms
```

### Client-Side Pattern
```markdown
### API Contracts

**Public**: [webapp:public] GET /api/narrative/{id}
**Internal**: [data-api:internal] GET /api/v1/narrative/{id}
**Access Pattern**: Browser → [webapp:public] → [data-api:internal]
**Rationale**: 3s LLM generation would block SSR
```

## Key Principle

**Minimize public endpoints.** Default to SSR unless client-side fetch significantly improves user experience.

## Related Skills

- **apes-fastapi** - Data-API implementation patterns
- **apes-react-router** - Webapp route/loader patterns
- **apes-aws** - ECS service discovery configuration
