"""Facebook Page + Instagram (Business) publishing through Meta's free Graph API.

Secrets used: META_PAGE_TOKEN, META_PAGE_ID, META_IG_ID
"""
from __future__ import annotations

import json
import time
from pathlib import Path

from ..common import CFG, ApiError, env, http

VER = CFG["api"]["graph_version"]
GRAPH = f"https://graph.facebook.com/{VER}"


class Meta:
    def __init__(self, prefix: str = "META", collab: str | None = None):
        """prefix "META" = Memo's own Page + Instagram. "META_PRESTIGE" = the second
        Instagram (@the_prestige_luxury_group). collab = username invited as co-author
        on feed posts and reels (Instagram doesn't allow it on stories)."""
        self.token = env(f"{prefix}_PAGE_TOKEN")
        self.page_id = env(f"{prefix}_PAGE_ID")
        self.ig_id = env(f"{prefix}_IG_ID")
        self.collab = collab
        self.lookup_error = None

    def find_ids(self) -> "Meta":
        """With only a Page key saved, ask Meta which Page it belongs to and which Instagram
        is linked to it. Used for the Prestige pair, so Memo only has to save one key."""
        if self.token and not (self.page_id and self.ig_id):
            try:
                me = self.get("me", fields="id,name,instagram_business_account{id,username}")
            except Exception as e:
                self.lookup_error = f"{type(e).__name__}: {e}"[:300].replace(self.token, "***")
                return self
            ig = me.get("instagram_business_account") or {}
            self.page_id = self.page_id or me.get("id")
            self.ig_id = self.ig_id or ig.get("id")
            self.names = (me.get("name"), ig.get("username"))
        return self

    def ready_fb(self) -> bool:
        return bool(self.token and self.page_id)

    def ready_ig(self) -> bool:
        return bool(self.token and self.ig_id)

    # ── low level ──
    def _call(self, method, path, **kw):
        params = kw.pop("params", {}) or {}
        params["access_token"] = self.token
        r = http(method, f"{GRAPH}/{path.lstrip('/')}", params=params, **kw)
        j = r.json() if r.content else {}
        if isinstance(j, dict) and j.get("error"):
            raise ApiError(j["error"].get("message", str(j["error"])))
        return j

    def get(self, path, **params):
        return self._call("GET", path, params=params)

    def post(self, path, data=None, files=None, **params):
        return self._call("POST", path, params=params, data=data, files=files)

    # ── Facebook Page ──
    def fb_photo(self, img: Path, caption: str) -> str:
        with open(img, "rb") as f:
            j = self.post(f"{self.page_id}/photos", data={"message": caption, "published": "true"},
                          files={"source": (img.name, f, "image/jpeg")})
        return j.get("post_id") or j["id"]

    def fb_album(self, imgs: list[Path], caption: str) -> str:
        """Multi-photo Page post: upload each photo unpublished, then one feed post."""
        ids = []
        for img in imgs:
            with open(img, "rb") as f:
                ph = self.post(f"{self.page_id}/photos", data={"published": "false"},
                               files={"source": (img.name, f, "image/jpeg")})
            ids.append(ph["id"])
        data = {"message": caption}
        for i, pid in enumerate(ids):
            data[f"attached_media[{i}]"] = json.dumps({"media_fbid": pid})
        j = self.post(f"{self.page_id}/feed", data=data)
        return j.get("id", "posted")

    def fb_story_photo(self, img: Path) -> str:
        with open(img, "rb") as f:
            ph = self.post(f"{self.page_id}/photos", data={"published": "false"},
                           files={"source": (img.name, f, "image/jpeg")})
        j = self.post(f"{self.page_id}/photo_stories", data={"photo_id": ph["id"]})
        return j.get("post_id") or ph["id"]

    def fb_reel(self, video: Path, caption: str) -> str:
        start = self.post(f"{self.page_id}/video_reels", data={"upload_phase": "start"})
        vid = start["video_id"]
        url = start.get("upload_url") or f"https://rupload.facebook.com/video-upload/{VER}/{vid}"
        data = video.read_bytes()
        http("POST", url, data=data, headers={
            "Authorization": f"OAuth {self.token}", "offset": "0", "file_size": str(len(data))})
        self.post(f"{self.page_id}/video_reels", data={
            "upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED", "description": caption})
        return vid

    # ── Instagram ──
    def _ig_wait(self, container: str, limit: int = 600):
        t0 = time.time()
        while time.time() - t0 < limit:
            j = self.get(container, fields="status_code,status")
            code = j.get("status_code")
            if code in ("FINISHED", "PUBLISHED"):
                return
            if code in ("ERROR", "EXPIRED"):
                raise ApiError(f"Instagram processing failed: {j.get('status')}")
            time.sleep(6)
        raise ApiError("Instagram processing timed out")

    def _ig_publish(self, container: str) -> str:
        self._ig_wait(container)
        return self.post(f"{self.ig_id}/media_publish", data={"creation_id": container})["id"]

    def _ig_create(self, data: dict) -> dict:
        """Make a post container, inviting the collab account when one is set. If Instagram
        refuses the invite, the post still goes out without it."""
        if self.collab:
            try:
                return self.post(f"{self.ig_id}/media", data={**data, "collaborators": json.dumps([self.collab])})
            except ApiError as e:
                print(f"  collab invite to @{self.collab} refused, posting without it: {str(e)[:200]}")
        return self.post(f"{self.ig_id}/media", data=data)

    def host_image(self, img: Path) -> tuple[str, str]:
        """Instagram only takes photos by link. Upload the file to our own Facebook Page as an
        UNPUBLISHED temporary photo (nobody sees it) and return (photo id, its link), so this
        repo doesn't have to be public."""
        with open(img, "rb") as f:
            pid = self.post(f"{self.page_id}/photos", data={"published": "false", "temporary": "true"},
                            files={"source": (img.name, f, "image/jpeg")})["id"]
        images = self.get(pid, fields="images").get("images") or []
        if not images:
            raise ApiError("Facebook returned no link for the uploaded photo")
        return pid, max(images, key=lambda i: i.get("width", 0) * i.get("height", 0))["source"]

    def unhost(self, pid: str):
        """Best effort: temporary photos also expire on their own."""
        try:
            self._call("DELETE", pid)
        except Exception as e:  # noqa: BLE001
            print(f"  couldn't remove temporary photo {pid}: {str(e)[:120]}")

    def _ig_container(self, img: Path, make, fallback_url: str | None, hosted: list) -> str:
        """Make a ready-to-publish container from a local picture. Nothing is live yet at this
        point, so trying the fallback link can never double-post."""
        try:
            pid, url = self.host_image(img)
            hosted.append(pid)
            c = make(url)["id"]
            self._ig_wait(c)
            return c
        except Exception as e:  # noqa: BLE001
            if not fallback_url:
                raise
            print(f"  private picture upload failed, using the public link: {str(e)[:200]}")
        c = make(fallback_url)["id"]
        self._ig_wait(c)
        return c

    def ig_image(self, img: Path, caption: str, story: bool = False, fallback_url: str | None = None) -> str:
        hosted: list[str] = []
        if story:
            make = lambda u: self.post(f"{self.ig_id}/media", data={"image_url": u, "media_type": "STORIES"})
        else:
            make = lambda u: self._ig_create({"image_url": u, "caption": caption})
        try:
            return self._ig_publish(self._ig_container(img, make, fallback_url, hosted))
        finally:
            for pid in hosted:
                self.unhost(pid)

    def ig_carousel(self, imgs: list[Path], caption: str, fallback_urls: list[str] | None = None) -> str:
        """2-10 JPEG slides."""
        hosted: list[str] = []
        make = lambda u: self.post(f"{self.ig_id}/media", data={"image_url": u, "is_carousel_item": "true"})
        try:
            children = [self._ig_container(p, make, fallback_urls[i] if fallback_urls else None, hosted)
                        for i, p in enumerate(imgs[:10])]
            return self._ig_carousel_publish(children, caption)
        finally:
            for pid in hosted:
                self.unhost(pid)

    def _ig_carousel_publish(self, children: list[str], caption: str) -> str:
        c = self._ig_create({"media_type": "CAROUSEL", "children": ",".join(children), "caption": caption})["id"]
        return self._ig_publish(c)

    def ig_reel(self, video: Path, caption: str) -> str:
        j = self._ig_create({
            "media_type": "REELS", "upload_type": "resumable", "caption": caption, "share_to_feed": "true"})
        cid = j["id"]
        uri = j.get("uri") or f"https://rupload.facebook.com/ig-api-upload/{VER}/{cid}"
        data = video.read_bytes()
        http("POST", uri, data=data, headers={
            "Authorization": f"OAuth {self.token}", "offset": "0", "file_size": str(len(data))})
        return self._ig_publish(cid)

    def ig_publishing_quota(self) -> dict:
        return self.get(f"{self.ig_id}/content_publishing_limit", fields="config,quota_usage")
