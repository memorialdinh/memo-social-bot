"""Weekly check that every access key still works and isn't about to expire.
Writes data/token_status.json; the workflow opens a GitHub issue if action is needed."""
from __future__ import annotations

import hashlib
from datetime import datetime, timezone

from .common import CFG, DATA, env, http, write_json

WARN_DAYS = 10


def days_left(ts):
    if not ts:
        return None
    return (datetime.fromtimestamp(int(ts), timezone.utc) - datetime.now(timezone.utc)).days


def main():
    out, problems = {}, []

    tok = env("META_PAGE_TOKEN")
    if tok and env("META_APP_ID") and env("META_APP_SECRET"):
        try:
            j = http("GET", f"https://graph.facebook.com/{CFG['api']['graph_version']}/debug_token",
                     params={"input_token": tok, "access_token": f"{env('META_APP_ID')}|{env('META_APP_SECRET')}"}).json()["data"]
            left = days_left(j.get("expires_at")) if j.get("expires_at") else None
            out["meta"] = {"valid": j.get("is_valid"), "days_left": left if left is not None else "never expires"}
            if not j.get("is_valid"):
                problems.append("Meta (Facebook/Instagram) key is no longer valid. Re-run tools/setup_meta.py.")
            elif left is not None and left < WARN_DAYS:
                problems.append(f"Meta key expires in {left} days. Re-run tools/setup_meta.py.")
        except Exception as e:
            problems.append(f"Meta key check failed: {e}")
    elif tok:
        out["meta"] = {"note": "add META_APP_ID + META_APP_SECRET secrets to enable expiry checks"}

    # Dec 24 2026: ask Meta directly whether each Page key still works. Read-only, posts nothing.
    # A changed Facebook password kills these keys, and nothing else here would notice.
    from .platforms.meta import Meta
    for prefix, label in (("META", "Memo the Realtor"), ("META_PRESTIGE", "The Prestige Luxury Group")):
        m = Meta(prefix)
        if not m.token:
            continue
        key = prefix.lower() + "_live"
        try:
            me = m.get("me", fields="id,name,instagram_business_account{id,username}")
            ig = me.get("instagram_business_account") or {}
            out[key] = {"works": True, "page": me.get("name"), "instagram": ig.get("username")}
            if ig.get("id"):
                m.ig_id = ig["id"]
                m.ig_publishing_quota()   # needs the Instagram publishing permission
                out[key]["instagram_can_publish"] = True
            else:
                problems.append(f"{label}: no Instagram is linked to this Facebook key.")
        except Exception as e:
            msg = str(e).replace(m.token, "***")[:250]
            out[key] = {"works": False, "error": msg}
            problems.append(f"{label} Facebook/Instagram key is not working ({msg[:120]}). It needs a new {prefix}_PAGE_TOKEN.")

    lt = env("LINKEDIN_TOKEN")
    if lt and env("LINKEDIN_CLIENT_ID") and env("LINKEDIN_CLIENT_SECRET"):
        try:
            j = http("POST", "https://www.linkedin.com/oauth/v2/introspectToken", data={
                "client_id": env("LINKEDIN_CLIENT_ID"), "client_secret": env("LINKEDIN_CLIENT_SECRET"), "token": lt}).json()
            left = days_left(j.get("expires_at"))
            out["linkedin"] = {"active": j.get("active"), "days_left": left}
            if not j.get("active"):
                problems.append("LinkedIn key expired. Re-run tools/setup_linkedin.py (takes 2 minutes).")
            elif left is not None and left < WARN_DAYS:
                problems.append(f"LinkedIn key expires in {left} days. Re-run tools/setup_linkedin.py.")
        except Exception as e:
            problems.append(f"LinkedIn key check failed: {e}")
    elif lt:
        # No client id/secret, so introspection isn't available. Ask LinkedIn who
        # the token belongs to instead: that proves it still works, and gives the
        # author URN the publisher needs. LinkedIn member tokens last ~60 days,
        # so count from the day this token was first seen.
        stamp = DATA / "linkedin_token_seen.txt"
        try:
            j = http("GET", "https://api.linkedin.com/v2/userinfo",
                     headers={"Authorization": f"Bearer {lt}"}).json()
            sub = j.get("sub", "")
            if not sub:
                raise RuntimeError("no member id in the response")
            DATA.mkdir(exist_ok=True)
            (DATA / "linkedin_author.txt").write_text(f"urn:li:person:{sub}")
            today = datetime.now(timezone.utc).date()
            # A short one-way fingerprint tells a renewed key from the old one, so
            # the countdown restarts by itself. The key can't be read back from it.
            mark = DATA / "linkedin_token_id.txt"
            fp = hashlib.sha256(("memo-social-bot:" + lt).encode()).hexdigest()[:12]
            renewed = mark.exists() and mark.read_text().strip() != fp
            mark.write_text(fp)
            if stamp.exists() and not renewed:
                try:
                    first = datetime.fromisoformat(stamp.read_text().strip()).date()
                except ValueError:
                    first = today
            else:
                first = today
                stamp.write_text(first.isoformat())
            left = 60 - (today - first).days
            out["linkedin"] = {"active": True, "posts_as": j.get("name", ""),
                               "urn": f"urn:li:person:{sub}", "days_left": left, "estimated": True}
            if left < WARN_DAYS:
                problems.append(
                    f"LinkedIn key expires in about {left} days. Generate a new one at "
                    "linkedin.com/developers/tools/oauth/token-generator and update the "
                    "LINKEDIN_TOKEN secret (2 minutes)."
                )
        except Exception as e:
            out["linkedin"] = {"active": False, "error": str(e)[:200]}
            problems.append(
                f"LinkedIn key is not working ({str(e)[:120]}). Generate a new one at "
                "linkedin.com/developers/tools/oauth/token-generator and update LINKEDIN_TOKEN."
            )

    if env("TIKTOK_REFRESH_TOKEN"):
        from .platforms.tiktok import TikTok
        try:
            TikTok().auth()
            out["tiktok"] = {"ok": True}
        except Exception as e:
            problems.append(f"TikTok key failed: {e}. Re-run tools/setup_tiktok.py.")

    out["problems"] = problems
    out["checked"] = datetime.now(timezone.utc).isoformat(timespec="minutes")
    write_json(DATA / "token_status.json", out)
    (DATA / "token_problems.md").write_text("\n".join(f"- {p}" for p in problems) if problems else "", encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
