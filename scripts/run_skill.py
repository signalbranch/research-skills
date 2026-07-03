#!/usr/bin/env python3
from pathlib import Path
import argparse
import os
import subprocess
import sys


def detect_vault_root() -> Path:
    env = os.environ.get("RESEARCH_VAULT_ROOT")
    if env:
        root = Path(env).expanduser().resolve()
        if (root / "01_Papers").exists():
            return root
        raise SystemExit(f"RESEARCH_VAULT_ROOT does not look like a vault root: {root}")

    current = Path.cwd().resolve()
    for candidate in [current, *current.parents]:
        if (candidate / "01_Papers").exists():
            return candidate
    raise SystemExit("Could not find vault root. Run inside the vault or set RESEARCH_VAULT_ROOT.")


def codex_exec(vault: Path, prompt: str, output_name: str) -> None:
    output_path = vault / "07_Automation" / "generated" / output_name
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "codex",
        "exec",
        "-C",
        str(vault),
        "-s",
        "workspace-write",
        "-a",
        "never",
        "--ephemeral",
        "-o",
        str(output_path),
        "-",
    ]
    subprocess.run(cmd, input=prompt, text=True, check=True)


def paper_read_prompt(pdf: str) -> tuple[str, str]:
    paper_stem = Path(pdf).stem
    prompt = (
        "请读取 research-skills skill，并使用其中的 paper-read 模式处理下面论文：\n\n"
        f"Paper:\n`01_Papers/raw/{pdf}`\n\n"
        "要求：\n"
        f"1. 创建或更新输出文件：`01_Papers/notes/{paper_stem}.md`\n"
        "2. 使用 Obsidian Markdown。\n"
        "3. 执行 Pass 1、Pass 2、Pass 3。\n"
        "4. 重要概念使用 `[[概念名]]` 双链。\n"
        "5. 如果论文细节不确定，请明确写在 `Questions` 中。\n"
    )
    return prompt, f"paper-read-{paper_stem}-codex-last-message.txt"


def paper_compare_prompt(output: str, notes: list[str]) -> tuple[str, str]:
    note_list = "\n".join(f"- `{note}`" for note in notes)
    prompt = (
        "请读取 research-skills skill，并使用其中的 paper-compare 模式比较以下论文笔记：\n\n"
        f"{note_list}\n\n"
        "要求：\n"
        f"1. 输出到：`03_Comparisons/{output}.md`\n"
        "2. 必须包含 Comparison Table、Key Similarities、Key Differences、Core Trade-offs、Engineering Takeaways。\n"
        "3. 不要重新阅读 PDF，只基于 paper notes。\n"
    )
    return prompt, f"paper-compare-{output}-codex-last-message.txt"


def concept_note_prompt(concept: str, sources: list[str]) -> tuple[str, str]:
    source_list = "\n".join(f"- `{src}`" for src in sources)
    prompt = (
        "请读取 research-skills skill，并使用其中的 concept-note 模式创建或更新概念页：\n\n"
        f"Concept:\n`[[{concept}]]`\n\n"
        f"输入材料：\n{source_list}\n\n"
        f"输出到：`02_Concepts/{concept}.md`\n"
    )
    return prompt, f"concept-note-{concept}-codex-last-message.txt"


def topic_summarize_prompt(topic: str, sources: list[str]) -> tuple[str, str]:
    source_list = "\n".join(f"- `{src}`" for src in sources)
    prompt = (
        "请读取 research-skills skill，并使用其中的 topic-summarize 模式创建或更新 topic note：\n\n"
        f"Topic:\n`{topic}`\n\n"
        f"输入材料：\n{source_list}\n\n"
        f"输出到：`04_Topics/{topic}.md`\n"
    )
    return prompt, f"topic-summarize-{topic}-codex-last-message.txt"


def workflow_prompt(topic: str, papers: list[str]) -> tuple[str, str]:
    paper_list = "\n".join(f"- `01_Papers/raw/{pdf}`" for pdf in papers)
    prompt = (
        "请读取 research-skills skill，并使用其中的 workflow 模式完成完整研究流程：\n\n"
        f"Topic:\n`{topic}`\n\n"
        f"Input PDFs:\n{paper_list}\n"
    )
    return prompt, f"workflow-{topic}-codex-last-message.txt"


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the research-skills Codex skill against a research vault.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_read = sub.add_parser("paper-read")
    p_read.add_argument("pdf")

    p_compare = sub.add_parser("paper-compare")
    p_compare.add_argument("--output", required=True)
    p_compare.add_argument("notes", nargs="+")

    p_concept = sub.add_parser("concept-note")
    p_concept.add_argument("--concept", required=True)
    p_concept.add_argument("sources", nargs="+")

    p_topic = sub.add_parser("topic-summarize")
    p_topic.add_argument("--topic", required=True)
    p_topic.add_argument("sources", nargs="+")

    p_workflow = sub.add_parser("workflow")
    p_workflow.add_argument("--topic", required=True)
    p_workflow.add_argument("--papers", nargs="+", required=True)

    args = parser.parse_args()
    vault = detect_vault_root()

    if args.command == "paper-read":
        prompt, output_name = paper_read_prompt(args.pdf)
    elif args.command == "paper-compare":
        prompt, output_name = paper_compare_prompt(args.output, args.notes)
    elif args.command == "concept-note":
        prompt, output_name = concept_note_prompt(args.concept, args.sources)
    elif args.command == "topic-summarize":
        prompt, output_name = topic_summarize_prompt(args.topic, args.sources)
    else:
        prompt, output_name = workflow_prompt(args.topic, args.papers)

    codex_exec(vault, prompt, output_name)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(exc.returncode)
