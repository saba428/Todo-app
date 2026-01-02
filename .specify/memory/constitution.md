<!--
  Sync Impact Report:
  - Version change: N/A → 1.0.0 (new constitution)
  - Added: All 5 core principles + Technology Stack + Quality Standards + Phase Governance + Development Workflow + Amendment procedures
  - Removed: N/A (new document)
  - Templates requiring updates: None (templates are already aligned with SDD approach)
  - Follow-up TODOs: None
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (MANDATORY)

No agent may write code without approved specifications and tasks. All work MUST follow the mandated sequence:

1. **Constitution** → Establishes non-negotiable project rules
2. **Specs** → Feature requirements documented in `specs/<feature>/spec.md`
3. **Plan** → Architecture and implementation approach in `specs/<feature>/plan.md`
4. **Tasks** → Atomic, testable tasks in `specs/<feature>/tasks.md`
5. **Implement** → Code execution via Red-Green-Refactor cycle

**Rationale**: This sequence ensures alignment, traceability, and prevents feature creep. Skipping any step introduces risk and technical debt.

---

### II. Agent Behavior Rules

All agents MUST adhere to these constraints:

1. **No Manual Coding by Humans**: All code generation flows through agents using defined commands (`/sp.specify`, `/sp.plan`, `/sp.tasks`, `/sp.implement`)
2. **No Feature Invention**: Agents must not add capabilities beyond approved specifications. Scope expansion requires spec amendment.
3. **No Deviation from Specifications**: Implementation must match approved specs exactly. Clarification MUST be sought when ambiguity exists.
4. **Refinement at Spec Level**: Design improvements, edge cases, and clarifications must be captured in spec amendments—not silently adjusted during implementation.

**Rationale**: Human intervention in coding bypasses traceability and quality gates, undermining the spec-driven approach.

---

### III. Phase Governance

Each phase (I through V) is strictly scoped by its specification:

1. **Phase Boundaries**: Features from future phases must NOT be implemented in earlier phases, even if technically feasible.
2. **No Feature Leakage**: Architectural patterns and infrastructure may evolve, but user-facing capabilities remain phase-scoped.
3. **Spec-Driven Evolution**: Architecture changes require updated specs and plans—never ad-hoc refactoring for future needs.
4. **Phase Completion**: A phase is complete only when all P1-P3 user stories are implemented, tested, and validated.

**Rationale**: Phased delivery manages complexity and maintains focus. Premature features increase maintenance burden and dilute MVP value.

---

### IV. Clean Architecture & Quality Standards

All code MUST adhere to these principles:

1. **Clear Separation of Concerns**: Each component has a single, well-defined responsibility.
2. **Stateless Services Where Required**: Services MUST be stateless to enable horizontal scaling unless state is explicitly justified in the spec.
3. **Cloud-Native Readiness**: Services designed for containerization, declarative configuration, and observable operations.
4. **Testability**: All business logic MUST be unit-testable without external dependencies.

**Rationale**: Clean architecture reduces coupling, enables independent deployment, and supports long-term maintainability.

---

### V. Observability & Operational Excellence

All services MUST include:

1. **Structured Logging**: Machine-parseable logs with consistent field naming.
2. **Health Endpoints**: `/health` and `/ready` endpoints for orchestration visibility.
3. **Metrics Export**: Key business and operational metrics in Prometheus format.
4. **Distributed Tracing**: Correlation IDs for request tracing across service boundaries.

**Rationale**: Observability is not optional—it enables rapid incident response and capacity planning.

---

## Technology Stack

This section defines the approved technologies for the Evolution of Todo project.

### Core Technologies

| Layer | Technology | Justification |
|-------|------------|---------------|
| **Backend Language** | Python 3.11+ | Productivity, ecosystem, AI/ML readiness |
| **API Framework** | FastAPI | Performance, type safety, auto-documentation |
| **ORM/DB Layer** | SQLModel | Type-safe SQL, Pydantic integration |
| **Database** | Neon DB (PostgreSQL) | Serverless, autoscaling, branch-based workflows |
| **AI Framework** | OpenAI Agents SDK | Structured agent workflows, tool calling |
| **Protocol** | MCP (Model Context Protocol) | Standardized agent-server communication |

### Infrastructure (Phase III+)

| Layer | Technology | Phase Introduced |
|-------|------------|------------------|
| **Containerization** | Docker | Phase III |
| **Orchestration** | Kubernetes (managed) | Phase III |
| **Event Streaming** | Kafka | Phase IV |
| **Distributed Patterns** | Dapr | Phase IV |

### Frontend (Phase II+)

| Layer | Technology | Phase Introduced |
|-------|------------|------------------|
| **Framework** | Next.js 14+ | Phase II |
| **Language** | TypeScript | Phase II |
| **Styling** | Tailwind CSS | Phase II |

**Rationale**: Staged technology introduction manages complexity while preserving a coherent architecture.

---

## Development Workflow

### Phase Execution Model

Each feature follows this workflow:

```
User Request → /sp.specify → Spec Draft → Review → Approved Spec
                                                      ↓
                     /sp.plan → Architecture Plan → Review → Approved Plan
                                                                  ↓
                                     /sp.tasks → Task List → Review → Approved Tasks
                                                                              ↓
                    /sp.implement → Red-Green-Refactor → Tests Pass → Merge
```

### Code Quality Gates

All pull requests MUST:

1. Pass linting (ruff for Python, eslint for TypeScript)
2. Maintain or improve test coverage
3. Include docstrings for public APIs
4. Update relevant documentation
5. Pass type checking (mypy for Python, tsc for TypeScript)

### Commit Convention

Commits MUST follow Conventional Commits format:

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`

---

## Governance

### Constitution Authority

This constitution is the **supreme governing document** for the Evolution of Todo project. It supersedes:

- Individual agent preferences
- Implied conventions not documented here
- Out-of-band decisions

### Amendment Procedure

To amend this constitution:

1. Propose changes with rationale and impact analysis
2. Document changes in a PR with clear before/after comparison
3. Ensure backward compatibility for existing features
4. Version bump according to semantic versioning rules
5. Merge after review and approval

### Versioning Policy

| Change Type | Version Bump | Examples |
|-------------|--------------|----------|
| Backward-incompatible governance changes | MAJOR | Removing a core principle, changing spec workflow |
| New principle or expanded guidance | MINOR | Adding observability requirements |
| Clarifications, wording, typos | PATCH | Fixing ambiguity, fixing typos |

### Compliance Review

Every PR MUST verify compliance with this constitution:

1. **Self-check**: Agent includes constitutional compliance in PR description
2. **Reviewer validation**: Human reviewer confirms compliance check
3. **Automated gates**: CI/CD enforces linting, typing, and test coverage

---

## Phase Scoping (Reference)

| Phase | Focus | Key Deliverables |
|-------|-------|------------------|
| **Phase I** | Core API | Todo CRUD, database schema, FastAPI backend |
| **Phase II** | Frontend | Next.js UI, user authentication |
| **Phase III** | Infrastructure | Docker, Kubernetes, CI/CD |
| **Phase IV** | Intelligence | AI features, Kafka, Dapr |
| **Phase V** | Scale | Multi-tenant, advanced patterns |

Each phase has its own specification document defining exact scope.

---

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02
