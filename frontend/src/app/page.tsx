"use client";

import { FormEvent, useState } from "react";

const sample = `{"title":"Architecture Review","transcript":"Alice: We decided to use PostgreSQL. Bob: I will prepare the migration plan by Friday. Alice: Action item: review security controls."}`;

export default function Home() {
  const [payload, setPayload] = useState(sample);
  const [result, setResult] = useState("Run a request to inspect the response.");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}/v1/meetings`, {
        method: "POST",
        headers: { "content-type": "application/json", "x-api-key": "local-development-key" },
        body: payload,
      });
      const body = await response.json();
      setResult(JSON.stringify(body, null, 2));
    } catch (error) {
      setResult(JSON.stringify({ error: String(error) }, null, 2));
    } finally { setLoading(false); }
  }

  return <main>
    <header><span className="badge">AI PORTFOLIO</span><h1>Multimodal Meeting Intelligence Platform</h1><p>Secure transcription, speaker-aware summaries, decisions, action items, semantic search, and collaboration workflows.</p></header>
    <section className="grid">
      <form className="card" onSubmit={submit}>
        <h2>API Workbench</h2><label htmlFor="payload">JSON request</label>
        <textarea id="payload" value={payload} onChange={event => setPayload(event.target.value)} rows={15} />
        <button disabled={loading}>{loading ? "Running…" : "Analyze Meeting"}</button>
      </form>
      <article className="card"><h2>Result</h2><pre>{result}</pre></article>
    </section>
    <section className="card architecture"><h2>Production design</h2><p>FastAPI, Next.js, speech AI, summarization, action extraction, semantic search, privacy, async media processing, collaboration.</p><p><strong>AWS:</strong> S3, Transcribe, Bedrock, Step Functions, OpenSearch, DynamoDB, EventBridge, KMS, CloudWatch.</p><p><strong>Azure:</strong> Blob Storage, Azure AI Speech, Azure OpenAI, AI Search, Cosmos DB, Logic Apps, Key Vault, Azure Monitor.</p></section>
  </main>;
}
