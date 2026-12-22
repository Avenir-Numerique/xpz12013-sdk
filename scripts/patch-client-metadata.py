#!/usr/bin/env python3
"""Corrects the package metadata written by openapi-generator in clients/.

The generator takes the author from the spec (AFNOR) and leaves placeholders for the repository and
the license. The packages are published by Avenir Numérique (Neotimo), under this repository's license.
Called by generate-clients.sh and generate-clients.ps1. Fails when an expected text is missing, so that
a generator upgrade cannot silently bring the wrong metadata back.
"""
import json
import re
import sys
from pathlib import Path

OWNER, REPO = "Avenir-Numerique", "xpz12013-sdk"
URL = f"https://github.com/{OWNER}/{REPO}"
AUTHOR = "Avenir Numérique (Neotimo)"
SERVICES = {"flow": "Flow Service", "directory": "Directory Service"}


def write(path, text):
    path.write_text(text, encoding="utf-8", newline="\n")


def sub(path, *rules):
    text = path.read_text(encoding="utf-8")
    for pattern, replacement in rules:
        text, count = re.subn(pattern, lambda _: replacement, text, flags=re.S | re.M)
        if count != 1:
            sys.exit(f"{path}: {count} match(es) for {pattern!r}, 1 expected")
    write(path, text)


def main(clients):
    for service, label in SERVICES.items():
        python, typescript, java = (clients / lang / service for lang in ("python", "typescript", "java"))

        summary = f"Client Python du {label} de la norme AFNOR XP Z12-013"
        sub(python / "setup.py",
            (r"^from setuptools import setup, find_packages  # noqa: H301$",
             "from pathlib import Path\n\nfrom setuptools import setup, find_packages  # noqa: H301"),
            (r'^    description=".*?",$', f'    description="{summary}",'),
            (r'^    author=".*?",$', f'    author="{AUTHOR}",'),
            (r'^    author_email=".*?",$', '    license="MIT",'),
            (r'^    url="",$', f'    url="{URL}",'),
            (r'^    long_description="""\\\n.*?""",  # noqa: E501$',
             '    long_description=(Path(__file__).parent / "README.md").read_text(encoding="utf-8"),'))
        sub(python / "pyproject.toml",
            (r'^description = ".*?"$', f'description = "{summary}"'),
            (r'^authors = \[.*?\]$', f'authors = ["{AUTHOR}"]'),
            (r'^license = "NoLicense"$', 'license = "MIT"'))

        package = typescript / "package.json"
        data = json.loads(package.read_text(encoding="utf-8"))
        data["description"] = f"Client TypeScript du {label} de la norme AFNOR XP Z12-013"
        data["author"] = AUTHOR
        data["license"] = "MIT"
        # npm refuses a Trusted Publishing release whose repository is not the publishing one.
        data["repository"]["url"] = f"git+{URL}.git"
        write(package, json.dumps(data, ensure_ascii=False, indent=2) + "\n")

        sub(java / "pom.xml",
            (r"<scm>.*?</scm>",
             f"<scm>\n        <connection>scm:git:{URL}.git</connection>\n        <url>{URL}</url>\n    </scm>"),
            (r"<name>Unlicense</name>\s*<url>.*?</url>",
             f"<name>MIT</name>\n            <url>{URL}/blob/main/LICENSE</url>"),
            (r"<developer>.*?</developer>",
             f"<developer>\n            <name>{AUTHOR}</name>\n            <organizationUrl>{URL}</organizationUrl>\n        </developer>"))

        # Placeholders left in the READMEs, pyproject.toml and git_push.sh.
        for root in (python, typescript, java):
            for path in sorted(p for p in root.rglob("*") if p.suffix in {".md", ".toml", ".sh"}):
                text = path.read_text(encoding="utf-8")
                if "GIT_USER_ID" in text or "GIT_REPO_ID" in text:
                    write(path, text.replace("GIT_USER_ID", OWNER).replace("GIT_REPO_ID", REPO))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
