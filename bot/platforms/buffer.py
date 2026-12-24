"""LinkedIn Company Page posting through Buffer's free plan (GraphQL API).

Why Buffer: LinkedIn only gives apps company-page access to registered companies, and
The Prestige Luxury Group is a DBA (Memo, Dec 24 2026). Buffer already has that access.

Secret used: BUFFER_API_KEY. The page is found by itself: the one LinkedIn *page* channel
connected in Buffer. A personal profile is never used, so nothing posts there twice.
"""
from __future__ import annotations

import time

from ..common import ApiError, env, http

API = "https://api.buffer.com"
MAX_IMAGES = 9        # LinkedIn's limit through Buffer
MAX_CHARS = 3000

CREATE = """mutation CreatePost($input: CreatePostInput!) {
  createPost(input: $input) {
    __typename
    ... on PostActionSuccess { post { id } }
    ... on MutationError { message }
  }
}"""


class Buffer:
    def __init__(self):
        self.token = env("BUFFER_API_KEY")
        self.channel = None
        self.name = ""
        self.problem = None

    def _gql(self, query: str, variables: dict | None = None, retries: int = 3) -> dict:
        r = http("POST", API, retries=retries,
                 headers={"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"},
                 json={"query": query, "variables": variables or {}})
        j = r.json()
        if j.get("errors"):
            raise ApiError("Buffer: " + "; ".join(e.get("message", "?") for e in j["errors"])[:300])
        return j.get("data") or {}

    def connect(self) -> "Buffer":
        """Find the LinkedIn company page. Never raises: a Buffer problem must not stop other posts."""
        if not self.token:
            return self
        try:
            pages = []
            for org in self._gql("query { account { organizations { id } } }")["account"]["organizations"]:
                chans = self._gql(
                    "query Ch($o: OrganizationId!) { channels(input: { organizationId: $o }) "
                    "{ id name service type isDisconnected isLocked } }", {"o": org["id"]})["channels"]
                pages += [c for c in chans if str(c["service"]).lower() == "linkedin"
                          and str(c["type"]).lower() == "page"]
            named = [c for c in pages if "prestige" in str(c.get("name", "")).lower()]
            pages = named or pages
            if len(pages) != 1:
                self.problem = f"expected one LinkedIn company page in Buffer, found {len(pages)}"
            elif pages[0].get("isDisconnected") or pages[0].get("isLocked"):
                self.problem = "the LinkedIn page needs to be reconnected in Buffer"
            else:
                self.channel, self.name = pages[0]["id"], pages[0].get("name", "")
        except Exception as e:  # noqa: BLE001
            self.problem = f"{type(e).__name__}: {e}"[:300].replace(self.token, "***")
        return self

    def ready(self) -> bool:
        return bool(self.token and self.channel)

    def post(self, text: str, urls: list[str], video: bool) -> str:
        assets = [{"video": {"url": urls[0]}}] if video else [{"image": {"url": u}} for u in urls[:MAX_IMAGES]]
        # retries=1: if the answer gets lost the post may still be live, so never send it twice.
        res = self._gql(CREATE, {"input": {
            "channelId": self.channel, "text": text[:MAX_CHARS], "schedulingType": "automatic",
            "mode": "shareNow", "needsApproval": False, "assets": assets}}, retries=1)["createPost"]
        if res.get("__typename") != "PostActionSuccess":
            raise ApiError(f"Buffer refused the post: {res.get('message', res)}"[:300])
        return res["post"]["id"]

    def check(self, post_id: str, tries: int = 12, wait: int = 10) -> tuple[str, str]:
        """('sent' | 'error' | 'unknown', message). Buffer says OK first and publishes a moment later."""
        for i in range(tries):
            try:
                p = self._gql("query P($id: PostId!) { post(input: { id: $id }) { status error { message } } }",
                              {"id": post_id})["post"]
            except Exception:  # noqa: BLE001
                return "unknown", ""
            st = str(p.get("status", "")).lower()
            if st == "sent":
                return "sent", ""
            if st == "error":
                return "error", (p.get("error") or {}).get("message", "")
            if i < tries - 1:
                time.sleep(wait)
        return "unknown", ""
