"""Posts everything that's due. Runs every 15 minutes from GitHub Actions.

  python -m bot.publish            # post what's due now
  python -m bot.publish --dry-run  # show what would post, touch nothing
"""
from __future__ import annotations

import argparse
import copy
import csv
import os
import traceback
from datetime import datetime, timedelta

from .common import CFG, DATA, ROOT, ApiError, Item, load_items, now, recent_days
from .platforms.buffer import Buffer
from .platforms.linkedin import LinkedIn
from .platforms.meta import Meta
from .platforms.tiktok import TikTok

DONE = {"posted", "draft_sent", "skipped", "missed"}
MAX_PER_RUN = 8
PRESTIGE = "instagram_prestige"   # status key for the second Instagram
PRESTIGE_FB = "facebook_prestige"  # status key for The Prestige Luxury Group Facebook Page
PRESTIGE_LI = "linkedin_prestige"  # status key for the Prestige Luxury Group LinkedIn company page


def public_url(rel: str) -> str:
    """Instagram fetches images by URL; the repo is public so raw GitHub works."""
    repo = os.environ.get("GITHUB_REPOSITORY", "OWNER/REPO")
    branch = os.environ.get("GITHUB_REF_NAME", "main")
    return f"https://raw.githubusercontent.com/{repo}/{branch}/{rel}"


def log(row: dict):
    path = DATA / "publish_log.csv"
    new = not path.exists()
    path.parent.mkdir(exist_ok=True)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["at", "day", "item", "kind", "track", "platform", "result", "remote_id", "detail"])
        if new:
            w.writeheader()
        w.writerow(row)


def post_carousel(item: Item, plat: str, clients: dict) -> tuple[str, str]:
    slides = item.media_paths(plat)
    if len(slides) < 2 or not all(p.exists() for p in slides):
        raise RuntimeError("carousel slides missing — tools/fetch_media.py hasn't downloaded them")
    cap = item.caption(plat)
    title = (item.d.get("design") or {}).get("headline", "").replace("*", "")
    m, li = clients["meta"], clients["linkedin"]
    # Memo, Dec 4 2026: carousels post as reels on these platforms (bot/carousel_reel.py).
    # No reel made yet (e.g. the Prepare run hasn't happened) -> the slides post as before.
    reel = ROOT / item.d["reel_media"] if item.d.get("reel_media") else None
    if reel and reel.exists() and plat in CFG.get("carousel_as_reel", []):
        if plat == "instagram":
            if not m.ready_ig():
                return "waiting", "instagram keys not set"
            return "posted", m.ig_reel(reel, cap)
        if plat == "facebook":
            if not m.ready_fb():
                return "waiting", "facebook keys not set"
            return "posted", m.fb_reel(reel, cap)
    if plat == "instagram":
        if not m.ready_ig():
            return "waiting", "instagram keys not set"
        return "posted", m.ig_carousel([public_url(str(p.relative_to(ROOT))) for p in slides], cap)
    if plat == "facebook":
        if not m.ready_fb():
            return "waiting", "facebook keys not set"
        return "posted", m.fb_album(slides, cap)
    if plat == "linkedin":
        if not li.ready():
            return "waiting", "linkedin keys not set"
        return "posted", li.post_multi(slides, cap, title, first_comment=item.linkedin_link_comment())
    return "skipped", f"carousels not supported on {plat}"


def post_one(item: Item, plat: str, clients: dict) -> tuple[str, str]:
    if item.is_carousel:
        return post_carousel(item, plat, clients)
    media = item.media_path(plat)
    if not media or not media.exists():
        raise RuntimeError("media missing — render step hasn't run")
    cap = item.caption(plat)
    rel = str(media.relative_to(ROOT))
    m, li, tt = clients["meta"], clients["linkedin"], clients["tiktok"]

    if plat == "instagram":
        if not m.ready_ig():
            return "waiting", "instagram keys not set"
        if item.kind == "story":
            return "posted", m.ig_image(public_url(rel), "", story=True)
        # Dec 28 2026 (Memo: add collaborators): a post can invite its own Instagram collaborators.
        m.item_collabs = list(item.d.get("ig_collaborators") or [])
        try:
            if media.suffix == ".mp4":
                return "posted", m.ig_reel(media, cap)
            return "posted", m.ig_image(public_url(rel), cap)
        finally:
            m.item_collabs = []

    if plat == "facebook":
        if not m.ready_fb():
            return "waiting", "facebook keys not set"
        if item.kind == "story":
            return "posted", m.fb_story_photo(media)
        if media.suffix == ".mp4":
            return "posted", m.fb_reel(media, cap)
        return "posted", m.fb_photo(media, cap)

    if plat == "linkedin":
        if not li.ready():
            return "waiting", "linkedin keys not set"
        title = (item.d.get("design") or {}).get("headline", "").replace("*", "")
        return "posted", li.post(media, cap, title, first_comment=item.linkedin_link_comment())

    if plat == "tiktok":
        if not tt.ready():
            return "waiting", "tiktok keys not set"
        return "draft_sent", tt.upload_draft(media)

    return "skipped", f"unknown platform {plat}"


def prestige_view(item: Item) -> Item:
    """The item as the Prestige pages should see it: the logo-first artwork when there is one
    (Memo, Dec 24 2026), otherwise the same artwork as his own pages."""
    rels = item.d["media"].get("prestige")
    v = copy.copy(item)
    v.link_codes = {"instagram": "pi", "facebook": "pf"}   # its own tracked links (Dec 24 2026)
    if not rels or not all(p.exists() for p in item.media_paths("prestige")):
        return v
    many = isinstance(rels, list) and len(rels) > 1
    v.d = dict(item.d, carousel=many, reel_media=None,
               media={"instagram": rels if many else (rels[0] if isinstance(rels, list) else rels)})
    v.d["media"]["facebook"] = v.d["media"]["instagram"]
    return v


def prestige_fb_post(item: Item, prestige: Meta) -> tuple[str, str]:
    """Post one item to the Prestige Facebook Page. The queue often has no Facebook artwork
    (Memo's own Page only gets reels), so the Instagram artwork is used when it's missing."""
    cap = item.caption("facebook")
    media = item.media_paths("facebook") or item.media_paths("instagram")
    if not media or not all(p.exists() for p in media):
        raise RuntimeError("media missing")
    if item.is_carousel:
        return "posted", prestige.fb_album(media, cap)
    if item.kind == "story":
        return "posted", prestige.fb_story_photo(media[0])
    if media[0].suffix == ".mp4":
        return "posted", prestige.fb_reel(media[0], cap)
    return "posted", prestige.fb_photo(media[0], cap)


def crosspost(prestige: Meta, t) -> int:
    """Memo, Dec 21 2026: "Always cross post to the_prestige_luxury_group instagram page".
    Dec 22 2026 ("lets connect it"): The Prestige Luxury Group Facebook Page too.
    Everything that posted to his own Instagram (posts, carousels, reels, stories) goes to both.
    Runs on its own: a failure here never touches the main post.
    Only posts from the last few hours are copied, so connecting it never dumps old ones."""
    n = 0
    fresh = timedelta(hours=CFG["crosspost"]["max_age_hours"])
    clients = {"meta": prestige, "linkedin": None, "tiktok": None}
    targets = []
    if prestige.ready_ig():
        targets.append((PRESTIGE, lambda i: post_one(prestige_view(i), "instagram", clients)))
    if CFG["crosspost"].get("facebook_page") and prestige.ready_fb():
        targets.append((PRESTIGE_FB, lambda i: prestige_fb_post(prestige_view(i), prestige)))
    for item in load_items(recent_days(1, 0)):
        st = item.d["status"].get("instagram") or {}
        if st.get("state") != "posted" or not st.get("at") or t - datetime.fromisoformat(st["at"]) > fresh:
            continue
        for key, send in targets:
            cp = item.d["status"].get(key) or {}
            if cp.get("state") in ("posted", "failed") or n >= MAX_PER_RUN:
                continue
            if key == PRESTIGE and st.get("collab"):
                continue  # already shared there as a co-author invite
            try:
                state, rid = send(item)
            except Exception as e:
                tries = int(cp.get("tries", 0)) + 1
                item.set_status(key, state="failed" if tries >= 3 else "retry", tries=tries,
                                error=f"{type(e).__name__}: {e}"[:400])
                print(f"✗ {item.id} → {key}: {e}")
                continue
            if state != "posted":
                continue
            item.set_status(key, state="posted", id=str(rid))
            log({"at": t.isoformat(timespec="seconds"), "day": item.day, "item": item.id, "kind": item.kind,
                 "track": item.track, "platform": key, "result": "posted", "remote_id": rid, "detail": "cross-post"})
            print(f"✓ {item.id} → {key}: {rid}")
            n += 1
    return n


def crosspost_linkedin_page(buf: Buffer, t) -> int:
    """Memo, Dec 24 2026 ("i want everything to go automatically"): everything that posted to his
    personal LinkedIn also goes to the Prestige Luxury Group company page, through Buffer.
    The website link goes in the text (Buffer's free plan has no first comment).
    Runs on its own: a failure here never touches the main post."""
    n = 0
    fresh = timedelta(hours=CFG["crosspost"]["max_age_hours"])
    for item in load_items(recent_days(1, 0)):
        st = item.d["status"].get("linkedin") or {}
        if st.get("state") != "posted" or not st.get("at") or t - datetime.fromisoformat(st["at"]) > fresh:
            continue
        cp = item.d["status"].get(PRESTIGE_LI) or {}
        if cp.get("state") in ("posted", "failed") or n >= MAX_PER_RUN:
            continue
        tries = int(cp.get("tries", 0))
        try:
            media = item.media_paths("linkedin") or item.media_paths("instagram")
            if not media or not all(p.exists() for p in media):
                raise RuntimeError("media missing")
            video = media[0].suffix == ".mp4"
            urls = [public_url(str(p.relative_to(ROOT))) for p in media]
            if video and tries:   # GitHub doesn't label videos as video; try a host that does
                urls = [u.replace("https://raw.githubusercontent.com/", "https://cdn.jsdelivr.net/gh/")
                         .replace("/main/", "@main/", 1) for u in urls]
            link, footer_text = item.linkedin_link_comment(), item.caption("linkedin")
            head, sep, foot = footer_text.rpartition("\n\nMemo Dinh | DRE")
            text = f"{head}\n\n{link}{sep}{foot}" if link and sep else footer_text
            rid = buf.post(text, urls, video)
            state, why = buf.check(rid)
            if state == "error":
                raise ApiError(f"LinkedIn page post failed in Buffer: {why}")
        except Exception as e:
            tries += 1
            # A timeout may mean it did go out, so don't risk a duplicate.
            final = tries >= 3 or "timed out" in str(e).lower()
            err = f"{type(e).__name__}: {e}"[:400]
            item.set_status(PRESTIGE_LI, state="failed" if final else "retry", tries=tries, error=err)
            print(f"✗ {item.id} → {PRESTIGE_LI}: {err}")
            if final:
                log({"at": t.isoformat(timespec="seconds"), "day": item.day, "item": item.id, "kind": item.kind,
                     "track": item.track, "platform": PRESTIGE_LI, "result": "failed", "remote_id": "", "detail": err})
            continue
        item.set_status(PRESTIGE_LI, state="posted", id=str(rid), confirmed=state == "sent")
        log({"at": t.isoformat(timespec="seconds"), "day": item.day, "item": item.id, "kind": item.kind,
             "track": item.track, "platform": PRESTIGE_LI, "result": "posted", "remote_id": rid, "detail": "cross-post via Buffer"})
        print(f"✓ {item.id} → {PRESTIGE_LI}: {rid} ({state})")
        n += 1
    return n


# Hold legacy slots and crossposts until the queue and new checks are reviewed.
PUBLISHING_PAUSED = True


def main():
    if PUBLISHING_PAUSED:
        print("Publishing paused; no posts or crossposts attempted. Queue unchanged.")
        return
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    t = now()
    late = timedelta(hours=CFG["schedule"]["max_late_hours"])
    cp = CFG.get("crosspost") or {}
    prestige = Meta("META_PRESTIGE")
    if cp.get("enabled"):
        prestige.find_ids()
        if prestige.lookup_error:
            print(f"Prestige key problem: {prestige.lookup_error}")
        elif prestige.token:
            print(f"Prestige connected: Page {prestige.ready_fb()}, Instagram {prestige.ready_ig()} {getattr(prestige, 'names', '')}")
    direct = bool(cp.get("enabled") and prestige.ready_ig())
    # Not connected yet -> invite the account as co-author on each post instead. Never both,
    # so the same post can't show up twice on the Prestige page.
    invite = cp.get("instagram") if cp.get("enabled") and cp.get("invite_until_connected") and not direct else None
    clients = {"meta": Meta(collab=invite), "linkedin": LinkedIn(), "tiktok": TikTok()}
    done = 0

    for item in load_items(recent_days(2, 0)):
        for plat in item.platforms():
            if done >= MAX_PER_RUN:
                break
            if item.state(plat) in DONE:
                continue
            when = item.scheduled_at(plat)
            if not when or when > t:
                continue
            if item.kind in (CFG.get("paused_kinds") or []):
                # Memo, Dec 4 2026: "pause the other reels". Skipped when due, so a
                # reel still ahead of its time posts if the pause is lifted first.
                if not a.dry_run:
                    item.set_status(plat, state="skipped", detail=f"{item.kind}s paused (config paused_kinds)")
                continue
            if item.id in (CFG.get("paused_ids") or []):
                # Memo, Dec 18 2026: "cut to 3 stronger posts". Slots listed in
                # config paused_ids (e.g. c3, s2) are skipped even if a writer made them.
                if not a.dry_run:
                    item.set_status(plat, state="skipped", detail=f"{item.id} paused (config paused_ids)")
                continue
            if item.needs_approval():
                if item.state(plat) != "needs_approval":
                    item.set_status(plat, state="needs_approval")
                continue
            if t - when > late:
                if not a.dry_run:
                    item.set_status(plat, state="missed", detail=f"more than {late} late")
                continue
            if a.dry_run:
                print(f"[dry-run] would post {item.day}/{item.id} ({item.kind}) to {plat}  — due {when:%H:%M}")
                continue
            try:
                state, rid = post_one(item, plat, clients)
            except Exception as e:  # keep going with the other posts
                err = f"{type(e).__name__}: {e}"[:400]
                tries = int((item.d["status"].get(plat) or {}).get("tries", 0)) + 1
                final = tries >= 3
                if final and not (item.d["status"].get(plat) or {}).get("reposted"):
                    # repost once in a fresh slot ~2 hours later instead of giving up
                    item.d["schedule"][plat] = (t + timedelta(hours=2)).isoformat(timespec="minutes")
                    item.set_status(plat, state="retry", tries=0, reposted=True, error=err)
                    final = False
                else:
                    item.set_status(plat, state="failed" if final else "retry", tries=tries, error=err)
                log({"at": t.isoformat(timespec="seconds"), "day": item.day, "item": item.id, "kind": item.kind,
                     "track": item.track, "platform": plat, "result": "failed" if final else "retry", "remote_id": "", "detail": err})
                print(f"✗ {item.id} → {plat}: {err}")
                traceback.print_exc()
                continue
            if state == "waiting":
                print(f"… {item.id} → {plat}: {rid}")
                continue
            extra = {"collab": invite} if invite and plat == "instagram" and item.kind != "story" else {}
            item.set_status(plat, state=state, id=str(rid), **extra)
            log({"at": t.isoformat(timespec="seconds"), "day": item.day, "item": item.id, "kind": item.kind,
                 "track": item.track, "platform": plat, "result": state, "remote_id": rid, "detail": ""})
            print(f"✓ {item.id} → {plat}: {state} {rid}")
            done += 1
    if cp.get("enabled") and not a.dry_run and (direct or prestige.ready_fb()):
        print(f"cross-posted to Prestige: {crosspost(prestige, t)}")
    if cp.get("enabled") and cp.get("linkedin_page") and not a.dry_run:
        buf = Buffer().connect()
        if buf.problem:
            print(f"Buffer (LinkedIn page) problem: {buf.problem}")
        elif buf.ready():
            print(f"cross-posted to LinkedIn page {buf.name}: {crosspost_linkedin_page(buf, t)}")
    print(f"done: {done} published this run")


if __name__ == "__main__":
    main()
