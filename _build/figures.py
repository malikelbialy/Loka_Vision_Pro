"""Drawn illustrations of the screens a guide reader will meet: Android settings, Windows Explorer,
PowerShell, Sideloadly and iPhone alerts. They are simplified drawings, not screenshots, and they
keep the English labels the reader sees on an English phone; the Arabic pages say so in the caption."""

from html import escape


def figure(inner, caption):
    return f'<figure class="shot" dir="ltr">{inner}<figcaption dir="auto">{caption}</figcaption></figure>'


def phone(title, rows, crumb="", toast="", extra=""):
    """rows: (label, sub, kind) with kind in "", "hl", "switch", "switch-on", "hl-switch-on", "tap"."""
    out = []
    for i, (label, sub, kind) in enumerate(rows):
        cls = "row" + (" hl" if "hl" in kind or kind == "tap" else "") + (" last" if i == len(rows) - 1 else "")
        right = ""
        if "switch" in kind:
            right = f'<span class="switch{" on" if "on" in kind else ""}"></span>'
        if kind == "tap":
            right = '<span class="tap"></span>'
        sub_html = f"<small>{escape(sub)}</small>" if sub else ""
        out.append(f'<div class="{cls}"><span>{escape(label)}{sub_html}</span>{right}</div>')
    crumb_html = f'<div class="crumb">{escape(crumb)}</div>' if crumb else ""
    toast_html = f'<div class="toast">{escape(toast)}</div>' if toast else ""
    return (f'<div class="phone"><div class="scr"><div class="bar"><span>9:41</span><span>5G ▮▮▮</span></div>'
            f'{crumb_html}<div class="title">{escape(title)}</div>{"".join(out)}{extra}{toast_html}</div></div>')


def phone_alert(title, text, buttons, check=None, go=1):
    chk = f'<div class="check"><i></i>{escape(check)}</div>' if check else ""
    btns = "".join(f'<span{" class=\"go\"" if i == go else ""}>{escape(b)}</span>' for i, b in enumerate(buttons))
    return (f'<div class="phone"><div class="scr"><div class="bar"><span>9:41</span><span>5G ▮▮▮</span></div>'
            f'<div class="dim"><div class="alert"><b>{escape(title)}</b>{escape(text)}{chk}'
            f'<div class="btns">{btns}</div></div></div></div></div>')


def explorer(path, files, hl=None, addr_hl=False, addr_text=None, menu=None):
    """files: (name, note, colour) — colour "dir", "zip", "apk", "txt"."""
    colours = {"dir": "#e8b84a", "zip": "#c9a227", "apk": "#3eb59f", "txt": "#9aa3ad", "exe": "#4d8ff7"}
    rows = "".join(
        f'<div class="file{" hl" if name == hl else ""}"><i style="--c:{colours[kind]}"></i>{escape(name)}'
        f'<small>{escape(note)}</small></div>' for name, note, kind in files)
    menu_html = ""
    if menu:
        menu_html = '<div class="menu">' + "".join(
            f'<div{" class=\"hl\"" if m.startswith("*") else ""}>{escape(m.lstrip("*"))}</div>' for m in menu) + "</div>"
    shown = addr_text if addr_text is not None else path
    return (f'<div class="win"><div class="top">File Explorer<span class="dots">— ▢ ✕</span></div>'
            f'<div class="addr{" hl" if addr_hl else ""}">{escape(shown)}</div><div class="files">{rows}</div>{menu_html}</div>')


def terminal(lines, title="Windows PowerShell"):
    """lines: (kind, text) — kind "p" prompt+command, "ok", "bad" or "" for plain output."""
    out = []
    for kind, text in lines:
        if kind == "p":
            out.append(f'<span class="p">PS C:\\…\\platform-tools&gt;</span> {escape(text)}')
        elif kind:
            out.append(f'<span class="{kind}">{escape(text)}</span>')
        else:
            out.append(escape(text))
    return f'<div class="term"><div class="top">{escape(title)}</div><pre>{chr(10).join(out)}</pre></div>'


def sideloadly(state="ready"):
    log = ('<span class="ok">Done.</span>' if state == "done" else "Ready")
    return ('<div class="side"><div class="top">Sideloadly</div><div class="grid">'
            '<div class="drop">IPA<br>Loka_Vision_Pro-iOS.ipa</div><div>'
            '<label>iDevice</label><div class="field">iPhone · iOS 18</div>'
            '<label>Apple account</label><div class="field">you@icloud.com</div>'
            '<span class="start">Start</span></div></div>'
            f'<div class="log">{"Signing… Installing… " if state == "done" else ""}{log}</div></div>')
