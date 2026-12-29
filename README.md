# Memo Social Bot

> **Private strategy (Dec 29, 2026).** Memo asked that nobody, including AI, can copy his strategy. The writer's brief,
> playbook, week plan, timing notes, Buyer Math method and market notes now live in the PRIVATE repo
> `memorialdinh/memo-social-brain`, folder `writer/` (start with `writer/CONTENT_BRIEF.md`). Files here with those names
> are only "MOVED" notes. Bots: attach and clone memo-social-brain next to this repo (push access) and work there; never
> put strategy, plans or Memo's background into this public repo.

Free, self-running social media system for **Memo Dinh | The Prestige Luxury Group | Epique Realty**.

- **Writes** 10 pieces a day (3 posts, 2 reels, 5 stories) from fresh market research — via a Claude scheduled task
- **Designs** branded graphics and animated reels with your headshot (black/gold, Space Grotesk)
- **Checks** compliance: DRE footer, Fair Housing wording, no guarantees, law posts held for approval
- **Posts** to Instagram, Facebook and LinkedIn on schedule; TikTok as ready-to-post drafts
- **Learns** your best posting times and best-performing topics, and reschedules around them
- **Dashboard** with followers, engagement, best-time heatmap, queue and TikTok captions

Start with **[SETUP.md](SETUP.md)**. Writer rules: private, in memorialdinh/memo-social-brain `writer/CONTENT_BRIEF.md` (see the note below). Settings: **[config.yaml](config.yaml)**.

| Folder | What's in it |
|---|---|
| `queue/DATE/` | each day's content (YAML) + rendered `media/` |
| `bot/` | the code: render, plan, validate, publish, analytics, dashboard |
| `.github/workflows/` | the schedules that run it all |
| `data/` | stats history, best times, publish log |
| `docs/` | your dashboard (GitHub Pages) |
| `knowledge/` | logs of topics already posted (the writer's private notes moved to memo-social-brain `writer/`) |
| `tools/` | one-time key setup scripts |
| `examples/` | sample day of content |

Run locally: `pip install -r requirements.txt`, then `python -m bot.render`, `python -m bot.plan`,
`python -m bot.publish --dry-run`, `python -m bot.analytics --offline`.
