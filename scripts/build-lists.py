#!/usr/bin/env python3
"""Build the filter formats in lists/ from domains.txt.

domains.txt is the only file anyone edits. This script checks it and writes the same
domains for DNS blockers (Pi-hole, AdGuard Home, uBlock Origin) and mail filters
(Sieve, rspamd, SpamAssassin, Gmail). The output has no timestamp, so the files change
only when the list does.

Usage:
  python3 scripts/build-lists.py           check domains.txt and write lists/
  python3 scripts/build-lists.py --check   check only, write nothing
"""

import re
import sys
from pathlib import Path
from xml.sax.saxutils import quoteattr

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "domains.txt"
OUT = ROOT / "lists"
REPO_URL = "https://github.com/glitch-in-the-box/pay-to-be-featured-publishers"

DOMAIN_RE = re.compile(r"^(?=.{4,253}$)([a-z0-9]([a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")


def read_domains():
    domains, errors, seen = [], [], {}
    for n, raw in enumerate(SOURCE.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if raw != line:
            errors.append(f"line {n}: leading or trailing spaces")
        if not DOMAIN_RE.match(line):
            errors.append(f"line {n}: not a bare lowercase domain: {line!r}")
            continue
        if line in seen:
            errors.append(f"line {n}: duplicate of line {seen[line]}: {line}")
            continue
        seen[line] = n
        domains.append(line)
    # A listed domain already covers its subdomains, so listing both is redundant.
    for d in domains:
        for parent in domains:
            if d != parent and d.endswith("." + parent):
                errors.append(f"{d} is already covered by {parent}")
    if not domains:
        errors.append("no domains found")
    return sorted(domains), errors


def header(comment, name, use, count):
    lines = [
        f"Pay-to-be-featured publishers: {name}",
        f"For: {use}",
        f"Source: {REPO_URL} (generated from domains.txt, do not edit)",
        f"Domains: {count}. Each entry covers its subdomains.",
    ]
    return "".join(f"{comment} {l}\n" for l in lines) + "\n"


def build(domains):
    n = len(domains)
    files = {}

    files["domains.txt"] = header("#", "plain domain list", "Pi-hole, AdGuard Home, any tool that reads one domain per line", n) + "".join(
        f"{d}\n" for d in domains
    )

    files["hosts.txt"] = header("#", "hosts format", "Pi-hole, AdGuard Home, /etc/hosts", n) + "".join(
        f"0.0.0.0 {d}\n" for d in domains
    )

    files["adblock.txt"] = (
        "[Adblock Plus 2.0]\n"
        + header("!", "adblock syntax", "uBlock Origin, AdGuard, AdGuard Home, Pi-hole v6", n).replace("\n\n", "\n")
        + "! Title: Pay-to-be-featured publishers\n"
        + f"! Homepage: {REPO_URL}\n\n"
        + "".join(f"||{d}^\n" for d in domains)
    )

    files["rspamd-map.txt"] = header("#", "rspamd multimap", "rspamd, with filter = \"email:domain:tld\"", n) + "".join(
        f"{d}\n" for d in domains
    )

    sa = header("#", "SpamAssassin", "SpamAssassin local.cf or a file it includes", n)
    for d in domains:
        sa += f"blacklist_from *@{d}\nblacklist_from *@*.{d}\n"
    files["spamassassin.cf"] = sa

    patterns = []
    for d in domains:
        patterns += [f'"{d}"', f'"*.{d}"']
    joined = ",\n        ".join(patterns)
    files["filter.sieve"] = (
        header("#", "Sieve", "Stalwart, Dovecot (Pigeonhole), Fastmail and other Sieve servers", n)
        + "# Marks the message read and files it in Archive. Change the folder name if yours differs.\n\n"
        + 'require ["fileinto", "imap4flags"];\n\n'
        + 'if address :domain :matches "from" [\n        '
        + joined
        + '\n    ] {\n    addflag "\\\\Seen";\n    fileinto "Archive";\n    stop;\n}\n'
    )

    # Gmail matches from:example.com on subdomains too. One filter per domain keeps
    # each criterion short and lets people delete single entries after import.
    entries = ""
    for d in domains:
        entries += (
            "  <entry>\n"
            "    <category term='filter'></category>\n"
            "    <title>Mail Filter</title>\n"
            "    <content></content>\n"
            f"    <apps:property name='from' value={quoteattr(d)}/>\n"
            "    <apps:property name='shouldArchive' value='true'/>\n"
            "    <apps:property name='shouldMarkAsRead' value='true'/>\n"
            "  </entry>\n"
        )
    files["gmail-filters.xml"] = (
        "<?xml version='1.0' encoding='UTF-8'?>\n"
        f"<!-- Pay-to-be-featured publishers: Gmail filters ({n} domains). "
        "Import in Gmail: Settings, Filters and Blocked Addresses, Import filters. "
        f"Source: {REPO_URL} (generated from domains.txt, do not edit) -->\n"
        "<feed xmlns='http://www.w3.org/2005/Atom' xmlns:apps='http://schemas.google.com/apps/2006'>\n"
        "  <title>Mail Filters</title>\n"
        + entries
        + "</feed>\n"
    )

    return files


def main():
    check_only = "--check" in sys.argv[1:]
    domains, errors = read_domains()
    if errors:
        for e in errors:
            print(f"domains.txt: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"domains.txt: {len(domains)} domains, all valid")
    if check_only:
        return
    OUT.mkdir(exist_ok=True)
    for name, content in build(domains).items():
        (OUT / name).write_text(content, encoding="utf-8")
        print(f"wrote lists/{name}")


if __name__ == "__main__":
    main()
