# Service Communication Patterns

Standardized patterns for API communication between GridPulse services with clear endpoint notation.

**Related ADR**: [2025-10-30 API Communication Patterns](../../../../docs/adr/2025-10-30-product-adr-api-communication-patterns.md)

---

## 1. Endpoint Notation Standard

### Format

```
[component:visibility] METHOD /path
```

### Component Types

- **`data-api`** - FastAPI service (gridpulse-data), handles business logic
- **`webapp`** - React Router 7 application (gridpulse-webapp), handles user interface

### Visibility Types

- **`internal`** - Private subnet only, service discovery DNS, VPC traffic only
- **`public`** - CloudFlare-accessible, requires security hardening
- **`ssr-loader`** - Server-side code only, not an HTTP endpoint

### Examples

```markdown
[data-api:internal] GET /api/v1/dashboard/{ba}/daily-pulse
[webapp:public] POST /api/chat/query
[webapp:ssr-loader] daily-pulse.tsx loader → data-api
```

###  When to Use Each Notation

| Notation | Use When | Example |
|----------|----------|---------|
| `[data-api:internal]` | FastAPI endpoint, called by webapp only | Epic 1 daily pulse endpoint |
| `[webapp:public]` | React Router route, browser-accessible | Epic 7 narrative proxy |
| `[webapp:ssr-loader]` | Server-side code, no public endpoint | Epic 1 loader function |

---

## 2. Architecture Overview

### Network Topology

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
            Internal DNS: data-api.gridpulse.internal:8000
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
                        ↓
                  PostgreSQL
                (Supabase, Public with Auth)
```

### Service Discovery Configuration

```bash
# Webapp environment variable
COMPUTE_SERVICE_URL=http://data-api.gridpulse.internal:8000

# AWS Cloud Map configuration
Namespace: gridpulse.internal (private DNS)
Service: data-api
Port: 8000
Protocol: HTTP
```

---

## 3. Pattern A: SSR Loader (Default)

### When to Use

**Default pattern for all features.** Use unless exception criteria apply (see Pattern B).

✅ **Use SSR when:**
- Data needed for initial page render
- Operation completes in reasonable time (<2s acceptable)
- Data doesn't change based on user interaction
- SEO matters (data in initial HTML)

### Notation

```markdown
[webapp:ssr-loader] → [data-api:internal] GET /endpoint
```

### Implementation Example (Epic 1 Daily Pulse)

**Webapp SSR Loader**:
```typescript
// File: gridpulse-webapp/app/routes/daily-pulse.tsx
// Notation: [webapp:ssr-loader] → [data-api:internal]

export async function loader({ params }: Route.LoaderArgs) {
  const { ba, date } = params;

  // 1. Server-side validation
  validateBA(ba);
  validateDate(date);

  // 2. Get compute service (server-side factory)
  const computeService = getComputeService();

  // 3. Call data-api internally
  // Target: [data-api:internal] GET /api/v1/dashboard/{ba}/daily-pulse
  const dailyPulseData = await computeService.getDailyPulse(
    ba.toUpperCase(),
    date
  );

  // 4. Return data for SSR
  return { dailyPulseData }; // Page renders with data ready
}

// Component receives data from loader
export default function DailyPulse({ loaderData }: Route.ComponentProps) {
  const { dailyPulseData } = loaderData;
  return <div>{/* Render with data immediately */}</div>;
}
```

**Compute Service Client** (server-side):
```typescript
// File: gridpulse-webapp/app/lib/compute-service.server.ts

export class ComputeServiceClient {
  private baseUrl: string; // http://data-api.gridpulse.internal:8000

  async getDailyPulse(ba: string, date: string): Promise<DailyPulseResponse> {
    // Constructs URL: [data-api:internal] GET /api/v1/dashboard/CAISO/daily-pulse
    const url = `${this.baseUrl}/api/v1/dashboard/${ba}/daily-pulse?target_date=${date}`;

    // This fetch runs on WEBAPP SERVER (inside VPC)
    const response = await this.fetchWithTimeout(url, 10000);

    if (!response.ok) {
      throw new ComputeServiceError(`Failed to fetch daily pulse`, response.status);
    }

    return await response.json();
  }
}
```

**Data-API Endpoint**:
```python
# File: gridpulse-data/api/routers/daily_pulse.py
# Notation: [data-api:internal] GET /api/v1/dashboard/{ba_code}/daily-pulse

@router.get("/api/v1/dashboard/{ba_code}/daily-pulse")
async def get_daily_pulse(
    ba_code: str,
    target_date: str,
    db: AsyncSession = Depends(get_db)
) -> APIResponse[DailyPulseResponse]:
    """
    Get daily pulse data for specified BA and date.

    Called by: [webapp:ssr-loader] only
    Security: Internal VPC traffic only, no authentication required
    Performance: Target <500ms, timeout 10s
    """
    # Fetch from database
    daily_metrics = await db.get_daily_metrics(ba_code, target_date)

    return APIResponse(
        status="success",
        data=DailyPulseResponse(**daily_metrics)
    )
```

### Spec Notation (SSR Pattern)

```markdown
### API Contracts

**Endpoint**: [data-api:internal] GET /api/v1/dashboard/{ba}/daily-pulse

**Access Pattern**: [webapp:ssr-loader] daily-pulse.tsx loader

**Security**:
- Internal-only, service discovery
- No authentication required (VPC trust)
- Input validation in webapp loader

**Performance**:
- Target latency: <500ms
- Timeout: 10s
- Caching: Database-layer only

**Request Parameters**:
- `ba_code` (path): Balancing authority code (PJM, CAISO, etc.)
- `target_date` (query): Date in YYYY-MM-DD format

**Response Format**:
```json
{
  "status": "success",
  "data": {
    "ba_code": "CAISO",
    "date": "2025-10-30",
    "metrics": { /* daily metrics */ },
    "hourly_data": [ /* 24 hours */ ]
  }
}
```
```

---

## 4. Pattern B: Client-Side Fetch (Exception Only)

### When to Use

**Exception pattern.** Only use when SSR would hurt UX.

✅ **Use client-side when:**
- Operation >1s AND blank page hurts UX (e.g., 3s LLM generation)
- User-triggered actions (search, chat query)
- Real-time updates (polling, websockets)
- Progressive enhancement (data optional for initial render)

❌ **Don't use just because:**
- Operation is slow (if it's rare, accept slow SSR)
- You want loading states (SSR can have loading states too)
- It's easier (SSR is actually simpler)

### Notation

```markdown
Browser → [webapp:public] GET /endpoint → [data-api:internal] GET /api/v1/endpoint
```

### Implementation Example (Epic 7 Narrative)

**Browser Code**:
```typescript
// File: gridpulse-webapp/app/components/gridpulse/NarrativeDisplay.tsx
// This code runs in USER'S BROWSER

function NarrativeDisplay({ ba, date }: Props) {
  const [narrative, setNarrative] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function fetchNarrative() {
      setLoading(true);

      // Calls: [webapp:public] GET /api/narrative/CAISO/2025-10-30
      const response = await fetch(`/api/narrative/${ba}/${date}`);
      const data = await response.json();

      setNarrative(data.data.narrative);
      setLoading(false);
    }

    fetchNarrative();
  }, [ba, date]);

  if (loading) return <Skeleton />; // Progressive loading
  return <div>{narrative}</div>;
}
```

**Webapp API Route** (acts as secure proxy):
```typescript
// File: gridpulse-webapp/app/routes/api.narrative.$ba.$date.tsx
// Notation: [webapp:public] GET /api/narrative/{ba}/{date}

export async function loader({ params }: Route.LoaderArgs) {
  const { ba, date } = params;

  // 1. INPUT VALIDATION (webapp responsibility for public endpoints)
  if (!ba || !date) {
    return Response.json(
      { success: false, error: "Missing parameters" },
      { status: 400 }
    );
  }

  if (!isValidBA(ba)) {
    return Response.json(
      { success: false, error: "Invalid BA code" },
      { status: 400 }
    );
  }

  if (!isValidDate(date)) {
    return Response.json(
      { success: false, error: "Invalid date format" },
      { status: 400 }
    );
  }

  // 2. RATE LIMITING (optional, future enhancement)
  // await checkRateLimit(request);

  // 3. CALL DATA-API INTERNALLY (same as SSR pattern)
  // Target: [data-api:internal] GET /api/v1/narrative/{ba}/{date}
  try {
    const computeService = getComputeService();
    const narrative = await computeService.fetchNarrative(
      ba.toUpperCase(),
      date
    );

    // 4. RETURN TO BROWSER with caching headers
    return Response.json(
      { success: true, data: narrative },
      {
        headers: {
          "Cache-Control": "public, max-age=3600", // 1 hour browser cache
          "Content-Type": "application/json"
        }
      }
    );
  } catch (error) {
    // 5. ERROR HANDLING (no stack traces to client)
    console.error("Narrative fetch error:", error);
    return Response.json(
      { success: false, error: "Failed to fetch narrative" },
      { status: 500 }
    );
  }
}
```

**Data-API Endpoint**:
```python
# File: gridpulse-data/api/routers/narrative.py
# Notation: [data-api:internal] GET /api/v1/narrative/{ba_code}/{date}

@router.get("/api/v1/narrative/{ba_code}/{date}")
async def get_narrative(
    ba_code: str,
    date: str,
    db: AsyncSession = Depends(get_db)
) -> APIResponse[NarrativeResponse]:
    """
    Get AI-generated narrative for BA and date.

    Called by: [webapp:public] /api/narrative route (proxy)
    Security: Internal VPC traffic only
    Performance: <200ms cached, <3s fresh generation
    """
    # 1. Check cache (daily_narratives table)
    narrative = await db.get_narrative(ba_code, date)

    if narrative:
        # Cache hit: return immediately
        return APIResponse(status="success", data=narrative)

    # 2. Cache miss: generate with LLM
    narrative = await orchestrator.generate_narrative(ba_code, date)

    # 3. Store for future requests
    await db.insert_narrative(narrative)

    return APIResponse(status="success", data=narrative)
```

### Spec Notation (Client-Side Pattern)

```markdown
### API Contracts

**Public Endpoint**: [webapp:public] GET /api/narrative/{ba}/{date}
- **Security**: Input validation, optional rate limiting
- **Caching**: 1 hour browser cache (Cache-Control header)
- **Error Handling**: 400 (invalid input), 500 (internal error)

**Internal Endpoint**: [data-api:internal] GET /api/v1/narrative/{ba}/{date}
- **Called By**: [webapp:public] route above
- **Security**: VPC-only, service discovery
- **Performance**: <200ms cached, <3s fresh generation

**Access Pattern**: Browser → [webapp:public] → [data-api:internal]

**Rationale**:
- 3-second LLM generation would block SSR render (bad UX)
- Progressive loading with skeleton improves perceived performance
- Caching minimizes LLM calls (97% cost savings)

**Performance**:
- First request: ~3s (LLM generation)
- Subsequent requests: <200ms (database cache)
- Browser cache: 1 hour (repeated visits instant)
```

---

## 5. Decision Tree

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


Examples by Pattern:

[webapp:ssr-loader] (Default):
  • Daily Pulse metrics (<500ms, needed for render)
  • BA list (<100ms, needed for selector)
  • User settings (<200ms, needed for page)

[webapp:public] → [data-api:internal] (Exception):
  • AI narrative (3s LLM, would block render)
  • Chat queries (2s LLM, user-triggered)
  • Search results (1-2s, debounced input)
```

---

## 6. Security Requirements

### For [data-api:internal] Endpoints

**Network Security**:
- ✅ Private subnet only (no public IP)
- ✅ No Application Load Balancer
- ✅ Service discovery via AWS Cloud Map
- ✅ Security groups: ECS tasks only

**Authentication**:
- ❌ No authentication required (VPC trust model)
- ✅ Input validation (protect against internal misuse)
- ✅ Database-level permissions

**Configuration**:
```hcl
# Terraform: ECS service configuration
resource "aws_ecs_service" "data_api" {
  network_configuration {
    subnets          = var.private_subnet_ids  # PRIVATE
    assign_public_ip = false                   # NO PUBLIC IP
  }

  service_registries {
    registry_arn = aws_service_discovery_service.data_api.arn
  }
}
```

### For [webapp:public] Routes

**Required Security Controls**:
- ✅ **Input Validation**: Validate all parameters before calling data-api
- ✅ **Rate Limiting**: Implement per-session or per-IP limits (future)
- ✅ **Error Handling**: Never expose stack traces or internal details
- ✅ **Caching Headers**: Set appropriate Cache-Control for performance
- ✅ **CORS**: Configure if needed for subdomain access

**Example Security Checklist**:
```typescript
export async function loader({ request, params }: Route.LoaderArgs) {
  // 1. Input validation
  const validated = validateInput(params);
  if (!validated.success) {
    return Response.json(
      { error: validated.error },
      { status: 400 }
    );
  }

  // 2. Rate limiting (optional but recommended)
  const rateLimitOk = await checkRateLimit(request);
  if (!rateLimitOk) {
    return Response.json(
      { error: "Rate limit exceeded" },
      { status: 429 }
    );
  }

  // 3. Call data-api (internal)
  try {
    const data = await callDataApi(validated.data);

    // 4. Return with security headers
    return Response.json(
      { success: true, data },
      {
        headers: {
          "Cache-Control": "public, max-age=3600",
          "X-Content-Type-Options": "nosniff"
        }
      }
    );
  } catch (error) {
    // 5. Safe error handling
    console.error("Internal error:", error);
    return Response.json(
      { error: "Internal server error" },
      { status: 500 }
    );
  }
}
```

---

## 7. Common Patterns

### Pattern: Pagination (SSR)

```markdown
**Endpoint**: [data-api:internal] GET /api/v1/history/{ba}/demand
**Access Pattern**: [webapp:ssr-loader] history.tsx loader
**Query Params**: ?offset=0&limit=50
**Use Case**: Historical data tables
**Why SSR**: Needed for initial render, reasonable performance
```

### Pattern: Search (Client-Side)

```markdown
**Public**: [webapp:public] GET /api/search?q={query}
**Internal**: [data-api:internal] GET /api/v1/search?q={query}
**Access Pattern**: Browser → webapp → data-api
**Use Case**: User types search query
**Why Client-Side**: User-triggered, debounced input, progressive results
```

### Pattern: Real-Time Updates (Client-Side)

```markdown
**Public**: [webapp:public] GET /api/live-data/{ba}
**Internal**: [data-api:internal] GET /api/v1/live/{ba}/current
**Access Pattern**: Browser polling every 30s
**Use Case**: Live grid metrics dashboard
**Why Client-Side**: Real-time updates, doesn't affect initial render
```

---

## 8. Testing Considerations

### Testing SSR Loaders

```typescript
// File: gridpulse-webapp/tests/routes/daily-pulse.test.ts

describe("Daily Pulse SSR Loader", () => {
  it("calls data-api internally", async () => {
    const mockComputeService = createMockComputeService();
    mockComputeService.getDailyPulse.mockResolvedValue(mockData);

    const response = await loader({
      params: { ba: "CAISO", date: "2025-10-30" },
      request: createMockRequest()
    });

    expect(mockComputeService.getDailyPulse).toHaveBeenCalledWith(
      "CAISO",
      "2025-10-30"
    );
    expect(response.dailyPulseData).toEqual(mockData);
  });
});
```

### Testing Client-Side Routes

```typescript
// File: gridpulse-webapp/tests/routes/api.narrative.test.ts

describe("Narrative API Route", () => {
  it("validates input", async () => {
    const response = await loader({
      params: { ba: "INVALID", date: "2025-10-30" },
      request: createMockRequest()
    });

    expect(response.status).toBe(400);
  });

  it("proxies to data-api on valid input", async () => {
    const mockComputeService = createMockComputeService();
    mockComputeService.fetchNarrative.mockResolvedValue(mockNarrative);

    const response = await loader({
      params: { ba: "CAISO", date: "2025-10-30" },
      request: createMockRequest()
    });

    expect(mockComputeService.fetchNarrative).toHaveBeenCalledWith(
      "CAISO",
      "2025-10-30"
    );
    expect(response.status).toBe(200);
  });
});
```

---

## 9. Troubleshooting

### Browser Cannot Reach Data-API

**Symptom**: `fetch('http://data-api.gridpulse.internal:8000/...')` fails with DNS error

**Cause**: Browser is on public internet, cannot resolve internal DNS

**Solution**: Use `[webapp:public]` route instead:
```typescript
// ❌ Don't do this (browser can't reach data-api)
fetch('http://data-api.gridpulse.internal:8000/api/v1/...')

// ✅ Do this (webapp proxies to data-api)
fetch('/api/my-feature/...')  // webapp route handles proxy
```

### SSR Loader Timeout

**Symptom**: Page hangs, eventual timeout error

**Cause**: Data-api operation taking too long

**Solution 1**: Increase timeout (if operation is legitimately slow)
```typescript
const data = await computeService.fetchData(params, { timeout: 30000 });
```

**Solution 2**: Switch to client-side pattern (if UX hurt by slow SSR)
```typescript
// Move to client-side fetch with loading skeleton
```

### CORS Errors on Webapp Routes

**Symptom**: Browser console shows CORS error

**Cause**: Frontend making cross-origin request to webapp API route

**Solution**: Add CORS headers to webapp route response
```typescript
return Response.json({ data }, {
  headers: {
    "Access-Control-Allow-Origin": "*",  // or specific domain
    "Access-Control-Allow-Methods": "GET, POST",
    "Access-Control-Allow-Headers": "Content-Type"
  }
});
```

---

## 10. References

- **ADR**: [2025-10-30 API Communication Patterns](../../../../docs/adr/2025-10-30-product-adr-api-communication-patterns.md)
- **Spec Standard**: [standards-01-spec.md](../../development/standards-01-spec.md) (Section 4.3)
- **Architecture**: [Product Architecture Overview](../../../../docs/architecture/2025-10-01-product-arch-overview.md)
- **React Router 7**: [Loaders and Actions](https://remix.run/docs/en/main/guides/data-loading)
- **FastAPI**: [API Design Best Practices](https://fastapi.tiangolo.com/)

---

## Summary

**Default Pattern**: `[webapp:ssr-loader] → [data-api:internal]`
- Use for 90% of features
- Simple, secure, fast
- Data ready before render

**Exception Pattern**: `Browser → [webapp:public] → [data-api:internal]`
- Use only when UX demands it
- Requires security hardening
- Progressive enhancement

**Key Principle**: Minimize public endpoints. Default to SSR unless client-side fetch significantly improves user experience.
