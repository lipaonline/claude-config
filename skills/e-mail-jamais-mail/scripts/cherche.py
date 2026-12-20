#!/usr/bin/env python3
"""Lists, in a site's sources, the words to write « e-mail »: mail, mails, email, Email, E-Mail, courriel, mél.

Usage: python3 cherche.py [dossier-ou-fichier ...]   (default: the current folder)
Prints path:line:column, the word and the line; exits 1 when something is found, 0 otherwise.

It lists candidates, it does not fix: code (a variable `email`, type="email", a "email" key) is skipped when it
looks like code, but a hit can still be an identifier, an address or text in another language. Decide each one.
"""
import os
import re
import sys

EXTENSIONS = {
    ".astro", ".html", ".htm", ".md", ".mdx", ".txt", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".vue", ".svelte",
    ".json", ".yml", ".yaml", ".njk", ".liquid", ".hbs", ".php", ".py", ".po", ".xml", ".svg", ".csv",
}
SKIPPED_DIRS = {
    "node_modules", ".git", "dist", "build", ".astro", ".next", ".nuxt", ".svelte-kit", ".output", ".vercel",
    "_generated", "vendor", "coverage", ".turbo", ".cache", "__pycache__",
}

# The word alone: not inside Gmail, mailto, mailer, e-mail, nom@mail.fr, /mail/, .mail, $email, #email…
WORD = re.compile(
    r"(?<![\w@./:#$\-'’])"
    r"(?P<word>[Mm]ails?|MAILS?|[Ee]mails?|EMAILS?|[Ee]-Mails?|E-MAILS?|[Cc]ourriels?|[Mm]él)"
    r"(?![\w@\-])"
)


def looks_like_code(line: str, start: int, end: int) -> bool:
    before, after = line[:start], line[end:]
    # email: (a key or a type: French text puts a space before « : ») / email = / email( / email.trim / email?.x
    if re.match(r"(\??:|\s*[=(\[]|\.\w|_|\?\.|!\.|\s*=>)", after):
        return True
    # "email" / 'email' / `email` as a whole string: a key, a field name, type="email"
    if before[-1:] in "\"'`" and after[:1] == before[-1:]:
        return True
    # const email, let email, function email, interface email, ${email}
    if re.search(r"(\b(const|let|var|function|type|interface|class|return|typeof|import|export|from|as)\s+|\$\{)$", before):
        return True
    # {email}, { name, email }, (email) =>: between brackets or commas, closed right after
    if re.search(r"[{(,]\s*$", before) and re.match(r"\s*[,})\]]", after):
        return True
    # attribute names: name=email, autocomplete=email, data-email
    if re.search(r"(name|id|for|autocomplete|type|inputmode|class)=[\"']?$", before):
        return True
    return False


CODE_EXTENSIONS = {".ts", ".tsx", ".js", ".jsx", ".mjs", ".py", ".php"}
COMMENT = re.compile(r"^\s*(//|/\*|\*|#(?!\w))")


def scan(path: str):
    in_code = os.path.splitext(path)[1].lower() in CODE_EXTENSIONS
    try:
        with open(path, encoding="utf-8") as handle:
            lines = handle.read().splitlines()
    except (UnicodeDecodeError, OSError):
        return
    for number, line in enumerate(lines, 1):
        if in_code and COMMENT.match(line):
            continue
        for match in WORD.finditer(line):
            if looks_like_code(line, match.start(), match.end()):
                continue
            yield number, match.start() + 1, match.group("word"), line.strip()


def files(root: str):
    if os.path.isfile(root):
        yield root
        return
    for folder, dirs, names in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIPPED_DIRS and not d.startswith("."))
        for name in sorted(names):
            if os.path.splitext(name)[1].lower() in EXTENSIONS:
                yield os.path.join(folder, name)


def main() -> int:
    roots = sys.argv[1:] or ["."]
    found = 0
    for root in roots:
        for path in files(root):
            for number, column, word, text in scan(path):
                found += 1
                excerpt = text if len(text) <= 140 else text[:137] + "…"
                print(f"{path}:{number}:{column}  « {word} »  {excerpt}")
    print(f"{found} occurrence(s) à examiner." if found else "Aucun « mail » trouvé.", file=sys.stderr)
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
