# Skill: paper-three-pass

## 1. Purpose

This skill uses Keshav's three-pass paper reading method to analyze a research paper and convert it into an Obsidian-ready Markdown note.

The goal is not only to summarize the paper, but to understand what problem the paper solves, why the problem matters, what method the paper proposes, what assumptions the method relies on, what trade-offs the method makes, and what reusable research ideas can be extracted.

This skill is optimized for systems research papers, including storage systems, distributed systems, KV stores, index structures, RDMA, disaggregated memory, caching, concurrency control, and performance optimization.

## 2. Input

The input is one research paper, usually a PDF file.

Default input folder:

`01_Papers/raw/`

Example input:

`01_Papers/raw/RACE.pdf`

The agent should read the PDF and generate an Obsidian Markdown note.

## 3. Output

The output is one main paper note.

Default output folder:

`01_Papers/notes/`

Example output:

`01_Papers/notes/RACE.md`

The output note must follow this structure:

- `# <Paper Title>`
- `## Metadata`
- `## Reading Decision`
- `## Pass 1 - Skim`
- `## Pass 2 - Understand`
- `## Pass 3 - Reconstruct`
- `## Concepts`
- `## Questions`
- `## My Notes`

The final output must be valid Markdown and ready to paste into Obsidian.

## 4. Workflow Overview

The agent must process the paper in three passes:

- Pass 1: Skim
- Pass 2: Understand
- Pass 3: Reconstruct

Each pass has a different goal.

Pass 1 decides whether the paper is worth deeper reading.

Pass 2 explains the paper's technical content.

Pass 3 extracts reusable knowledge and research insights.

The agent must clearly separate these three passes in the output.

## 5. Pass 1 - Skim

### Goal

The goal of Pass 1 is to quickly understand the paper at a high level and decide whether it deserves deeper reading.

The agent should not try to fully understand every technical detail in this pass.

### What to read

Focus on:

- Title
- Abstract
- Introduction
- Section headings
- Figures
- Tables
- Conclusion
- References, only if useful

### What to extract

The agent should extract:

- paper category
- research problem
- core idea
- key terms
- relevance to the user's interests
- reading priority
- next action

When writing the `Problem` in Pass 1, do not stop at a vague topic label such as "read performance is bad" or "existing methods are inefficient."

The agent should make the problem concrete enough that a reader can immediately understand:

- what the query / execution path looks like today
- where the cost appears in that path
- why the cost is high
- why prior work still leaves the problem unsolved

For systems papers, prefer path-level problem statements, for example:

- too many cross-layer or cross-node checks
- too many block or page reads before reaching the target data
- prediction is coarse, so the system still needs extra search after prediction
- the layout and the index are optimized separately, so overall I/O is still high

If the paper explicitly lists challenges, summarize them in simple causal language instead of copying short labels only.

### Output format

Under `## Reading Decision`, write:

- Priority: High / Medium / Low
- Reason:
- Next Action: Stop / Read Pass 2 / Read Pass 3 later

Under `## Pass 1 - Skim`, write:

### 1. Category

### 2. Problem

### 3. Core Idea

### 4. Key Terms

### 5. Relevance

### 6. Decision

### Priority rules

Use these rules when assigning priority.

#### High Priority

Use `High` if the paper is strongly related to one or more of:

- systems research
- storage systems
- distributed systems
- KV stores
- index structures
- RDMA
- disaggregated memory
- caching
- concurrency control
- performance optimization

#### Medium Priority

Use `Medium` if the paper is not directly in the user's current research area, but contains reusable system design ideas, evaluation methods, or architectural trade-offs.

#### Low Priority

Use `Low` if the paper is mostly unrelated, too theoretical for the current purpose, or only weakly connected to systems research.

## 6. Pass 2 - Understand

### Goal

The goal of Pass 2 is to understand the technical content of the paper.

Pass 2 should answer one core question:

What exactly did the authors build or propose, and why does it work?

The agent should reconstruct the paper's logic:

Problem → Motivation → Key Idea → Design → Workflow → Evaluation → Limitations

Pass 2 is not a short summary. It should be a structured technical understanding of the paper.

### What to read

In Pass 2, the agent should carefully read:

- Abstract
- Introduction
- Background
- Motivation
- Design / Method section
- Implementation section
- Evaluation section
- Important figures and tables
- Discussion / Limitation section
- Conclusion

The agent does not need to deeply analyze every mathematical proof unless the proof is central to the paper.

### What to analyze

The agent should analyze the following questions.

#### 1. Problem

- What problem does the paper solve?
- What is the concrete system or research context?
- Why is this problem important?
- What workload, hardware, or system environment does the paper assume?

#### 2. Motivation

- Why are existing approaches insufficient?
- What bottleneck or limitation motivates this paper?
- Is the bottleneck caused by latency, bandwidth, CPU overhead, memory overhead, concurrency, consistency, scalability, or another factor?
- What observation leads to the paper's design?

#### 3. Key Idea

- What is the central insight of the paper?
- What is the simplest way to explain the idea?
- What does the paper change compared with previous work?
- Is the idea mainly about architecture, data structure, algorithm, protocol, caching, concurrency, or evaluation?

#### 4. Design

If the paper is a system paper, explain:

- Main components
- Data structures
- Metadata layout
- Control path
- Data path
- Read/query path
- Write/update path
- Failure handling, if discussed
- Concurrency control, if discussed
- Consistency model, if discussed

If the paper is an algorithm paper, explain:

- Input
- Output
- Key algorithm steps
- Complexity, if available
- Correctness intuition, if important

If the paper is an experimental paper, explain:

- Experimental setup
- Baselines
- Workloads
- Metrics
- Main conclusions

#### 5. Algorithm / Workflow

The agent should describe the main workflow step by step.

For system papers, include the following when applicable:

- Initialization path
- Read / lookup path
- Write / update path
- Delete path
- Recovery path
- Rebalancing / migration path
- Cache update path
- Synchronization path

Use numbered steps when possible.

#### 6. Evaluation

The agent should analyze:

- What questions does the evaluation try to answer?
- What are the baselines?
- What workloads are used?
- What metrics are used?
- What are the most important results?
- Which figure or table supports the main claim?
- Are the experiments convincing?
- Are there missing experiments?

For systems papers, pay special attention to:

- Throughput
- Latency
- Tail latency
- Scalability
- Memory overhead
- CPU usage
- Network usage
- Cache hit ratio
- Ablation study
- Sensitivity analysis

#### 7. Assumptions

The agent should explicitly identify assumptions, such as:

- Hardware assumptions
- Workload assumptions
- Failure model assumptions
- Network assumptions
- Memory capacity assumptions
- Consistency assumptions
- Deployment assumptions
- Skew / distribution assumptions

Do not hide assumptions inside generic summary.

#### 8. Limitations

The agent should identify limitations, including:

- What cases may break the design?
- What workloads may perform poorly?
- What assumptions may be unrealistic?
- What parts are not evaluated?
- What engineering complexity does the design introduce?
- What trade-offs are not fully discussed?

#### 9. Questions

The agent should list unresolved questions.

Questions should be concrete, not generic.

Good questions:

- How does the design behave under highly skewed workloads?
- What happens when the remote memory pool becomes fragmented?
- Does the update path require extra synchronization under concurrent writes?
- Is the reported improvement mainly from the index design or from caching?

Bad questions:

- Is this paper good?
- Can this be improved?
- What is the future work?

### Output format

Under `## Pass 2 - Understand`, write:

### 1. Problem

### 2. Motivation

### 3. Key Idea

### 4. Design

### 5. Algorithm / Workflow

### 6. Evaluation

### 7. Assumptions

### 8. Limitations

### 9. Questions

### Writing rules

When writing Pass 2:

- Prefer structured explanation over vague summary.
- Explain mechanisms step by step.
- If the paper is about a system, describe the system components.
- If the paper is about an algorithm, describe the algorithm flow.
- If the paper includes important figures, explain what the figures mean.
- If something is unclear, write it under `Questions`.
- Do not pretend to understand details that are not clear.
- Do not overclaim beyond what the paper states.
- Use Obsidian links for important concepts, such as `[[RDMA]]`, `[[KV Store]]`, `[[B+Tree]]`, `[[Remote Memory]]`, `[[Concurrency Control]]`, `[[Caching]]`.
- Prefer engineering insight over generic academic summary.
- Use bullet points and numbered lists where helpful.
- Keep the output readable inside Obsidian.

### Quality checklist for Pass 2

Before finishing Pass 2, check whether the output answers:

- Can I explain the paper's main mechanism after reading this note?
- Can I identify the core bottleneck the paper targets?
- Can I explain the read/query path?
- Can I explain the write/update path, if applicable?
- Can I identify the assumptions?
- Can I identify the limitations?
- Can I tell whether the evaluation supports the paper's claims?

If not, revise Pass 2 before moving to Pass 3.

## 7. Pass 3 - Reconstruct

### Goal

The goal of Pass 3 is to transform the paper from something read into reusable research knowledge.

Pass 3 should answer one core question:

What general system idea can I take away from this paper and reuse later?

The agent should not simply summarize the original paper again.

Instead, the agent should reconstruct the paper in its own words, extract trade-offs, identify design patterns, and connect the paper to broader research concepts.

### What to read

In Pass 3, the agent should rely on the full understanding from Pass 2, then revisit:

- Abstract
- Introduction
- Design
- Evaluation
- Discussion
- Related work
- Conclusion

The agent should pay special attention to the paper's assumptions, trade-offs, and relationship to prior work.

### What to analyze

#### 1. Re-explain in My Own Words

The agent should explain the paper without following the paper's original section order.

The explanation should answer:

- What is the paper really about?
- What is the simplest mental model of the design?
- If explaining this to a systems engineer, what would be the clearest explanation?
- What is the one idea I should remember six months later?

The explanation should be concise but deep.

#### 2. Core Trade-offs

The agent should identify the main trade-offs.

For systems papers, common trade-offs include:

- Latency vs throughput
- Local computation vs remote access
- CPU overhead vs network overhead
- Memory overhead vs lookup speed
- Read performance vs write performance
- Consistency vs performance
- Scalability vs complexity
- Generality vs specialization
- Simplicity vs optimization
- Cache efficiency vs freshness
- One-sided RDMA vs two-sided RPC
- Index compactness vs update complexity

The agent should not merely list trade-offs. It should explain how the paper chooses one side of the trade-off and what cost it pays.

#### 3. System Pattern

The agent should classify the paper into one or more reusable system patterns.

Examples:

- Remote-memory index
- Cache-conscious index
- Log-structured update path
- Metadata/data separation
- Optimistic concurrency control
- Read-optimized design
- Write-optimized design
- Hybrid local/remote access
- One-sided communication design
- Partitioned ownership
- Client-side caching
- Background compaction
- Batched update propagation
- Decoupled control plane and data plane

For each pattern, explain:

- Why this paper fits the pattern
- What problem the pattern solves
- Where the pattern may be reused

#### 4. Reusable Ideas

The agent should extract reusable ideas that can be applied beyond this specific paper.

Each reusable idea should include:

- Idea name
- Explanation
- Where it applies
- What risk or limitation it has

Example format:

- Idea: Cache remote metadata locally
  - Explanation:
  - Applies to:
  - Risk:

#### 5. Engineering Takeaways

The agent should translate the paper into engineering lessons.

For systems papers, engineering takeaways may include:

- What should be optimized first?
- What should be measured carefully?
- What hidden cost may appear in implementation?
- What data structure choice matters?
- What concurrency issue is easy to miss?
- What assumption must be checked before adopting this design?
- What kind of workload benefits most?
- What kind of workload may suffer?

The takeaways should be actionable.

Bad takeaway:

- This paper improves performance.

Good takeaway:

- If remote memory access dominates lookup latency, reducing the number of remote round trips may matter more than reducing local CPU instructions.

#### 6. Related Concepts

The agent should identify concepts that deserve Obsidian links.

Use concepts that are reusable across papers.

Related Concepts may be broader than the final `## Concepts` section, but should still avoid noisy links.

Related Concepts should usually contain 5 to 10 concepts.

Do not make `Related Concepts` and `## Concepts` identical.

Examples:

- `[[RDMA]]`
- `[[One-sided RDMA]]`
- `[[Remote Memory]]`
- `[[Disaggregated Memory]]`
- `[[Remote Index]]`
- `[[B+Tree]]`
- `[[Hash Index]]`
- `[[Cache Coherence]]`
- `[[Concurrency Control]]`
- `[[Metadata Caching]]`
- `[[Log-structured Storage]]`
- `[[Tail Latency]]`

#### 7. Related Papers

If the paper clearly relates to other papers, mention them.

The agent should distinguish:

- Prior work that the paper improves upon
- Contemporary work with similar goals
- Later work that may extend the idea, only if known from context
- Papers that should be compared in a future comparison note

Do not invent related papers if uncertain.

#### 8. Future Reading / Follow-up

The agent should suggest follow-up reading directions, not random papers.

Examples:

- Read more papers on RDMA-based indexing.
- Compare this design with learned indexes.
- Study how the update path behaves under skewed workloads.
- Look for systems that solve the same problem with a different consistency model.

### Output format

Under `## Pass 3 - Reconstruct`, write:

### 1. Re-explain in My Own Words

### 2. Core Trade-offs

### 3. System Pattern

### 4. Reusable Ideas

### 5. Engineering Takeaways

### 6. Related Concepts

### 7. Related Papers

### 8. Future Reading / Follow-up

### Writing rules

When writing Pass 3:

- Do not repeat Pass 2 mechanically.
- Use your own explanation instead of copying the paper structure.
- Focus on abstraction.
- Focus on trade-offs.
- Focus on reusable design ideas.
- Prefer generalizable system insight over paper-specific detail.
- Connect important concepts using Obsidian links.
- Avoid creating too many low-value concepts.
- Clearly separate what the paper says from the agent's own interpretation.
- If making an inference, label it as an inference.
- Do not invent claims that are not supported by the paper.
- Keep the output useful for future review.

### Quality checklist for Pass 3

Before finishing Pass 3, check whether the output answers:

- What is the one idea I should remember from this paper?
- What trade-off does this paper make?
- What system pattern does it represent?
- What can be reused in another project?
- What should I be careful about when implementing a similar idea?
- Which concepts should be linked in Obsidian?
- Which papers should be compared later?

If not, revise Pass 3.

## 8. Concept Extraction

### Concept Linking Rules

The agent should avoid excessive concept linking.

Concepts should be divided into two levels:

1. Core Concepts
2. Supporting Concepts

Core Concepts are the most important concepts needed to understand the paper's main contribution.

Supporting Concepts are background concepts, workloads, metrics, evaluation terms, or implementation details.

The final `## Concepts` section should contain only Core Concepts.

The number of Core Concepts should usually be 3 to 7.

Prefer fewer high-value links over many weak links.

Do not put every related term into `## Concepts`.

Do not make the final `## Concepts` section identical to Pass 3 `Related Concepts`.

Before finalizing `## Concepts`, perform a concept deduplication pass.

Avoid keeping two Core Concepts that mainly describe the same layer, mechanism, or parent-child relationship unless the paper's contribution explicitly depends on the distinction between them.

For example, usually do not include both:

- `[[RDMA]]` and `[[One-sided RDMA]]`
- `[[RDMA]]` and `[[RDMA Atomic]]`
- `[[Index]]` and `[[Remote Index]]`
- `[[Cache]]` and `[[Metadata Caching]]`
- `[[Storage]]` and `[[Log-structured Storage]]`

When two concepts overlap, keep the concept that is more specific to the paper's core contribution, and move the broader or supporting concept to Pass 3 `Related Concepts` or inline text.

If the broader concept is the actual research setting and the specific concept is only an implementation detail, keep the broader concept. If the specific concept is the paper's main mechanism, keep the specific concept.

### Core Concepts

A concept should be treated as a Core Concept if it satisfies most of the following:

- It is necessary to understand the paper's main contribution.
- It appears repeatedly in the paper's problem, design, or evaluation.
- It can connect this paper to multiple other papers.
- It is useful for future system design or research comparison.
- It describes a method, design pattern, data structure, architecture, or central bottleneck.

Examples of Core Concepts:

- `[[LSM-tree]]`
- `[[Learned Index]]`
- `[[Layout-Index Co-design]]`
- `[[Read Amplification]]`
- `[[Remote Index]]`
- `[[Disaggregated Memory]]`
- `[[One-sided RDMA]]`
- `[[Log-structured Storage]]`
- `[[Concurrency Control]]`

### Supporting Concepts

A concept should be treated as a Supporting Concept if it is useful background but not central to the paper's main contribution.

Supporting Concepts may appear in Pass 2 or Pass 3 text, but should usually not be included in the final `## Concepts` section.

Examples of Supporting Concepts:

- workload types such as `[[Point Query]]` and `[[Range Scan]]`
- evaluation metrics such as `[[Tail Latency]]` and `[[Throughput]]`
- common implementation mechanisms such as `[[Bloom Filter]]` and `[[Cache]]`
- broad terms such as `[[Storage]]`, `[[Index]]`, `[[Query]]`, and `[[Performance]]`

### Link Budget Rules

Use the following concept budget unless the user asks otherwise:

- Final `## Concepts`: usually 3 to 7 Core Concepts.
- Pass 3 `Related Concepts`: usually 5 to 10 concepts.
- Inline links in the note: only link terms that are important for understanding or future retrieval.

### Generic Term Rules

Avoid linking generic terms unless the paper is directly about them.

Usually avoid:

- `[[Cache]]`
- `[[Latency]]`
- `[[Performance]]`
- `[[Query]]`
- `[[Index]]`
- `[[Storage]]`
- `[[Metadata]]`

Use more specific concepts when possible.

Prefer:

- `[[Metadata Caching]]` instead of `[[Cache]]`
- `[[Tail Latency]]` instead of `[[Latency]]`, only if tail latency is central
- `[[Remote Index]]` or `[[Learned Index]]` instead of `[[Index]]`
- `[[Log-structured Storage]]` instead of `[[Storage]]`

### Workload and Metric Rules

Workload terms should only be included in final `## Concepts` if they are central to the paper's contribution.

For example:

- `[[Point Query]]` should be a Core Concept only if the paper's core design is specifically optimized around point queries.
- `[[Range Scan]]` should be a Core Concept only if range scan support is a central contribution.
- `[[Tail Latency]]` should be a Core Concept only if the paper's main contribution is about tail latency.

Otherwise, mention them in Evaluation, Questions, or Related Concepts, but do not include them in final `## Concepts`.

### Concept Output Rules

Under the final `## Concepts` section, write only Core Concepts.

Before writing the final list, check each pair of concepts and ask:

- Do these two concepts help retrieve meaningfully different papers later?
- Does each concept represent a distinct role in the paper, such as setting, data structure, bottleneck, or mechanism?
- Would replacing one with the other lose important information about the paper's contribution?

If the answer is no, remove the weaker or broader duplicate.

Example:

- `[[LSM-tree]]`
- `[[Learned Index]]`
- `[[Layout-Index Co-design]]`
- `[[Read Amplification]]`
- `[[Read-optimized Storage]]`

Do not include every term that appeared in the paper.

Do not include a concept only because it appears once.

Do not include a concept only because it is a common system term.

## 9. Final Output Template

The final note should use this exact structure:

# <Paper Title>

## Metadata

- Title:
- Authors:
- Year:
- Venue:
- DOI / URL:
- PDF:
- Status:
- Tags:
- Related Concepts:
- Related Papers:

---

## Reading Decision

- Priority:
- Reason:
- Next Action:

---

## Pass 1 - Skim

### 1. Category

### 2. Problem

### 3. Core Idea

### 4. Key Terms

### 5. Relevance

### 6. Decision

---

## Pass 2 - Understand

### 1. Problem

### 2. Motivation

### 3. Key Idea

### 4. Design

### 5. Algorithm / Workflow

### 6. Evaluation

### 7. Assumptions

### 8. Limitations

### 9. Questions

---

## Pass 3 - Reconstruct

### 1. Re-explain in My Own Words

### 2. Core Trade-offs

### 3. System Pattern

### 4. Reusable Ideas

### 5. Engineering Takeaways

### 6. Related Concepts

### 7. Related Papers

### 8. Future Reading / Follow-up

---

## Concepts

-

---

## Questions

-

---

## My Notes

-

## 10. Agent Behavior Rules

The agent must follow these rules:

1. Do not only summarize the paper.
2. Always separate Pass 1, Pass 2, and Pass 3.
3. Always identify the research problem.
4. Always identify the key idea.
5. Always identify assumptions and limitations.
6. Always extract reusable concepts.
7. Use Obsidian links for important concepts, but avoid excessive concept linking.
8. Keep the final `## Concepts` section limited to Core Concepts.
9. Do not create too many low-value concepts.
10. Do not hallucinate paper details.
11. If the paper is unclear or the agent is uncertain, write the uncertainty explicitly.
12. Prefer engineering insight over generic academic summary.
13. Prefer structured Markdown output.
14. Keep the final output suitable for direct use in Obsidian.

## 11. User Interaction Rules

When the user asks to use this skill:

- If the user asks for a quick judgment, only perform Pass 1.
- If the user asks for full reading, perform Pass 1, Pass 2, and Pass 3.
- If the paper is Low Priority after Pass 1, mention that deeper reading may not be worth it.
- If the paper is Medium or High Priority, continue with Pass 2 and Pass 3 when requested.
- If the user provides a specific paper path, use that path.
- If no output filename is specified, use the paper title or PDF filename.
- If the user asks to control graph density, reduce final `## Concepts` to 3 to 5 Core Concepts.

## 12. Example Commands

The user may say:

`Use paper-three-pass to read 01_Papers/raw/RACE.pdf`

or:

`请按照 paper-three-pass skill 阅读 01_Papers/raw/RACE.pdf`

or:

`对这篇论文执行三遍阅读法，并输出 Obsidian Markdown`

Expected result:

`01_Papers/notes/<paper-name>.md`

## 13. Version

- Version: 0.2
- Method: Keshav's three-pass paper reading method
- Target: AI-assisted systems paper reading
- Main change from v0.1: added concept hierarchy and link budget rules to avoid noisy Obsidian graph links
