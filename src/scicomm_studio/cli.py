"""Typer CLI: `scicomm new "量子纠缠"`."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Optional

import typer
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel

from scicomm_studio import __version__
from scicomm_studio.client import DEFAULT_MODEL, XAIError
from scicomm_studio.export.excel import write_excel
from scicomm_studio.export.markdown import write_markdown
from scicomm_studio.pipeline import Part, StudioPipeline

app = typer.Typer(
    name="scicomm",
    help="科普工坊 (scicomm-studio) — 用 Grok 生成编辑简报、科普书单与短视频拍摄包。",
    add_completion=False,
    no_args_is_help=True,
)
console = Console()


def _slug(topic: str) -> str:
    s = re.sub(r"\s+", "-", topic.strip())
    s = re.sub(r"[^\w\u4e00-\u9fff\-]+", "", s, flags=re.UNICODE)
    return s[:60] or "topic"


@app.callback()
def main() -> None:
    """科普工坊 CLI."""
    load_dotenv()  # local .env if present; never required for --mock


@app.command("version")
def version_cmd() -> None:
    """Print package version."""
    console.print(f"scicomm-studio {__version__}")


@app.command("new")
def new_cmd(
    topic: str = typer.Argument(..., help="选题，例如：量子纠缠"),
    out: Path = typer.Option(
        Path("out"),
        "--out",
        "-o",
        help="输出目录（其下会再建选题子目录）",
    ),
    audience: Optional[str] = typer.Option(
        None, "--audience", "-a", help="主受众描述"
    ),
    extra: Optional[str] = typer.Option(
        None, "--extra", "-e", help="额外编辑约束"
    ),
    duration: int = typer.Option(
        60, "--duration", "-d", help="短视频目标时长（秒）"
    ),
    parts: str = typer.Option(
        "all",
        "--parts",
        "-p",
        help="生成范围：all | brief | books | video",
    ),
    format: str = typer.Option(
        "md,xlsx",
        "--format",
        "-f",
        help="导出格式，逗号分隔：md,xlsx,json",
    ),
    mock: bool = typer.Option(
        False,
        "--mock",
        help="不调用 API，使用内置样例数据（测试/演示）",
    ),
    model: Optional[str] = typer.Option(
        None,
        "--model",
        "-m",
        help=f"覆盖模型 id（默认 {DEFAULT_MODEL} 或环境变量 XAI_MODEL）",
    ),
) -> None:
    """为选题生成完整三件套（或其中一部分）并导出。"""
    part: Part
    if parts not in {"all", "brief", "books", "video"}:
        console.print("[red]--parts 只能是 all / brief / books / video[/red]")
        raise typer.Exit(2)
    part = parts  # type: ignore[assignment]

    formats = {x.strip().lower() for x in format.split(",") if x.strip()}
    if not formats:
        formats = {"md", "xlsx"}
    unknown = formats - {"md", "xlsx", "json"}
    if unknown:
        console.print(f"[red]未知格式: {', '.join(sorted(unknown))}[/red]")
        raise typer.Exit(2)

    from scicomm_studio.client import GrokClient

    client = GrokClient(model=model)
    pipeline = StudioPipeline(client=client, mock=mock)

    console.print(
        Panel.fit(
            f"[bold]选题[/bold] {topic}\n"
            f"[bold]模式[/bold] {'mock（离线样例）' if mock else 'live（xAI API）'}\n"
            f"[bold]模型[/bold] {client.model if not mock else 'mock'}",
            title="科普工坊",
        )
    )

    try:
        pkg = pipeline.generate(
            topic,
            audience=audience,
            extra=extra,
            duration_sec=duration,
            parts=part,
        )
    except (XAIError, ValueError) as exc:
        console.print(f"[red]失败：{exc}[/red]")
        raise typer.Exit(1) from exc

    dest = Path(out) / _slug(topic)
    dest.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    if "md" in formats:
        written.append(write_markdown(pkg, dest / "package.md"))
    if "xlsx" in formats:
        written.append(write_excel(pkg, dest / "package.xlsx"))
    if "json" in formats:
        jp = dest / "package.json"
        jp.write_text(
            pkg.model_dump_json(indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        written.append(jp)

    console.print("[green]已写出：[/green]")
    for p in written:
        console.print(f"  • {p}")
