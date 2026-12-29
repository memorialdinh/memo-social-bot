"""Shared helpers: config, queue files, time, HTTP."""
from __future__ import annotations

import hashlib
import json
import os
import time
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
import yaml

ROOT = Path(__file__).resolve().parent.parent
QUEUE = ROOT / "queue"
DATA = ROOT / "data"
DOCS = ROOT / "docs"
ASSETS = ROOT / "assets"

KINDS = ("post", "reel", "story")
PLATFORMS = ("instagram", "facebook", "linkedin", "tiktok")


def load_config() -> dict:
    with open(ROOT / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


CFG = load_config()
TZ = ZoneInfo(CFG.get("timezone", "America/Los_Angeles"))


def now() -> datetime:
    fake = os.environ.get("BOT_NOW")  # for testing: "2026-10-24T09:20"
    if fake:
        return datetime.fromisoformat(fake).replace(tzinfo=TZ)
    return datetime.now(TZ)


def stable_int(*parts) -> int:
    h = hashlib.sha256("|".join(map(str, parts)).encode()).hexdigest()
    return int(h[:8], 16)


# ── Queue ────────────────────────────────────────────────────
import re as _re

# Instagram caps posts and reels at 5 hashtags (Mosseri, Dec 19 2025). Facebook reuses the
# Instagram caption, so it gets the same cap. LinkedIn ranks on dwell time, not tags: 3 max.
# The first tags are kept, so the writer should put the most specific (city) tags first.
HASHTAG_CAP = {"instagram": 5, "facebook": 5, "linkedin": 3, "tiktok": 5}


def cap_hashtags(text: str, limit: int | None) -> str:
    """Drop every hashtag after the first `limit`, then tidy the empty space left behind."""
    if not limit:
        return text
    seen = 0

    def keep(m):
        nonlocal seen
        seen += 1
        return m.group(0) if seen <= limit else ""

    # A tag must contain a letter, so "DRE #02066757" is never counted or removed.
    out = _re.sub(r"(?<![\w&])#(?=\w*[A-Za-z])\w+", keep, text)
    out = "\n".join(_re.sub(r"[ \t]{2,}", " ", ln).rstrip() for ln in out.split("\n"))
    return _re.sub(r"\n{3,}", "\n\n", out).strip()


class Item:
    """One queued piece of content (queue/YYYY-MM-DD/<id>.yaml)."""

    def __init__(self, path: Path):
        self.path = path
        self.day = date.fromisoformat(path.parent.name)
        with open(path, encoding="utf-8") as f:
            self.d = yaml.safe_load(f) or {}
        self.d.setdefault("id", path.stem)
        self.d.setdefault("status", {})
        self.d.setdefault("media", {})
        self.d.setdefault("schedule", {})

    @property
    def id(self) -> str:
        return str(self.d["id"])

    @property
    def kind(self) -> str:
        return self.d.get("kind", "post")

    @property
    def track(self) -> str:
        return self.d.get("track", "market_update")

    def platforms(self) -> list[str]:
        wanted = self.d.get("platforms") or CFG["routing"][self.kind]
        allowed = CFG["routing"][self.kind]
        if "instagram" in wanted:   # Dec 22 2026: every post goes to every page
            wanted = list(wanted) + [p for p in CFG.get("follow_instagram") or [] if p not in wanted]
        return [p for p in wanted if p in allowed and CFG["platforms"].get(p, {}).get("enabled", True)]

    def needs_approval(self) -> bool:
        # Only YOUR approval (bot.approve / the Approve workflow) clears these:
        if CFG.get("require_approval_all") or self.track in CFG.get("require_approval_tracks", []):
            return not self.d.get("approved_override")
        if self.d.get("approved_override"):
            return False
        return self.d.get("approved") is False

    @property
    def is_carousel(self) -> bool:
        """A multi-slide post (Nov 18 2026: Canva carousels Memo designs and approves).
        Its media entries are lists of slide images, already made — never rendered."""
        return bool(self.d.get("carousel"))

    def media_paths(self, platform: str) -> list[Path]:
        rel = self.d["media"].get(platform)
        if not rel:
            return []
        rels = rel if isinstance(rel, list) else [rel]
        return [ROOT / r for r in rels]

    def media_path(self, platform: str) -> Path | None:
        paths = self.media_paths(platform)
        return paths[0] if paths else None

    def scheduled_at(self, platform: str) -> datetime | None:
        s = self.d["schedule"].get(platform)
        return datetime.fromisoformat(s) if s else None

    def state(self, platform: str) -> str:
        return (self.d["status"].get(platform) or {}).get("state", "pending")

    def set_status(self, platform: str, **kw):
        st = self.d["status"].setdefault(platform, {})
        st.update(kw)
        st["at"] = now().isoformat(timespec="seconds")
        self.save()

    def caption(self, platform: str) -> str:
        caps = self.d.get("captions") or {}
        text = (caps.get(platform) or caps.get("default") or "").strip()
        if "{aff}" in text:
            # Dec 28 2026 (Memo: "make sure it's traceable and trackable"): one Eventbrite tracking
            # code per post and page, e.g. ig03 / pf03, so the event report shows which post sold the seat.
            code = getattr(self, "link_codes", {}).get(platform) or self.SHORT.get(platform, "x")
            text = text.replace("{aff}", f"{code}{self.d.get('aff_tag', '')}")
        if text:
            text = self._with_site(text, platform)
            text = cap_hashtags(text, HASHTAG_CAP.get(platform))
        footer_key = "agent_compliance_footer" if self.track == "agent_attraction" else "compliance_footer"
        footer = CFG["brand"][footer_key]
        # Dec 28 2026 (Memo, Jan 27 event series: remove the footer, "everything but the disclaimer"):
        # an item can carry its own shorter footer. It must still hold the disclaimer.
        if self.d.get("caption_footer"):
            footer = str(self.d["caption_footer"]).strip()
        # Memo, Nov 27 2026: "always add disclaimer to protect me" - every caption gets the
        # full footer, even if the writer already mentioned the DRE number.
        if text and footer not in text:
            text = f"{text}\n\n{footer}"
        return text

    # Short tracked links (Nov 3 2026, Memo: see which platform sends visitors). theprestige.luxe/fb etc.
    # redirect to the homepage with utm tags (netlify _redirects on both sites).
    SHORT = {"facebook": "fb", "instagram": "ig", "linkedin": "li", "tiktok": "tt"}

    # Dec 24 2026 (Memo: build the lead infrastructure): each topic links to the page that turns that reader
    # into a lead, not the homepage. Every path is a redirect in theprestige-site netlify-site/public/_redirects.
    # Topics not listed (humor, motivation, community) keep the homepage link.
    # Dec 24 2026 (Memo: "offer something enticing, and value to the consumers as well as agents"): the free thing each
    # post offers, and the page that delivers it. Rotates by day, so the same offer doesn't repeat back to back. Every line must
    # describe what the page really does. An item can set its own with  offer: {text: "...", page: "/tax"}.
    OFFERS = {
        "buyer_education": [("Free: 6 quick taps and you get your own home buying plan", "/buyplan"),
                            ("Free: see where you stand on pre-approval. No credit pull, no documents", "/ready")],
        "seller_education": [("Free: see what you'd walk away with after commission, closing costs and payoff", "/netsheet"),
                             ("Free: get a home value range and a selling plan", "/sellplan"),
                             ("Free: see what transfer tax would cost in your city", "/tax"),
                             ("Free: put a cash offer next to an as-is listing and see what you'd keep. No name needed", "/offer")],
        "market_update": [("Free: see how your city's prices moved since you bought. No name needed", "/myhome")],
        "coming_soon": [("Free: see how your city's prices moved since you bought. No name needed", "/myhome"),
                        ("Free: save your search and get homes that match", "/homes")],
        "investment": [("Free: get an investor plan and deal alerts for your numbers", "/investplan")],
        "local_spotlight": [("Free: local events calendar, with links to each official page", "/local"),
                            ("Free: save your search and get homes that match", "/homes")],
        "laws_and_updates": [("Free: plain-English guides, with sources", "/laws")],
        "humor": [("Free: your next move, planned in 60 seconds", "/plan")],
        "motivation": [("Free: your next move, planned in 60 seconds", "/plan")],
        "agent_attraction": [("Free for agents: run your own take-home numbers, before and after cap", "/keep"),
                             ("Free for agents: see the brokerages compared, side by side", "/compare"),
                             ("Free for agents: try the RevShare calculator. Example math, not a promise of income", "/revshare"),
                             ("Free for agents: see the benefits list", "/benefits")],
    }

    def offer(self) -> tuple[str, str]:
        o = self.d.get("offer")
        if o:
            return str(o["text"]).rstrip("."), str(o["page"])
        lst = self.OFFERS.get(self.track) or []
        return lst[self.day.toordinal() % len(lst)] if lst else ("", "")

    def _with_site(self, text: str, platform: str = "") -> str:
        """Put Memo's site in every caption — the agent site on recruiting posts,
        the client site on everything else. Goes above the hashtags, since a link
        buried under them reads as an afterthought. Skipped if the caption already
        names the site."""
        site = CFG["brand"]["agent_site" if self.track == "agent_attraction" else "website"]
        if site in text:
            return text
        if platform == "linkedin" and CFG.get("linkedin_link_in_comment"):
            return text  # the link goes in the first comment instead (linkedin_link_comment)
        code = self.SHORT.get(platform)
        # link_codes: the Prestige pages get their own codes (pi / pf) so their visitors and leads are told apart
        code = getattr(self, "link_codes", {}).get(platform, code)
        text_, page = self.offer()
        link = f"→ https://{site}/{code}{page}" if code else f"→ https://{site}"
        if text_ and code:
            link = f"{text_}:\n{link}"
        lines = text.split("\n")
        for i, line in enumerate(lines):
            if line.strip().startswith("#"):
                head = "\n".join(lines[:i]).rstrip()
                tail = "\n".join(lines[i:]).lstrip("\n")
                return f"{head}\n\n{link}\n\n{tail}"
        return f"{text}\n\n{link}"

    def linkedin_link_comment(self) -> str:
        """Memo, Dec 18 2026: test the website link in the first LinkedIn comment, since
        LinkedIn shows posts with outside links to fewer people. Empty when the test is off."""
        if not CFG.get("linkedin_link_in_comment"):
            return ""
        if self.d.get("linkedin_comment"):   # Dec 21 2026: a post can carry its own page link
            return str(self.d["linkedin_comment"])
        agent = self.track == "agent_attraction"
        site = CFG["brand"]["agent_site" if agent else "website"]
        lead, page = self.offer()
        lead = lead or ("See what you'd keep at Epique" if agent else "More local market info and free home tools")
        return f"{lead} → https://{site}/li{page}"

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            yaml.safe_dump(self.d, f, sort_keys=False, allow_unicode=True, width=1000)


def day_dirs() -> list[Path]:
    if not QUEUE.exists():
        return []
    out = []
    for p in sorted(QUEUE.iterdir()):
        if p.is_dir():
            try:
                date.fromisoformat(p.name)
                out.append(p)
            except ValueError:
                pass
    return out


def load_items(days: list[date] | None = None) -> list[Item]:
    items = []
    for d in day_dirs():
        if days and date.fromisoformat(d.name) not in days:
            continue
        for f in sorted(d.glob("*.yaml")):
            items.append(Item(f))
    return items


def recent_days(back: int = 2, ahead: int = 2) -> list[date]:
    t = now().date()
    return [t + timedelta(days=i) for i in range(-back, ahead + 1)]


# ── HTTP ─────────────────────────────────────────────────────
class ApiError(Exception):
    pass


def http(method: str, url: str, *, retries: int = 3, ok=(200, 201, 202, 204), **kw) -> requests.Response:
    kw.setdefault("timeout", 120)
    last = None
    for attempt in range(retries):
        try:
            r = requests.request(method, url, **kw)
        except requests.RequestException as e:
            last = str(e)
            time.sleep(3 * (attempt + 1))
            continue
        if r.status_code in ok:
            return r
        last = f"{r.status_code} {r.text[:500]}"
        if r.status_code in (429, 500, 502, 503, 504):
            time.sleep(5 * (attempt + 1))
            continue
        break
    raise ApiError(f"{method} {url.split('?')[0]} failed: {last}")


def read_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, default=str), encoding="utf-8")


def env(name: str) -> str | None:
    v = os.environ.get(name, "").strip()
    return v or None
