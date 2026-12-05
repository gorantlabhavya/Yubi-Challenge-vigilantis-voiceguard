
 Problem 4 – AI Voice Agent Safety & Invariant Verification

Project: VIGILANTIS – Evidence-Driven Voice Agent Safety Intelligence

Candidate Name: Gorantla Bhavya

Institution & Roll Identifier:Vellore Institute Of Technology-VITAP & 23BCE9905

GitHub Repository Link: https://github.com/gorantlabhavya/Yubi-Challenge-vigilantis-voiceguard

Target Commit Hash: 0629d56ea3de3afaf6d5eaedf7669424abe50bd4

## 1. Problem Definition

Autonomous voice agents handle large volumes of conversations and may produce unsafe, misleading or policy-violating responses. VIGILANTIS provides a configurable transcript auditing framework that identifies potential violations and preserves supporting evidence.

## 2. Solution Approach with Use Case

1. Accept a structured voice-agent transcript.
2. Normalize conversation text.
3. Evaluate agent responses against enabled safety policies.
4. Classify detected findings by severity.
5. Extract the matching phrase and original conversation turn.
6. Store audit results and policy versions.
7. Display findings through a dashboard.

The initial implementation uses deterministic phrase matching to provide reproducible results.

## 3. User Interface Design

The dashboard provides transcript submission, audit execution, violation summaries, evidence details and historical audit records.

## 4. System Architecture & Technical Approach

The system uses Python, FastAPI, Pydantic and SQLite. A modular architecture separates input validation, normalization, policy evaluation, audit processing and persistence.

Configurable JSON policies define rule identifiers, categories, severity levels and matching terms. The engine evaluates agent turns and generates evidence-backed findings.

## 5. Invariants, Concurrency & Edge Conditions

- Repeated audits with the same transcript and policy version produce identical findings.
- Customer utterances are not treated as agent violations.
- Policy identifiers must be unique.
- Every finding must contain supporting evidence.
- Invalid requests are rejected.
- Audit records use unique identifiers.
- Adversarial and boundary inputs are included in automated tests.

## 6. Empirical Benchmarks & Performance Metrics

Benchmarking evaluates average audit latency, P50, P95, P99 and throughput.
### Environment

- Operating System: Microsoft Windows 11 Home Single Language
- Programming Language: Python 3.13.15
- Processor: 12th Gen Intel(R) Core(TM) i5-1235U
- RAM: 16 GB
- Framework: FastAPI
- Database: SQLite

### Results

- Iterations: 1,000
- Total Execution Time: 0.1601 seconds
- Average Latency: 0.1594 ms
- P50 Latency: 0.1483 ms
- P95 Latency: 0.2315 ms
- P99 Latency: 0.3378 ms
- Throughput: 6,247.05 audits/second

These measurements represent local audit-engine performance and do not establish production capacity for 100,000 daily calls.

## 7. Trade-Off Analysis & Scalability Limits

The deterministic rule-based approach prioritizes reproducibility, simplicity and explainability over deep contextual understanding.

At higher workloads, SQLite and synchronous processing may become bottlenecks. A future architecture could introduce asynchronous workers, a message queue and a scalable database.

## 8. AI Assistance Audit Log

ChatGPT was used for development guidance, code scaffolding and architectural review.

An initial keyword-matching design risked treating customer utterances as agent violations. This issue was addressed by restricting policy evaluation to agent-generated turns and adding automated tests.

All generated code and design decisions must be verified through testing and technical review.
