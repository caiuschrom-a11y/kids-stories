"""kids-stories CLI."""

from __future__ import annotations

from pathlib import Path

import click

from .story import generate


@click.group()
def cli() -> None:
    """Personalized bedtime story generator."""


@cli.command()
@click.option("--name", required=True)
@click.option("--age", type=int, required=True)
@click.option("--themes", required=True, help="Comma-separated, e.g. 'dinosaurs,space,kindness'")
@click.option("--lesson", help="Optional gentle lesson to weave in")
@click.option("--minutes", type=int, default=7)
@click.option("--out", type=click.Path(path_type=Path), required=True)
def story(name: str, age: int, themes: str, lesson: str | None, minutes: int, out: Path) -> None:
    s = generate(
        child_name=name, child_age=age,
        themes=[t.strip() for t in themes.split(",") if t.strip()],
        lesson=lesson, target_minutes=minutes,
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# {s.title}\n\n_{s.estimated_minutes} min read • {s.word_count} words_\n\n{s.body}\n", encoding="utf-8")
    click.echo(f"wrote {out}  ({s.word_count} words, ~{s.estimated_minutes} min)")


if __name__ == "__main__":
    cli()
