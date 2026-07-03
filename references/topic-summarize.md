Skill: topic-summarize
1. Purpose

This skill creates or updates an Obsidian topic note based on multiple paper notes, comparison notes, and concept notes.

The goal is to build a research map for a specific topic, not just a long summary.

A topic note should help the user understand:

what problem this research direction is trying to solve
why the problem matters
what technical routes exist
which papers represent each route
what trade-offs exist across routes
what concepts are central to the topic
what engineering lessons can be reused
what open questions remain
what to read next

This skill is optimized for systems research topics, including storage systems, KV stores, index structures, RDMA, disaggregated memory, learned indexes, LSM-tree optimizations, caching, concurrency control, and performance optimization.

2. Input

The input can include:

one topic name
multiple paper notes
one or more comparison notes
multiple concept notes
optional user notes

Default input folders:

01_Papers/notes/

02_Concepts/

03_Comparisons/

Example input:

Topic: LSM Learned Index

Paper notes:

01_Papers/notes/paper1.md
01_Papers/notes/paper2.md
01_Papers/notes/paper3.md

Comparison notes:

03_Comparisons/LSM Learned Index Papers.md

Concept notes:

02_Concepts/LSM-tree.md
02_Concepts/Learned Index.md
02_Concepts/Read Amplification.md

The agent should primarily use existing notes.

The agent should not reread original PDFs unless the user explicitly asks.

3. Output

The output is one topic note.

Default output folder:

04_Topics/

Example output:

04_Topics/LSM Learned Index.md

The output note must be valid Markdown and ready to use in Obsidian.

4. When to Create a Topic Note

The agent should create a topic note when there is enough material to form a research map.

A good topic usually has:

at least 2 to 3 related paper notes
at least 1 comparison note, if available
at least 2 to 3 related concept notes, if available
a clear research problem or technical direction
multiple possible design choices or technical routes

If the evidence is limited, the agent may still create a draft topic note, but it must clearly mark the note as incomplete.

5. Workflow Overview

The agent should build a topic note in seven stages:

Identify the topic scope.
Collect evidence from paper notes, comparison notes, and concept notes.
Summarize the core problem of the topic.
Organize papers into technical routes.
Compare routes and identify trade-offs.
Extract reusable engineering insights.
Identify open questions and future reading directions.

The agent must not simply concatenate paper summaries.

The topic note should function as a research map.

6. Topic Scope

Before writing the topic note, the agent should clarify the topic scope internally.

The agent should answer:

What is the topic about?
What problem space does it cover?
What is inside the scope?
What is outside the scope?
Is the topic name too broad?
Is there a better or more specific topic name?

Examples:

Storage is too broad.

Better:

LSM-tree Optimization
LSM Learned Index
Log-structured KV Store

Index is too broad.

Better:

Remote Index
Learned Index
RDMA-based Index
Layout-Index Co-design

RDMA is too broad.

Better:

RDMA-based Key-Value Store
RDMA-based Index
Disaggregated Memory Index

If the topic is too broad, suggest a narrower title and proceed with the narrower scope when obvious.

7. Evidence Collection

The agent should gather evidence from the provided notes.

From each paper note, extract:

research problem
key idea
system pattern
core trade-offs
assumptions
limitations
related concepts
engineering takeaways

From each comparison note, extract:

comparison dimensions
key similarities
key differences
technical evolution
cross-paper trade-offs
open questions

From each concept note, extract:

definition
why it matters
related papers
design patterns
trade-offs
when to use / when not to use

The agent should not invent facts that are not supported by the notes.

If the notes are insufficient, write the uncertainty explicitly.

8. Output Format

The final topic note should use this structure:

<Topic Name>
Metadata
Topic:
Status:
Source Papers:
Source Comparisons:
Source Concepts:
Tags:
Last Updated:
1. One-line Summary

Summarize the topic in one or two sentences.

The summary should answer:

what the topic is about
why it matters
what the main technical tension is
2. Scope

Explain what this topic includes and excludes.

Include:

what problem space this topic covers
what kinds of systems or workloads are relevant
what is not covered by this topic note
3. Core Problem

Explain the central problem of this topic.

For systems topics, prefer path-level or bottleneck-level explanations.

Good style:

The system is trying to reduce...
The main bottleneck is...
The hard part is...
Existing systems struggle because...

Avoid vague statements such as:

performance is bad
storage is inefficient
indexing is hard
4. Why It Matters

Explain why this topic is important.

Consider:

performance impact
system scalability
hardware trends
workload changes
deployment constraints
engineering cost
research importance
5. Key Concepts

List the core concepts that define this topic.

Usually include 5 to 12 concepts.

Avoid noisy or overly generic concepts.

Use Obsidian links.

Examples:

[[LSM-tree]]
[[Learned Index]]
[[Read Amplification]]
[[Write Amplification]]
[[Compaction]]
[[Layout-Index Co-design]]
[[Remote Index]]
[[One-sided RDMA]]
6. Representative Papers

List representative papers and explain their role in the topic.

Use this format:

[[Paper A]]
Role in this topic:
Core problem:
Key idea:
Main contribution:
Main limitation:
[[Paper B]]
Role in this topic:
Core problem:
Key idea:
Main contribution:
Main limitation:

Do not list a paper unless it is clearly relevant to the topic.

7. Technical Routes

Group papers into technical routes.

A technical route is a family of approaches that solve the topic's problem in a similar way.

Example routes:

Route 1: Learned index based optimization
Route 2: Layout-index co-design
Route 3: Cache-based optimization
Route 4: Remote-memory based design
Route 5: Log-structured write path

For each route, use this format:

Route: <Route Name>
Core idea:
Representative papers:
What it optimizes:
What it assumes:
Strengths:
Weaknesses:
Best fit:
Poor fit:
8. Comparison Across Routes

Compare technical routes rather than individual papers only.

Use a Markdown table.

Recommended format:

Dimension	Route A	Route B	Route C
Core idea			
Optimized path			
Read performance			
Write performance			
Memory overhead			
Implementation complexity			
Assumptions			
Best workload			
Main limitation			

The agent may adjust dimensions based on the topic.

9. Core Trade-offs

Analyze the major trade-offs of this topic.

For each trade-off, use this format:

Trade-off: <name>
Choice A:
Choice B:
Why it matters:
Papers / routes involved:
Engineering implication:

Common systems trade-offs include:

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
layout efficiency vs update flexibility
learned prediction accuracy vs correction cost

The agent must explain the trade-off, not just list it.

10. Technical Evolution

Explain how the topic evolves across papers.

Consider:

What problem did earlier papers focus on?
What limitation did later papers address?
Did later work relax an assumption?
Did later work introduce a new bottleneck?
Are papers competing, complementary, or orthogonal?
Is there a clear evolution path?

Use one or more labels if helpful:

Evolutionary
Complementary
Competing
Orthogonal
Unclear
11. Engineering Takeaways

Extract reusable engineering lessons from the topic.

Each takeaway should be actionable.

Bad takeaway:

Learned indexes improve performance.

Good takeaway:

If lookup cost is dominated by unnecessary search after prediction, improving prediction precision only helps when the correction path is also cheap.

Good takeaway:

If read amplification dominates the workload, layout and index should be considered together instead of optimized independently.
12. When to Use This Direction

Explain when this technical direction is useful.

Consider:

workload characteristics
read/write ratio
skew
range query requirements
hardware assumptions
memory budget
consistency requirements
deployment environment
implementation complexity
13. When Not to Use This Direction

Explain when this technical direction may be a poor fit.

Consider:

update-heavy workloads
unstable data distribution
strict consistency requirements
limited memory budget
complex recovery requirements
unpredictable workload shifts
weak evaluation evidence
14. Open Questions

List unresolved research questions.

Good questions:

How robust is this route under workload shifts?
Does the design still help under update-heavy workloads?
What is the hidden memory overhead?
Can two technical routes be combined?
Are the evaluation workloads comparable?
What assumption is most likely to fail in production?

Avoid vague questions such as:

Can this be improved?
What is future work?
Is this good?
15. Future Reading Plan

Suggest future reading directions.

Do not list random papers unless supported by the existing notes.

Use this format:

Direction: <Direction Name>
Why read this next:
What question it helps answer:
Candidate papers / keywords:

Examples:

Direction: Update-friendly learned indexes
Why read this next: Existing notes suggest learned indexes may struggle with dynamic workloads.
What question it helps answer: How can learned indexes support frequent updates without expensive retraining?
Candidate papers / keywords: dynamic learned index, updatable learned index, LSM learned index
16. Personal Research Notes

Use this section for the user's own ideas, hypotheses, and project connections.

The agent may leave this section as a placeholder unless the user provides personal notes.

9. Writing Rules

The agent must follow these rules:

Do not simply concatenate summaries from paper notes.
Always organize the topic around problems, routes, trade-offs, and evolution.
Always distinguish paper-level insights from topic-level insights.
Always identify technical routes if possible.
Always include a cross-route comparison table when there are multiple routes.
Always extract engineering takeaways.
Always include when to use and when not to use.
Always include open questions.
Use Obsidian links for important papers and concepts.
Avoid excessive links.
Avoid generic concepts unless they are central to the topic.
Do not invent paper relationships that are not supported by the notes.
If evidence is limited, explicitly mark the topic note as incomplete.
Keep the note useful for future review, research planning, and engineering design.
10. Concept Linking Rules

The agent should avoid excessive concept linking.

Use concept links only when they help connect papers, routes, or trade-offs.

The ## Key Concepts section should usually contain 5 to 12 high-value concepts.

Avoid generic concepts unless they are central.

Usually avoid:

[[Cache]]
[[Index]]
[[Query]]
[[Performance]]
[[Storage]]
[[Latency]]
[[Metadata]]

Prefer specific concepts:

[[Metadata Caching]]
[[Remote Index]]
[[Learned Index]]
[[Layout-Index Co-design]]
[[Read Amplification]]
[[Write Amplification]]
[[One-sided RDMA]]
[[Log-structured Storage]]
11. Quality Checklist

Before finishing the topic note, check whether the note answers:

What is this topic about?
What problem does this topic solve?
Why does the topic matter?
What are the main technical routes?
Which papers represent each route?
What are the core trade-offs?
How did the topic evolve?
What can be reused in engineering?
When should this direction be used?
When should it be avoided?
What questions remain open?
What should I read next?

If not, revise the note.

12. User Interaction Rules

When the user asks to create a topic note:

If the user provides a topic name, use it.
If the user provides paper notes, read those notes.
If the user provides comparison notes, use them as high-priority synthesis material.
If the user provides concept notes, use them to clarify definitions and trade-offs.
If the user provides only a topic name, search relevant notes under 01_Papers/notes/, 02_Concepts/, and 03_Comparisons/.
If the evidence is limited, still create a draft but mark Status: draft / incomplete.
If the topic name is too broad, suggest a narrower name and proceed with the narrower scope when obvious.
If no output file is specified, create or update 04_Topics/<Topic Name>.md.
13. Example Commands

The user may say:

Use topic-summarize to create a topic note for LSM Learned Index.

or:

请按照 topic-summarize skill，总结 LSM-tree + Learned Index 这个方向。

or:

请基于这些 paper notes、comparison notes 和 concept notes 生成 04_Topics/LSM Learned Index.md。

Expected output:

04_Topics/<Topic Name>.md

14. Version
Version: 0.1
Target: AI-assisted topic-level research map generation
Input: paper notes, comparison notes, and concept notes
Output: Obsidian-ready topic note under 04_Topics/

测试时，你可以对 Agent 说：

请读取 05_Skills/topic-summarize.md，并按照这个 skill，为 <你的主题名> 创建 topic note。

输入材料：

01_Papers/notes/<论文1>.md
01_Papers/notes/<论文2>.md
01_Papers/notes/<论文3>.md
03_Comparisons/<你的比较笔记>.md
02_Concepts/<概念1>.md
02_Concepts/<概念2>.md

要求：

输出到 04_Topics/<你的主题名>.md。
使用 Obsidian Markdown。
只基于已有 notes，不重新阅读 PDF。
必须包含 Technical Routes、Comparison Across Routes、Core Trade-offs、Engineering Takeaways。
Key Concepts 控制在 5~12 个。