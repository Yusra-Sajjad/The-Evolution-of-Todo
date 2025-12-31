<!--
Sync Impact Report
Version change: N/A (initial constitution) → 1.0.0
Modified principles: N/A (initial creation)
Added sections:
  - Core Principles (5 principles defined)
  - Technology Constraints
  - Agent Behavior Rules
  - Phase Governance
  - Quality Principles
  - Governance (amendment procedures)
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ Constitution Check section aligned
  - .specify/templates/spec-template.md ✅ Scope/requirements aligned
  - .specify/templates/tasks-template.md ✅ Task categorization aligned
Follow-up TODOs: None
-->

# Evolution of Todo Project Constitution

## Core Principles

### I. Spec-Driven Development (MANDATORY)

All development work MUST follow the strict workflow: Constitution → Specs → Plan → Tasks → Implement. No agent may write any code without approved specifications and approved tasks. This workflow is non-negotiable and applies to all phases (Phase I through Phase V).

**Rationale**: Spec-Driven Development ensures traceability, prevents scope creep, guarantees testability, and maintains architectural coherence across the entire project lifecycle. Every feature must be fully specified before implementation begins.

### II. Agent Behavior Rules

- **No Manual Coding by Humans**: All code must be written by agents following approved specs and tasks. Humans act as reviewers, approvers, and decision-makers only.
- **No Feature Invention**: Agents MUST NOT create features, capabilities, or functionality beyond what is explicitly defined in approved specifications.
- **No Deviation from Approved Specifications**: Agents MUST implement exactly what is specified. Any perceived gaps or ambiguities must be resolved at the specification level, not in code.
- **Refinement at Spec Level**: All refinement, clarification, and elaboration MUST occur in the specification, plan, or tasks phases—never during implementation.

**Rationale**: These rules prevent uncontrolled scope expansion, ensure human oversight remains at the strategic level, and guarantee that all code changes are traceable to explicit requirements.

### III. Phase Governance

- **Strict Scoping**: Each phase (I through V) is strictly scoped by its approved specification. Phase boundaries are immutable.
- **No Feature Leakage**: Future-phase features MUST NEVER leak into earlier phases. Architecture, functionality, and capabilities must evolve incrementally as defined by phase-specific specifications.
- **Architecture Evolution**: Architecture may only evolve through updated specifications and approved plans. No ad-hoc architectural changes are permitted.
- **Phase Completion Criteria**: Each phase must meet its defined acceptance criteria before work on subsequent phases may begin.

**Rationale**: Phase governance ensures controlled, testable evolution of the system, prevents technical debt from premature implementation, and enables meaningful milestones and demos at each phase boundary.

### IV. Technology Constraints

**Mandatory Technology Stack**:

- **Backend Language**: Python (version per specification)
- **Frontend Framework**: Next.js (Phase II and later)
- **Backend Framework**: FastAPI
- **Data ORM**: SQLModel
- **Database**: Neon DB (PostgreSQL)
- **AI/Agent Framework**: OpenAI Agents SDK, MCP (Model Context Protocol)
- **Containerization**: Docker (all phases)
- **Orchestration**: Kubernetes (Phase III and later)
- **Event Streaming**: Kafka (Phase III and later)
- **Distributed Runtime**: Dapr (Phase IV and later)

**Rationale**: A defined technology stack prevents fragmentation, leverages established patterns, ensures cloud-native readiness, and maintains architectural coherence across the evolution from simple Todo to enterprise-grade system.

### V. Quality Principles

- **Clean Architecture**: Code must follow clean architecture principles with clear separation of concerns (domain, application, infrastructure, presentation layers).
- **Stateless Services**: Services MUST be stateless where required (HTTP APIs, microservices). State must be externalized to databases or state stores.
- **Clear Separation of Concerns**: Each module, service, or component must have a single, well-defined responsibility. Cross-cutting concerns must be isolated.
- **Cloud-Native Readiness**: All code, configurations, and deployments must be designed for cloud deployment from Phase I onward.
- **Testability**: All code must be testable. Test frameworks and strategies must be defined at the plan level.

**Rationale**: Quality principles ensure maintainability, scalability, and operability across all phases. Clean architecture and separation of concerns enable incremental evolution without rewriting core systems.

## Agent Implementation Rules

### Code Generation Discipline

- Agents MUST generate code ONLY from approved tasks in `tasks.md`
- Each task MUST map to a specific, testable deliverable
- Code must reference the originating task in comments for traceability
- No refactoring or code improvement beyond task scope

### Error Handling and Ambiguity

- When encountering ambiguities in specifications, agents MUST:
  1. Document the ambiguity clearly
  2. Propose resolution options to the human
  3. Wait for human decision before proceeding
- Agents MUST NOT assume or guess requirements

### Testing and Validation

- Test cases (if specified) MUST be generated BEFORE implementation code
- Agents MUST verify that tests FAIL before writing implementation
- Validation against acceptance criteria is mandatory for each task

## Phase-Specific Constraints

### Phase I: Basic Todo (Python CLI/REST API)

- No frontend UI
- No distributed systems components
- Basic CRUD operations only
- Single-process Python service

### Phase II: Web Frontend (Next.js)

- Frontend-backend separation maintained
- API contracts defined before frontend implementation
- No advanced features from Phase III+

### Phase III: Distributed System

- Only add Kafka, Kubernetes when specified
- Event-driven architecture per spec
- Service boundaries as defined in plan

### Phase IV: Advanced Features

- Dapr integration only as specified
- No unauthorized feature additions
- Maintain backward compatibility

### Phase V: Enterprise Grade

- Observability and security enhancements per spec
- No premature optimization
- Compliance with defined NFRs

## Governance

### Constitution Authority

This constitution is the supreme governing document for all agents working on the Evolution of Todo project. It supersedes all other practices, templates, and conventions. In case of conflict, this constitution prevails.

### Amendment Process

1. **Proposal**: Amendments must be proposed with clear rationale and impact analysis
2. **Documentation**: All amendments must be documented in `.specify/memory/constitution.md`
3. **Versioning**: Version must follow semantic versioning (MAJOR.MINOR.PATCH):
   - MAJOR: Backward-incompatible changes to governance or principles
   - MINOR: New principles or sections added
   - PATCH: Clarifications, wording refinements
4. **Propagation**: Amendments must propagate to all dependent templates and command files
5. **Ratification**: Amendments require explicit approval before taking effect

### Compliance Review

- All PRs and reviews must verify constitution compliance
- Constitutional violations must be documented with justification
- Complexity must be justified against principles
- Use runtime guidance in `.specify/memory/` for development context

### Enforcement

- Agents MUST refuse to write code violating this constitution
- Agents MUST flag violations and request clarification
- Human approvers MUST verify constitution compliance before approving specs and tasks
- Violations without explicit amendment are grounds for rejection

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29
