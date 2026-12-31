#!/usr/bin/env python3
"""Build a Your Compass Guide email for Resend from a JSON spec.

Usage: python3 newsletter/resend/build.py spec.json out.html

Spec:
{
  "title": "internal title",
  "preview_text": "under 90 characters",
  "issue_line": "Issue 10 · December 2026"   (omit or null for valuation emails),
  "masthead": "New on the market"            (optional; default "Your Compass Guide"),
  "strapline": "Just listed with ..."        (optional; default is the newsletter strapline),
  "blocks": [
    {"type": "eyebrow_heading", "eyebrow": "In this issue", "heading": "...", "align": "left|center"},
    {"type": "text", "paras": ["plain text, may contain <a>, <strong>, <em>", "..."], "align": "left|center"},
    {"type": "button", "text": "Book your free valuation", "url": "https://duncanure.co.uk/valuation"},
    {"type": "image", "src": "https://...", "alt": "...", "link": "https://...", "width": 520, "height": 347},
    {"type": "author"},            Duncan headshot card
    {"type": "signoff", "name": "Duncan"},
    {"type": "divider"}
  ]
}
Blocks are grouped into padded sections; a divider closes one section and starts the next.
"""
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
SANS = "'Source Sans 3','Helvetica Neue',Helvetica,Arial,sans-serif"
SERIF = "Lora,Georgia,'Times New Roman',serif"
NAVY, GOLD, OFF = "#363c52", "#e0b940", "#f2f3f0"
P = (f"font-family:{SANS};font-size:16px;line-height:1.75;color:{NAVY};"
     "margin-top:0;margin-right:0;margin-bottom:16px;margin-left:0;")


def para(t, align="left"):
    return f'<p style="{P}text-align:{align};">{t}</p>'


def block(b):
    t = b["type"]
    al = b.get("align", "left")
    if t == "text":
        return "".join(para(x, al) for x in b["paras"])
    if t == "eyebrow_heading":
        out = ""
        if b.get("eyebrow"):
            out += (f'<p style="font-family:{SANS};font-size:11px;font-weight:600;color:#8a8e9c;'
                    f'text-transform:uppercase;letter-spacing:2px;line-height:1.5;margin-top:0;margin-right:0;'
                    f'margin-bottom:16px;margin-left:0;text-align:{al};">{b["eyebrow"]}</p>')
        out += (f'<h2 style="font-family:{SERIF};font-size:26px;font-weight:700;color:{NAVY};line-height:1.35;'
                f'margin-top:0;margin-right:0;margin-bottom:24px;margin-left:0;text-align:{al};">{b["heading"]}</h2>')
        return out
    if t == "button":
        return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center" '
                'style="margin-top:16px;margin-right:auto;margin-bottom:24px;margin-left:auto;border-collapse:collapse;">'
                f'<tr><td align="center" bgcolor="{NAVY}" style="background-color:{NAVY};border-radius:2px;">'
                f'<a href="{html.escape(b["url"], quote=True)}" target="_blank" style="display:inline-block;'
                f'background-color:{NAVY};color:{OFF};font-family:{SERIF};font-size:15px;line-height:1.2;'
                'font-weight:400;text-decoration:none;padding-top:16px;padding-right:36px;padding-bottom:16px;'
                f'padding-left:36px;border-radius:2px;border:2px solid {NAVY};">{b["text"]}</a></td></tr></table>')
    if t == "image":
        w, h = b.get("width", 520), b.get("height")
        hs = f' height="{h}"' if h else ""
        img = (f'<img src="{b["src"]}" alt="{html.escape(b["alt"], quote=True)}" width="{w}"{hs} border="0" '
               f'style="display:block;width:100%;max-width:{w}px;height:auto;border:0;margin-bottom:24px;">')
        return f'<a href="{b["link"]}" target="_blank">{img}</a>' if b.get("link") else img
    if t == "author":
        return ('<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;'
                'margin-top:8px;margin-right:0;margin-bottom:24px;margin-left:0;"><tr>'
                '<td valign="middle" style="padding-top:0;padding-right:18px;padding-bottom:0;padding-left:0;">'
                '<img src="https://duncanure.co.uk/images/email/duncan-headshot-144.jpg" alt="Duncan Ure, Compass Estates" '
                'width="72" height="72" border="0" style="display:block;width:72px;height:72px;border-radius:50%;border:0;"></td>'
                f'<td valign="middle"><p style="font-family:{SERIF};font-size:15px;font-weight:700;color:{NAVY};line-height:1.3;'
                'margin-top:0;margin-right:0;margin-bottom:4px;margin-left:0;">Duncan Ure</p>'
                f'<p style="font-family:{SANS};font-size:13px;color:#6b7080;line-height:1.5;margin-top:0;margin-right:0;'
                'margin-bottom:0;margin-left:0;">Director, Compass Estates<br>Dumfries &amp; Galloway</p></td></tr></table>')
    if t == "signoff":
        return para(b.get("name", "Duncan"))
    raise ValueError(f"unknown block type {t}")


def build(spec):
    sections, cur = [], []
    for b in spec["blocks"]:
        if b["type"] == "divider":
            sections.append(cur)
            cur = []
        else:
            cur.append(block(b))
    sections.append(cur)
    rows = []
    div = (f'<tr><td style="padding-top:0;padding-right:40px;padding-bottom:0;padding-left:40px;">'
           '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
           f'<td style="border-top:2px solid {GOLD};font-size:0;line-height:0;">&nbsp;</td></tr></table></td></tr>')
    for i, s in enumerate(x for x in sections if x):
        if i:
            rows.append(div)
        rows.append('<tr><td style="padding-top:48px;padding-right:40px;padding-bottom:32px;padding-left:40px;">'
                    + "\n".join(s) + "</td></tr>")
    issue = spec.get("issue_line")
    issue_html = (f'<p style="font-family:{SANS};font-size:13px;color:{GOLD};line-height:1.5;margin-top:0;margin-right:0;'
                  f'margin-bottom:28px;margin-left:0;text-align:center;letter-spacing:1px;">{issue}</p>') if issue else \
        '<div style="height:14px;line-height:14px;font-size:0;">&nbsp;</div>'
    out = (HERE / "base.html").read_text(encoding="utf-8")
    out = out.replace("{{TITLE}}", html.escape(spec.get("title", "Your Compass Guide")))
    out = out.replace("{{MASTHEAD}}", html.escape(spec.get("masthead") or "Your Compass Guide"))
    out = out.replace("{{STRAPLINE}}", html.escape(
        spec.get("strapline") or "Property insight from Duncan Ure, Compass Estates"))
    out = out.replace("{{PREVIEW_TEXT}}", html.escape(spec.get("preview_text", "")))
    out = out.replace("{{ISSUE_LINE}}", issue_html).replace("{{CONTENT}}", "\n".join(rows))
    leftover = [m for m in re.findall(r"\{\{[^}]*\}\}", out) if "RESEND_UNSUBSCRIBE_URL" not in m]
    if leftover:
        raise SystemExit(f"placeholder left: {leftover}")
    if "{{{RESEND_UNSUBSCRIBE_URL}}}" not in out:
        raise SystemExit("unsubscribe link missing")
    if re.search("[–—]", re.sub(r"<[^>]+>", "", out)):
        raise SystemExit("em or en dash found")
    return out


if __name__ == "__main__":
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    Path(sys.argv[2]).write_text(build(spec), encoding="utf-8")
    print("ok", sys.argv[2])
