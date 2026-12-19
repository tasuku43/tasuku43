"""Validate profile YAML and build GitHub Markdown and a standalone Pages site."""
import argparse
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from jsonschema import Draft202012Validator
from markdown_it import MarkdownIt
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
SITE = ROOT / "site"
PAGES = ("resume", "portfolio")
MD = MarkdownIt("commonmark", {"html": False})


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(result) != len(node.value):
            raise ValueError(f"YAMLのキーが重複しています（{node.start_mark.line + 1}行目付近）")
        return result


def validate(name, data):
    schema = yaml.safe_load((CONTENT / f"{name}.schema.yaml").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    error = next(Draft202012Validator(schema).iter_errors(data), None)
    if error:
        raise ValueError(f"{name}.yaml {error.json_path}: {error.message}")
    if name == "resume":
        current = [role for job in data["experience"] for role in job.get("roles", [])
                   if role["end"] is None]
        if len(current) > 1:
            raise ValueError("現在の所属チームが複数あります")
        for group in data["achievements"]:
            for item in group["items"]:
                for placeholder in ("{before}", "{after}"):
                    if (placeholder in item["text"]) != ("comparison" in item):
                        raise ValueError("comparison と本文の {before}, {after} をセットで指定してください")


def load(name):
    source = (CONTENT / f"{name}.yaml").read_text(encoding="utf-8")
    data = yaml.load(source, Loader=UniqueLoader)
    validate(name, data)
    return data


def achievement(item):
    text = item["text"]
    if "comparison" in item:
        for key in ("before", "after"):
            text = text.replace("{" + key + "}", str(item["comparison"][key]))
    return text


def period(entry):
    return f"{entry['start']} ~ {entry['end'] or '現在'}"


def inline(text):
    # Only prose fields support inline Markdown. Do not enable raw HTML.
    for name in PAGES:
        text = text.replace(f"[{name}.md](./{name}.md)", f"[{name.title()}](#{name})")
    return Markup(MD.renderInline(text))


def render(resume, portfolio):
    env = Environment(loader=FileSystemLoader(SITE), undefined=StrictUndefined,
                      autoescape=lambda name: bool(name and name.endswith(".html")),
                      trim_blocks=True, lstrip_blocks=True, keep_trailing_newline=True)
    env.filters.update(inline=inline, period=period, achievement=achievement)
    context = dict(r=resume, p=portfolio)
    output = {}
    for name in PAGES:
        text = env.get_template(f"{name}.md").render(**context)
        output[f"{name}.md"] = text.strip() + "\n"
    output["dist/index.html"] = env.get_template("index.html").render(**context)
    return output


def write_files(output, check=False):
    stale = []
    for name, content in output.items():
        path = ROOT / name
        if check and path.suffix == ".md":
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                stale.append(name)
            continue
        path.parent.mkdir(exist_ok=True)
        path.write_text(content, encoding="utf-8")
    if stale:
        raise ValueError(f"{', '.join(stale)} が古くなっています。python build.py を実行してください")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check committed Markdown and build HTML")
    args = parser.parse_args()
    try:
        write_files(render(load("resume"), load("portfolio")), args.check)
    except (ValueError, yaml.YAMLError) as error:
        parser.error(str(error))
