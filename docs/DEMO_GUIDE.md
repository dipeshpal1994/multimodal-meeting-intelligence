# Interview Demo Guide: Multimodal Meeting Intelligence

## Objective

Demonstrate a credible product and engineering story in 12–15 minutes: problem, architecture, working workflow, code quality, cloud deployment, safety, observability, scaling and trade-offs. Rehearse from a clean terminal and use synthetic data.

## Before the interview

1. Run `make test`, `make lint`, `make frontend-check`.
2. Run `docker compose up -d --build` and `python scripts/smoke_test.py`.
3. Open the UI, API docs, architecture guide and one key source file in separate tabs.
4. Reset demo state by restarting the backend.
5. Prepare a fallback screenshot or recorded response, but lead with the live system.
6. Verify no credentials, personal data, unrelated browser tabs or noisy notifications are visible.

## Suggested narrative

**Minute 0–2 — problem and requirements.** Explain turning meeting media and transcripts into searchable decisions, action items and organizational memory. State users, business outcome, trust boundary and one latency/availability/quality SLO.

**Minute 2–4 — architecture.** Trace browser → FastAPI → domain service → managed provider/data/queue boundary → telemetry. Explain why the local adapter is deterministic and how production uses S3, Transcribe, Bedrock, Step Functions, SQS, OpenSearch Serverless, DynamoDB, KMS, CloudWatch and X-Ray or Blob Storage, Azure AI Speech, Azure OpenAI, Durable Functions, Service Bus, Azure AI Search, Cosmos DB, Key Vault and Azure Monitor.

**Minute 4–8 — live workflow.** Run the curl sequence in `GETTING_STARTED.md` or perform the same steps in the UI. Explain validation, authentication, state transition and expected evidence. The analysis contains a PostgreSQL decision and Bob's action item; search returns the indexed meeting.

**Minute 8–10 — code and tests.** Show one Pydantic model, route, domain method and test. Explain separation of concerns and how you would add presigned media uploads, transcription workers, diarization, structured-output validation, vector indexing, calendar integration and retention controls.

**Minute 10–12 — production depth.** Discuss unsupported media, poor transcription, speaker confusion, hallucinated actions, missing provenance, indexing lag and unauthorized search. Show the production checklist, one alert and rollback approach. Mention evaluation metrics: word error rate, speaker attribution error, decision/action precision and recall, assignee/date accuracy, search nDCG and provenance coverage.

**Minute 12–15 — scale and trade-offs.** Discuss media minutes, file size, transcription concurrency, summarization tokens, indexing delay, search QPS and retention volume. Compare AWS/Azure mapping, synchronous versus asynchronous processing, managed service versus portability, cost versus quality and consistency versus availability.

## Questions you should answer crisply

- What is real locally and what is a documented production boundary?
- Why FastAPI and Next.js? Where would they stop being sufficient?
- How are identity, tenant isolation, secrets and sensitive data handled?
- What makes retries safe? Where are idempotency keys stored?
- How do you measure software reliability separately from AI quality?
- How do you prevent a model from taking an unauthorized consequential action?
- Which dependency dominates latency and cost, and how do you control it?
- What happens during a provider outage or bad model release?
- How do you deploy, observe, canary and roll back?
- What would you build next with two more weeks?

## Honest positioning

Say: “The repository runs end to end using deterministic local adapters, which keeps the demonstration reproducible and the test suite reliable. The production architecture and provider boundaries are implemented as an engineering plan; a real launch would provision and validate organization-specific identity, networking, persistence, managed AI services, evaluation gates and operational ownership.”

Do not claim unmeasured latency, users, accuracy or savings. Convert suggested resume bullets into quantified claims only after running deployments and retaining evidence.

## Resume bullet template

“Designed and implemented a full-stack Multimodal Meeting Intelligence using Python/FastAPI and Next.js, with automated tests, Docker/Kubernetes, AWS/Azure infrastructure foundations, AI evaluation, security controls, observability and rollback runbooks; demonstrated submit a transcript, extract decisions and assigned actions, index the result, and search across meeting knowledge.”

Add verified scale, quality and outcome numbers when available.
