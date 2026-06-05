#!/usr/bin/env python3
"""Static site sanity checks for generated HTML/CSS/JS outputs."""

from __future__ import annotations

import argparse
from fnmatch import fnmatch
import json
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.parse import unquote, urlsplit


TEXT_EXTS = {
    ".html",
    ".htm",
    ".css",
    ".js",
    ".mjs",
    ".cjs",
    ".json",
    ".md",
    ".txt",
    ".svg",
    ".xml",
    ".webmanifest",
}

SKIP_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".cache",
    ".venv",
    "__pycache__",
    "node_modules",
}

VENDOR_DIRS = {
    "vendor",
    "vendors",
    "third_party",
    "third-party",
}

SKIP_SCHEMES = {
    "http",
    "https",
    "mailto",
    "tel",
    "sms",
    "javascript",
    "data",
    "blob",
}

PLACEHOLDER_RE = re.compile(
    r"\b(TODO|FIXME|REPLACE_ME|replace me|your name|your title|"
    r"example\.com|hello@example\.com|lorem ipsum|placeholder|"
    r"sample post|sample project|coming soon)\b",
    re.IGNORECASE,
)

MOJIBAKE_RE = re.compile(
    r"(\ufffd|ï¿½|Ã[\u0080-\u00bf]|Â[\u0080-\u00bf]?|"
    r"â[\u0080-\u00bf]{1,2}|[åäæçèé][\u0080-\u00bf])"
)


MOJIBAKE_RE = re.compile(
    "(\ufffd|\u00ef\u00bf\u00bd|\u00c3[\u0080-\u00bf]|\u00c2[\u0080-\u00bf]?|"
    "\u00e2[\u0080-\u00bf]{1,2}|[\u00e5\u00e4\u00e6\u00e7\u00e8\u00e9][\u0080-\u00bf])"
)

PRIVATE_FILENAMES = {
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
    ".env.test",
    ".netrc",
    ".npmrc",
    ".pypirc",
    "credentials",
    "credentials.json",
    "firebase-adminsdk.json",
    "google-credentials.json",
    "id_dsa",
    "id_ecdsa",
    "id_ed25519",
    "id_rsa",
    "known_hosts",
    "secrets.json",
    "service-account.json",
}

PRIVATE_SUFFIXES = {
    ".key",
    ".kdbx",
    ".ovpn",
    ".p12",
    ".pem",
    ".pfx",
}

TEMP_ARTIFACT_NAMES = {
    ".ds_store",
    "desktop.ini",
    "thumbs.db",
}

TEMP_ARTIFACT_PATTERNS = (
    "*.bak",
    "*.log",
    "*.old",
    "*.orig",
    "*.tmp",
    "*.temp",
    "~$*",
    "*~",
)

SECRET_RE = re.compile(
    r"""(?ix)
    \b(
        api[_-]?key|
        access[_-]?token|
        auth[_-]?token|
        bearer[_-]?token|
        client[_-]?secret|
        password|
        passwd|
        private[_-]?key|
        secret(?:[_-]?key)?|
        token
    )\b
    \s*[:=]\s*
    ["']?[A-Za-z0-9_./+=:-]{12,}
    """
)

KNOWN_SECRET_RE = re.compile(
    r"\b(AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9_]{20,}|xox[baprs]-[A-Za-z0-9-]{20,})\b"
)

PRIVATE_KEY_BLOCK_RE = re.compile(
    r"-----BEGIN (?:RSA |DSA |EC |OPENSSH |)PRIVATE KEY-----"
)

LOCAL_ABSOLUTE_PATH_RE = re.compile(
    r"""(?ix)
    (
        file:///[a-z]:/[^"' <>)]+|
        [a-z]:[\\/][^"' <>)]+|
        /users/[^"' <>)]+|
        /home/[^"' <>)]+|
        /mnt/[a-z]/[^"' <>)]+
    )
    """
)

CSS_URL_RE = re.compile(r"url\(\s*([\"']?)([^\"')]+)\1\s*\)", re.IGNORECASE)

ROOT_ABSOLUTE_LOCAL_PREFIXES = (
    "assets",
    "asset",
    "posts",
    "post",
    "articles",
    "article",
    "blog",
    "notes",
    "images",
    "image",
    "img",
    "data",
    "css",
    "js",
    "fonts",
    "font",
    "tags",
    "tag",
    "category",
    "categories",
    "archive",
    "archives",
    "projects",
    "project",
    "about",
    "links",
    "rss.xml",
    "feed.xml",
    "atom.xml",
    "sitemap.xml",
    "favicon.ico",
)

ROOT_ABSOLUTE_STRING_RE = re.compile(
    r"""(?P<quote>["'`])/(?:"""
    + "|".join(re.escape(prefix) for prefix in ROOT_ABSOLUTE_LOCAL_PREFIXES)
    + r""")(?:/|[.#?]|["'`]|\b)[^"'`\s<>)\\]*(?P=quote)""",
    re.IGNORECASE,
)


@dataclass
class Issue:
    path: str
    message: str


@dataclass
class Report:
    root: str
    pages: list[str] = field(default_factory=list)
    page_types: dict[str, list[str]] = field(default_factory=dict)
    refs_checked: int = 0
    errors: list[Issue] = field(default_factory=list)
    warnings: list[Issue] = field(default_factory=list)

    def add_error(self, path: Path | str, message: str) -> None:
        self.errors.append(Issue(str(path), message))

    def add_warning(self, path: Path | str, message: str) -> None:
        self.warnings.append(Issue(str(path), message))


class LinkParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.refs: list[tuple[str, str, int]] = []
        self.has_charset = False
        self.has_article = False
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attrs_dict = {k.lower(): v for k, v in attrs if k}
        line = self.getpos()[0]

        if tag == "article":
            self.has_article = True

        if tag == "title":
            self._in_title = True

        if tag == "meta":
            charset = attrs_dict.get("charset")
            content = attrs_dict.get("content")
            if charset and charset.lower().replace("-", "") == "utf8":
                self.has_charset = True
            if content and "charset=utf-8" in content.lower():
                self.has_charset = True

        for attr in ("href", "src", "poster", "action", "data-src"):
            value = attrs_dict.get(attr)
            if value:
                self.refs.append((attr, value.strip(), line))

        srcset = attrs_dict.get("srcset")
        if srcset:
            for part in srcset.split(","):
                candidate = part.strip().split()
                if candidate:
                    self.refs.append(("srcset", candidate[0], line))

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Audit a static site output folder.")
    parser.add_argument("site_root", help="Path to static site root, such as site/, dist/, out/, or public/.")
    parser.add_argument("--forbid", action="append", default=[], help="String that must not appear in source files.")
    parser.add_argument(
        "--allow-root-absolute",
        action="store_true",
        help="Allow site-local references like /assets/style.css. By default these are errors because they break file:// and subpath deployments.",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of text.")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on warnings as well as errors.")
    parser.add_argument("--max-samples", type=int, default=20, help="Maximum issue samples per category in text output.")
    return parser.parse_args()


def iter_files(root: Path) -> Iterable[Path]:
    for path in root.rglob("*"):
        if path.is_dir():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def rel(path: Path, root: Path) -> str:
    return path.relative_to(root).as_posix()


def read_utf8(path: Path) -> tuple[str | None, str | None]:
    try:
        return path.read_text(encoding="utf-8-sig"), None
    except UnicodeDecodeError as exc:
        return None, f"not valid UTF-8: {exc}"
    except OSError as exc:
        return None, f"cannot read file: {exc}"


def is_text_file(path: Path) -> bool:
    return path.suffix.lower() in TEXT_EXTS


def is_private_publish_file(path: Path) -> bool:
    name = path.name.lower()
    return name in PRIVATE_FILENAMES or path.suffix.lower() in PRIVATE_SUFFIXES


def is_temp_publish_artifact(path: Path) -> bool:
    name = path.name.lower()
    if name in TEMP_ARTIFACT_NAMES:
        return True
    return any(fnmatch(name, pattern) for pattern in TEMP_ARTIFACT_PATTERNS)


def should_scan_placeholders(path: Path, root: Path) -> bool:
    rel_parts = {part.lower() for part in path.relative_to(root).parts}
    if rel_parts & VENDOR_DIRS:
        return False
    if ".min." in path.name.lower():
        return False
    return path.suffix.lower() in {".html", ".htm", ".js", ".json"}


def should_scan_privacy_text(path: Path, root: Path) -> bool:
    rel_parts = {part.lower() for part in path.relative_to(root).parts}
    if rel_parts & VENDOR_DIRS:
        return False
    if ".min." in path.name.lower():
        return False
    return is_text_file(path)


def is_external_ref(value: str) -> bool:
    if not value or value.startswith("#") or value.startswith("//"):
        return True
    split = urlsplit(value)
    return bool(split.scheme and split.scheme.lower() in SKIP_SCHEMES)


def is_root_absolute_local_ref(value: str) -> bool:
    if not value.startswith("/") or value.startswith("//"):
        return False
    split = urlsplit(value)
    if split.scheme or split.netloc:
        return False
    return True


def resolve_local_ref(root: Path, source: Path, value: str) -> tuple[Path | None, str | None]:
    if is_external_ref(value):
        return None, None

    split = urlsplit(value)
    if split.scheme and split.scheme.lower() not in {"", "file"}:
        return None, None

    raw_path = unquote(split.path)
    if not raw_path:
        return None, None

    if raw_path.startswith("/"):
        target = root / raw_path.lstrip("/")
    else:
        target = source.parent / raw_path

    target = target.resolve()
    root_resolved = root.resolve()
    try:
        target.relative_to(root_resolved)
    except ValueError:
        return target, "reference escapes site root"

    return target, None


def ref_exists(target: Path) -> bool:
    candidates = [target]
    if target.suffix == "":
        candidates.append(target.with_suffix(".html"))
        candidates.append(target / "index.html")
    if str(target).endswith(("/", "\\")):
        candidates.append(target / "index.html")
    if target.is_dir():
        candidates.append(target / "index.html")
    return any(candidate.exists() for candidate in candidates)


def iter_css_urls(text: str) -> Iterable[tuple[str, int]]:
    for match in CSS_URL_RE.finditer(text):
        value = match.group(2).strip()
        if not value:
            continue
        line = text.count("\n", 0, match.start()) + 1
        yield value, line


def iter_root_absolute_strings(text: str) -> Iterable[tuple[str, int]]:
    for match in ROOT_ABSOLUTE_STRING_RE.finditer(text):
        value = match.group(0)[1:-1]
        line = text.count("\n", 0, match.start()) + 1
        yield value, line


def classify_page(path: Path, root: Path, text: str, parser: LinkParser) -> set[str]:
    name = rel(path, root).lower()
    tokens = set(re.split(r"[^a-z0-9]+", name))
    is_index_like = name in {"index.html", "index.htm"} or name.endswith("/index.html") or name.endswith("/index.htm")
    is_detail_path = name.startswith(("post/", "posts/", "article/", "articles/")) and not is_index_like
    types: set[str] = set()

    if name in {"index.html", "index.htm"}:
        types.add("home")
    if tokens & {"about", "profile", "resume", "cv"}:
        types.add("about/profile")
    if (tokens & {"blog", "archive", "category", "tag", "tags", "notes"}) and not is_detail_path:
        types.add("list/archive")
    if (tokens & {"post", "posts", "article", "articles"}) or is_detail_path:
        types.add("article/detail")
    if tokens & {"project", "projects", "portfolio", "work", "works", "publication", "publications"}:
        types.add("projects/work")
    if tokens & {"link", "links", "friends", "resources", "uses", "now", "garden"}:
        types.add("links/special")
    if tokens & {"theme", "settings", "search", "preview"}:
        types.add("interactive/special")

    body = text.lower()
    if ("class=\"post-list" in body or "class='post-list" in body) and not (
        tokens & {"post", "posts", "article", "articles"}
    ):
        types.add("list/archive")
    if ("class=\"post-detail" in body or "class='post-detail" in body) and name not in {"index.html", "index.htm"}:
        types.add("article/detail")

    return types


def first_line_match(text: str, pattern: re.Pattern[str]) -> tuple[int, str] | None:
    for index, line in enumerate(text.splitlines(), start=1):
        match = pattern.search(line)
        if match:
            return index, match.group(0)
    return None


def audit(root: Path, forbidden: list[str], allow_root_absolute: bool = False) -> Report:
    root = root.resolve()
    report = Report(root=str(root))
    html_texts: dict[Path, str] = {}

    if not root.exists() or not root.is_dir():
        report.add_error(root, "site root does not exist or is not a directory")
        return report

    for path in iter_files(root):
        path_rel = rel(path, root)

        if is_private_publish_file(path):
            report.add_error(path_rel, "privacy-sensitive file should not be inside the deployable static site root")

        if is_temp_publish_artifact(path):
            report.add_warning(path_rel, "temporary, log, backup, or OS artifact should not be published")

        if not is_text_file(path):
            continue

        text, error = read_utf8(path)
        if error:
            report.add_error(path_rel, error)
            continue
        assert text is not None

        mojibake = first_line_match(text, MOJIBAKE_RE)
        if mojibake:
            line, sample = mojibake
            report.add_warning(path_rel, f"suspicious mojibake near line {line}: {sample!r}")

        if should_scan_placeholders(path, root):
            placeholder = first_line_match(text, PLACEHOLDER_RE)
            if placeholder:
                line, sample = placeholder
                report.add_warning(path_rel, f"placeholder-like text near line {line}: {sample!r}")

        for forbidden_text in forbidden:
            if forbidden_text and forbidden_text in text:
                report.add_warning(path_rel, f"forbidden string remains: {forbidden_text!r}")

        if should_scan_privacy_text(path, root):
            private_key = first_line_match(text, PRIVATE_KEY_BLOCK_RE)
            if private_key:
                line, sample = private_key
                report.add_error(path_rel, f"private key block near line {line}: {sample!r}")

            known_secret = first_line_match(text, KNOWN_SECRET_RE)
            if known_secret:
                line, sample = known_secret
                report.add_error(path_rel, f"known secret/token pattern near line {line}: {sample!r}")

            secret = first_line_match(text, SECRET_RE)
            if secret:
                line, sample = secret
                report.add_error(path_rel, f"secret-like assignment near line {line}: {sample!r}")

            local_path = first_line_match(text, LOCAL_ABSOLUTE_PATH_RE)
            if local_path:
                line, sample = local_path
                report.add_error(path_rel, f"local absolute filesystem path near line {line}: {sample!r}")

        if path.suffix.lower() in {".html", ".htm", ".js", ".mjs", ".cjs", ".json"} and not allow_root_absolute:
            for value, line in iter_root_absolute_strings(text):
                report.add_error(
                    path_rel,
                    f"root-absolute site-local string near line {line}: {value!r}; use a page-relative path for direct-open and subpath compatibility",
                )

        if path.suffix.lower() == ".css":
            for value, line in iter_css_urls(text):
                target, error = resolve_local_ref(root, path, value)
                if target is None and error is None:
                    continue
                report.refs_checked += 1
                if is_root_absolute_local_ref(value) and not allow_root_absolute:
                    report.add_error(
                        path_rel,
                        f"CSS url() on line {line}: root-absolute local reference breaks file:// and subpath deployments: {value}",
                    )
                if error:
                    report.add_error(path_rel, f"CSS url() on line {line}: {error}: {value}")
                    continue
                assert target is not None
                if not ref_exists(target):
                    report.add_error(path_rel, f"CSS url() on line {line}: missing local reference: {value}")

        if path.suffix.lower() in {".html", ".htm"}:
            html_texts[path] = text

    if not html_texts:
        report.add_error(root, "no HTML files found")
        return report

    if not (root / "EDITING.md").exists():
        report.add_warning("EDITING.md", "missing editing guide")

    for path, text in html_texts.items():
        path_rel = rel(path, root)
        report.pages.append(path_rel)
        parser = LinkParser()
        try:
            parser.feed(text)
        except Exception as exc:  # HTMLParser is forgiving, but keep failures visible.
            report.add_warning(path_rel, f"HTML parser warning: {exc}")

        if not parser.has_charset:
            report.add_warning(path_rel, "missing <meta charset=\"utf-8\">")

        for page_type in classify_page(path, root, text, parser):
            report.page_types.setdefault(page_type, []).append(path_rel)

        for attr, value, line in parser.refs:
            target, error = resolve_local_ref(root, path, value)
            if target is None and error is None:
                continue
            report.refs_checked += 1
            if is_root_absolute_local_ref(value) and not allow_root_absolute:
                report.add_error(
                    path_rel,
                    f"{attr} on line {line}: root-absolute local reference breaks file:// and subpath deployments: {value}",
                )
            if error:
                report.add_error(path_rel, f"{attr} on line {line}: {error}: {value}")
                continue
            assert target is not None
            if not ref_exists(target):
                report.add_error(path_rel, f"{attr} on line {line}: missing local reference: {value}")

    report.pages.sort()
    for pages in report.page_types.values():
        pages.sort()
    return report


def issue_to_dict(issue: Issue) -> dict[str, str]:
    return {"path": issue.path, "message": issue.message}


def emit_json(report: Report) -> None:
    print(
        json.dumps(
            {
                "root": report.root,
                "pages": report.pages,
                "page_types": report.page_types,
                "refs_checked": report.refs_checked,
                "errors": [issue_to_dict(issue) for issue in report.errors],
                "warnings": [issue_to_dict(issue) for issue in report.warnings],
            },
            indent=2,
            ensure_ascii=False,
        )
    )


def emit_text(report: Report, max_samples: int) -> None:
    print(f"Static site root: {report.root}")
    print(f"HTML pages: {len(report.pages)}")
    print(f"Local references checked: {report.refs_checked}")
    print()

    if report.page_types:
        print("Inferred page types:")
        for page_type, pages in sorted(report.page_types.items()):
            print(f"  - {page_type}: {', '.join(pages[:5])}")
        print()

    def emit_issues(title: str, issues: list[Issue]) -> None:
        print(f"{title}: {len(issues)}")
        for issue in issues[:max_samples]:
            print(f"  - {issue.path}: {issue.message}")
        if len(issues) > max_samples:
            print(f"  ... {len(issues) - max_samples} more")
        print()

    emit_issues("Errors", report.errors)
    emit_issues("Warnings", report.warnings)

    if not report.errors:
        print("Result: no blocking file-audit errors found.")
    else:
        print("Result: blocking file-audit errors found.")


def main() -> int:
    args = parse_args()
    report = audit(Path(args.site_root), args.forbid, args.allow_root_absolute)

    if args.json:
        emit_json(report)
    else:
        emit_text(report, args.max_samples)

    if report.errors or (args.strict and report.warnings):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
