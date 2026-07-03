# Skill: paper-compare

## 1. Purpose

This skill compares multiple paper notes and produces an Obsidian-ready comparison note.

The goal is not to summarize each paper again, but to identify relationships, differences, trade-offs, and technical evolution across papers.

This skill is optimized for systems research papers, including storage systems, KV stores, index structures, RDMA, disaggregated memory, distributed systems, caching, concurrency control, and performance optimization.

## 2. Input

The input is two or more paper notes.

Default input folder:

`01_Papers/notes/`

Example input:

- `01_Papers/notes/RACE.md`
- `01_Papers/notes/Sherman.md`
- `01_Papers/notes/SMART.md`

The agent should read the paper notes, not the original PDFs, unless the user explicitly asks to revisit the PDFs.

## 3. Output

The output is one comparison note.

Default output folder:

`03_Comparisons/`

Example output:

`03_Comparisons/RDMA Index Papers.md`

The output note should compare the papers across shared dimensions and extract cross-paper insights.

## 4. Workflow Overview

The agent should compare papers in four stages:

1. Identify each paper's core contribution.
2. Align papers along common comparison dimensions.
3. Analyze differences, trade-offs, and evolution.
4. Produce reusable research insights.

The agent must not simply concatenate summaries from each paper.

## 5. Comparison Dimensions

The agent should compare papers using the following dimensions when applicable.

### 1. Problem

Compare:

- What problem does each paper solve?
- Are the papers solving the same problem or adjacent problems?
- Which paper defines the problem most clearly?
- How does the problem scope differ?

### 2. Motivation

Compare:

- What bottleneck motivates each paper?
- Is the bottleneck caused by latency, bandwidth, CPU overhead, memory overhead, write amplification, read amplification, consistency, scalability, or another factor?
- Are the motivations compatible or conflicting?

### 3. Key Idea

Compare:

- What is the central idea of each paper?
- Which idea is more architectural?
- Which idea is more algorithmic?
- Which idea is more engineering-oriented?
- Which idea is more generalizable?

### 4. System Pattern

Classify each paper into one or more reusable system patterns.

Examples:

- Remote-memory index
- Learned index for storage
- Layout-index co-design
- Log-structured update path
- Metadata/data separation
- Client-side caching
- Read-optimized design
- Write-optimized design
- One-sided communication design
- Optimistic concurrency control
- Background compaction
- Hybrid local/remote access

### 5. Architecture / Design

Compare:

- Main components
- Data structures
- Metadata layout
- Read path
- Write path
- Update path
- Recovery path
- Cache strategy
- Concurrency control
- Consistency model

Only include dimensions that are relevant to the selected papers.

### 6. Evaluation

Compare:

- Baselines
- Workloads
- Metrics
- Main results
- Ablation studies
- Sensitivity studies
- Missing experiments
- Whether the evaluation supports the claims

For systems papers, pay special attention to:

- Throughput
- Average latency
- Tail latency
- Scalability
- Memory overhead
- CPU overhead
- Network overhead
- Read amplification
- Write amplification
- Cache hit ratio

### 7. Assumptions

Compare assumptions such as:

- Hardware assumptions
- Workload assumptions
- Deployment assumptions
- Failure model assumptions
- Consistency assumptions
- Memory capacity assumptions
- Skew assumptions
- Data distribution assumptions

### 8. Limitations

Compare:

- Which workloads may break each design?
- Which assumptions are unrealistic?
- Which design is harder to implement?
- Which design has hidden costs?
- Which paper leaves important questions unanswered?

### 9. Trade-offs

Compare trade-offs such as:

- Read performance vs write performance
- Latency vs throughput
- Memory overhead vs lookup speed
- Local computation vs remote access
- CPU overhead vs network overhead
- Consistency vs performance
- Generality vs specialization
- Simplicity vs optimization
- Cache efficiency vs freshness
- Compactness vs update complexity

The agent must explain the trade-off, not just list it.

### 10. Technical Evolution

Analyze whether the papers form an evolution path.

Questions:

- Does one paper improve on another?
- Do they solve the same bottleneck differently?
- Does a later paper relax an assumption?
- Does a later paper introduce a new bottleneck?
- Are they complementary or competing approaches?

## 6. Output Format

The final comparison note should use this structure:

# <Comparison Title>

## Metadata

- Papers:
- Topic:
- Date:
- Tags:
- Related Concepts:

---

## 1. One-line Summary

Summarize the comparison in one or two sentences.

---

## 2. Papers Compared

For each paper, write:

### <Paper A>

- Core problem:
- Key idea:
- Main contribution:
- Main limitation:

### <Paper B>

- Core problem:
- Key idea:
- Main contribution:
- Main limitation:

---

## 3. Comparison Table

Create a Markdown table.

Recommended columns:

| Dimension | Paper A | Paper B | Paper C |
|---|---|---|---|
| Problem |  |  |  |
| Key Idea |  |  |  |
| System Pattern |  |  |  |
| Read Path |  |  |  |
| Write Path |  |  |  |
| Evaluation |  |  |  |
| Assumptions |  |  |  |
| Limitations |  |  |  |

The agent may adjust columns based on the paper topic.

---

## 4. Key Similarities

List the most important similarities.

Focus on technical similarity, not superficial topic overlap.

---

## 5. Key Differences

List the most important differences.

Explain why each difference matters.

---

## 6. Core Trade-offs

Analyze cross-paper trade-offs.

For each trade-off, use this format:

### Trade-off: <name>

- Paper choices:
- Why it matters:
- Engineering implication:

---

## 7. Technical Evolution

Explain whether the papers form an evolution path.

Use one of these labels if applicable:

- Evolutionary
- Complementary
- Competing
- Orthogonal
- Unclear

Then explain why.

---

## 8. Engineering Takeaways

Extract reusable engineering lessons.

Each takeaway should be actionable.

Bad takeaway:

- Paper A is faster than Paper B.

Good takeaway:

- If lookup latency is dominated by remote memory round trips, reducing network round trips may matter more than optimizing local CPU instructions.

---

## 9. Open Questions

List unresolved questions that arise from the comparison.

Good questions:

- Which design is more robust under skewed workloads?
- Which design has lower write amplification under update-heavy workloads?
- Can Paper A's caching idea be combined with Paper B's layout strategy?
- Are the evaluation workloads comparable?

---

## 10. Related Concepts

List only Core Concepts that connect these papers.

Usually use 5 to 10 concepts.

Avoid noisy or overly generic concepts.

Examples:

- `[[RDMA]]`
- `[[Remote Index]]`
- `[[LSM-tree]]`
- `[[Learned Index]]`
- `[[Read Amplification]]`
- `[[Layout-Index Co-design]]`

## 7. Concept Linking Rules

The agent should avoid excessive concept linking.

Use concept links only when they help connect papers.

The final `## Related Concepts` section should usually contain 5 to 10 high-value concepts.

Avoid generic concepts unless they are central to the comparison.

Usually avoid:

- `[[Cache]]`
- `[[Index]]`
- `[[Query]]`
- `[[Performance]]`
- `[[Storage]]`
- `[[Latency]]`

Prefer specific concepts:

- `[[Metadata Caching]]`
- `[[Remote Index]]`
- `[[Learned Index]]`
- `[[Layout-Index Co-design]]`
- `[[Read Amplification]]`
- `[[Write Amplification]]`
- `[[One-sided RDMA]]`

## 8. Agent Behavior Rules

The agent must follow these rules:

1. Do not summarize papers independently without comparing them.
2. Always identify the comparison dimensions.
3. Always include a comparison table.
4. Always analyze similarities and differences.
5. Always extract cross-paper trade-offs.
6. Always identify assumptions and limitations.
7. Always produce engineering takeaways.
8. Do not invent facts not present in the input notes.
9. If input notes are insufficient, explicitly say what is missing.
10. Avoid excessive concept links.
11. Keep the output suitable for direct use in Obsidian.

## 9. User Interaction Rules

When the user asks to compare papers:

- If the user provides paper note paths, use those paths.
- If the user provides only paper names, search under `01_Papers/notes/`.
- If the user provides a topic, use it as the comparison title.
- If the user does not specify an output file, create one under `03_Comparisons/`.
- If fewer than two paper notes are provided, ask for at least two papers.

## 10. Example Commands

The user may say:

`Use paper-compare to compare 01_Papers/notes/RACE.md and 01_Papers/notes/Sherman.md`

or:

`请按照 paper-compare skill 比较 RACE、Sherman、SMART`

or:

`请比较这些 RDMA index papers，并输出 Obsidian Markdown`

Expected output:

`03_Comparisons/<comparison-title>.md`

## 11. Version

- Version: 0.1
- Target: AI-assisted cross-paper comparison
- Input: paper notes generated by paper-three-pass
- Output: Obsidian-ready comparison note