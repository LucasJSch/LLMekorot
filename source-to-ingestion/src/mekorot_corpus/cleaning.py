from __future__ import annotations

import html
from html.parser import HTMLParser


BLOCK_TAGS = {"br", "div", "p"}
KNOWN_TAGS = BLOCK_TAGS | {"b", "big", "em", "i", "small", "span", "strong", "sup"}
IGNORED_CLASSES = {"footnote", "footnote-marker", "footnote-reference", "refLink"}


class SourceHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.unknown_tags: set[str] = set()
        self.ignore_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        classes = set(dict(attrs).get("class", "").split())
        if tag not in KNOWN_TAGS:
            self.unknown_tags.add(tag)
        if self.ignore_depth or classes & IGNORED_CLASSES:
            self.ignore_depth += 1
            return
        if tag in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.handle_starttag(tag, attrs)
        if self.ignore_depth:
            self.ignore_depth -= 1

    def handle_endtag(self, tag: str) -> None:
        if self.ignore_depth:
            self.ignore_depth -= 1
            return
        if tag.lower() in BLOCK_TAGS:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if not self.ignore_depth:
            self.parts.append(data)


def clean_text(raw: str) -> tuple[str, list[str]]:
    parser = SourceHTMLParser()
    parser.feed(raw)
    parser.close()
    text = html.unescape("".join(parser.parts)).replace("\r\n", "\n").replace("\r", "\n")
    lines = [" ".join(line.split()) for line in text.split("\n")]
    cleaned = "\n".join(line for line in lines if line).strip()
    return cleaned, sorted(parser.unknown_tags)

