Skill: concept-note
1. Purpose

This skill creates or updates an Obsidian concept note based on multiple paper notes and comparison notes.

The goal is not to define a concept like a dictionary. The goal is to build a reusable research knowledge node that connects papers, explains trade-offs, and captures engineering insights.

This skill is optimized for systems research concepts, including storage systems, KV stores, index structures, RDMA, disaggregated memory, caching, concurrency control, learned indexes, LSM-tree optimizations, and performance bottlenecks.

2. Input

The input can be:

one concept name
multiple paper notes
one or more comparison notes
optional user notes

Default input folders:

01_Papers/notes/

03_Comparisons/

Example input:

Concept: LSM-tree

01_Papers/notes/ALEX.md

01_Papers/notes/RMI.md

03_Comparisons/Learned Index Papers.md

The agent should primarily use existing paper notes and comparison notes.

The agent should not reread original PDFs unless the user explicitly asks.

3. Output

The output is one concept note.

Default output folder:

02_Concepts/

Example output:

02_Concepts/LSM-tree.md

The output note must be valid Markdown and ready to use in Obsidian.

4. When to Create a Concept Note

The agent should create a concept note only when the concept is reusable and valuable.

A good concept should satisfy most of these conditions:

It appears in at least two paper notes.
It helps compare multiple papers.
It explains an important system design idea.
It represents a recurring bottleneck, data structure, architecture, mechanism, or trade-off.
It is useful for future research or engineering design.

Avoid creating concept notes for:

generic words
one-off implementation details
section names
paper-specific module names
vague performance terms

Usually avoid concepts like:

[[Cache]]
[[Index]]
[[Storage]]
[[Query]]
[[Performance]]
[[Latency]]

Prefer more specific concepts like:

[[Metadata Caching]]
[[Learned Index]]
[[Remote Index]]
[[Log-structured Storage]]
[[Read Amplification]]
[[Layout-Index Co-design]]
[[One-sided RDMA]]
5. Workflow Overview

The agent should build a concept note in six stages:

Identify the concept scope.
Collect evidence from paper notes and comparison notes.
Write a clear working definition.
Explain why the concept matters.
Connect the concept to related papers and related concepts.
Extract trade-offs, engineering takeaways, and open questions.

The agent must not simply paste summaries from papers.

The concept note should be a reusable knowledge node.

6. Concept Scope

Before writing the concept note, the agent should clarify the concept scope internally.

The agent should answer:

What does this concept mean in this research context?
Is it a data structure, mechanism, bottleneck, architecture, design pattern, metric, or workload?
What is included in this concept?
What is outside the scope of this concept?
Is there a more specific concept name that should be used?

For example:

[[Cache]] is too broad.

Better alternatives may be:

[[Metadata Caching]]
[[Client-side Caching]]
[[Index Caching]]
[[Cache Coherence]]

[[Index]] is too broad.

Better alternatives may be:

[[Learned Index]]
[[Remote Index]]
[[LSM-tree Index]]
[[Secondary Index]]
7. Evidence Collection

The agent should gather evidence from the provided notes.

For each related paper note, extract:

how the paper uses or discusses the concept
what problem the concept helps solve
what design choice is related to the concept
what trade-off is involved
what limitation or assumption is mentioned
whether the concept is central or supporting in that paper

The agent should not invent relationships that are not supported by the notes.

If the notes are insufficient, write the uncertainty explicitly.

8. Output Format

The final concept note should use this structure:

<Concept Name>
Definition

Write a concise definition in the context of systems research.

The definition should be clear enough that the user can understand the concept later without rereading the original papers.

Why It Matters

Explain why this concept is important.

Focus on:

what problem it helps solve
what bottleneck it addresses
why it appears repeatedly across papers
why it matters for system design
Core Intuition

Explain the concept in simple terms.

The goal is to capture the mental model, not just the formal definition.

Good style:

"The key idea is..."
"The system is trying to avoid..."
"The hidden cost is..."
"The main trade-off is..."
Related Papers

List related papers and explain the role of the concept in each paper.

Use this format:

[[Paper A]]
Role:
How this paper uses the concept:
Related trade-off:
Limitation or assumption:
[[Paper B]]
Role:
How this paper uses the concept:
Related trade-off:
Limitation or assumption:

Do not list a paper unless the concept is actually relevant to that paper.

Related Concepts

List related concepts using Obsidian links.

Usually include 5 to 10 concepts.

Avoid generic concepts unless they are central.

Examples:

[[LSM-tree]]
[[Read Amplification]]
[[Write Amplification]]
[[Compaction]]
[[Learned Index]]
[[Remote Index]]
[[Metadata Caching]]
Common Design Patterns

Explain recurring patterns related to this concept.

For each pattern, use this format:

Pattern: <Pattern Name>
Problem:
Idea:
When it works:
Hidden cost:

Example:

Pattern: Cache remote metadata locally
Problem: Remote metadata access adds extra round trips.
Idea: Keep frequently used metadata on the client side.
When it works: Workloads have locality and metadata is relatively stable.
Hidden cost: Cache invalidation and freshness become harder.
Core Trade-offs

Analyze the major trade-offs.

For each trade-off, use this format:

Trade-off: <name>
Choice A:
Choice B:
Why it matters:
Engineering implication:

Examples of common system trade-offs:

read performance vs write performance
latency vs throughput
memory overhead vs lookup speed
local computation vs remote access
CPU overhead vs network overhead
consistency vs performance
generality vs specialization
simplicity vs optimization
cache efficiency vs freshness
compactness vs update complexity
Engineering Takeaways

Write actionable engineering lessons.

Bad takeaway:

This concept improves performance.

Good takeaway:

If lookup latency is dominated by remote metadata accesses, reducing the number of remote round trips may matter more than optimizing local CPU instructions.

The takeaways should help future system design or implementation.

When to Use

Explain when this concept is useful.

Consider:

workload characteristics
hardware assumptions
deployment environment
read/write ratio
consistency requirements
memory budget
scalability requirements
When Not to Use

Explain when this concept may be a poor fit.

Consider:

update-heavy workloads
highly skewed workloads
unstable metadata
strict consistency requirements
limited memory budget
high implementation complexity
weak evaluation evidence
Open Questions

List unresolved questions.

Good questions:

How does this idea behave under highly skewed workloads?
Does this design still help when updates dominate reads?
What is the hidden memory overhead?
Can this be combined with another concept?
Is the evaluation workload realistic?
Notes

Use this section for the user's own thoughts.

9. Writing Rules

The agent must follow these rules:

Do not write a dictionary-style definition only.
Do not summarize papers independently without extracting the concept.
Always explain why the concept matters.
Always connect the concept to related papers.
Always identify trade-offs.
Always include engineering takeaways.
Always include when to use and when not to use.
Use Obsidian links for related papers and related concepts.
Avoid excessive links.
Avoid generic concept names.
Do not invent paper relationships that are not supported by the notes.
If the evidence is weak or missing, say so explicitly.
Keep the note useful for future review and comparison.
10. Concept Naming Rules

Use stable, specific concept names.

Prefer canonical names used in systems research.

Use singular or standard technical forms consistently.

Examples:

Use:

LSM-tree
Learned Index
Read Amplification
Write Amplification
Layout-Index Co-design
Remote Index
Metadata Caching
One-sided RDMA

Avoid inconsistent variants:

LSM Tree
LSM trees
Learned Indexes
Read Amp
Index Layout Co Design

If a concept already exists in 02_Concepts/, reuse the existing name.

If two names refer to the same concept, prefer the more standard or more specific name.

11. Link Budget Rules

The agent should avoid turning the concept note into a dense link graph.

Use the following budget unless the user asks otherwise:

Related Papers: usually 2 to 8 papers.
Related Concepts: usually 5 to 10 concepts.
Inline links: only link important concepts or paper names.
Avoid linking the same concept repeatedly in every paragraph.

The goal is to create useful graph connections, not maximum graph density.

12. Quality Checklist

Before finishing the concept note, check whether the note answers:

What does this concept mean?
Why does it matter?
Which papers use it?
How do different papers use it differently?
What trade-offs does it introduce?
When should this idea be used?
When should it be avoided?
What engineering lesson should I remember?
What should I read or compare next?

If not, revise the note.

13. User Interaction Rules

When the user asks to create a concept note:

If the user provides a concept name, use it.
If the user provides paper notes, read those notes.
If the user provides a comparison note, use it as additional context.
If the user provides only a concept name, search relevant paper notes under 01_Papers/notes/.
If the concept appears in too few notes, still create a draft but mark evidence as limited.
If the concept name is too generic, suggest a more specific name and proceed with the better name when obvious.
If no output file is specified, create or update 02_Concepts/<Concept Name>.md.
14. Example Commands

The user may say:

Use concept-note to create a note for [[LSM-tree]] based on these paper notes.

or:

请按照 concept-note skill，为 Learned Index 创建概念笔记。

or:

请基于 01_Papers/notes/paper1.md 和 01_Papers/notes/paper2.md 生成 [[Read Amplification]] 的概念页。

Expected output:

02_Concepts/<Concept Name>.md

15. Version
Version: 0.1
Target: AI-assisted concept note generation
Input: paper notes and comparison notes
Output: Obsidian-ready concept note under 02_Concepts/