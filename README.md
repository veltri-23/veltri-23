<a href="https://hunter-cv.vercel.app"><img src="./assets/workshop.png" alt="Hunter Veltri — The Workshop. An illustrated room full of memory drawers, agent experiments, repaired bugs, and patches heading upstream." width="100%"></a>

<p align="center">
  <a href="#on-the-bench">On the bench</a> &nbsp; · &nbsp;
  <a href="#back-upstream">Back upstream</a> &nbsp; · &nbsp;
  <a href="https://hunter-cv.vercel.app">Portfolio</a>
</p>

I'm **Hunter**. By day I'm a Director of AI Engineering & Business Systems. I've been into computers and cybersecurity since I was a kid, and these days I work with AI every day, building business systems and the tools I use along the way.

My strongest stack is **Python with uv, Rust, PostgreSQL, and TypeScript**.

### On the bench

<table>
<tr>
<td width="290"><a href="https://github.com/veltri-23/spotify-for-omarchy"><img src="./assets/spotify-for-omarchy.gif" alt="Spotify for Omarchy: the panel changing color with each song" width="270"></a></td>
<td>

**[Spotify for Omarchy](https://github.com/veltri-23/spotify-for-omarchy)** &nbsp; <sub>NEW</sub><br>
Spotify in your Omarchy bar. Every song colors the panel from its album cover, lyrics light up as they're sung, and your library and search are one click away. One line to install.

</td>
</tr>
</table>

**[MaxLevel for GHL](https://maxlevel-ghl.pages.dev/)** &nbsp; <sub>OPEN SOURCE IN DECEMBER</sub><br>
Do anything in GoHighLevel. MaxLevel lets your AI, or your own scripts, work through your own GoHighLevel login and reach every screen and setting, not just the public API. [Join the waitlist](https://maxlevel-ghl.pages.dev/#join).

**Taskathlon** &nbsp; <sub>PRE-ALPHA</sub><br>
Get your time back without putting an AI agent on payroll. Open-source desktop automation that handles routine work locally with **$0 in agent spend**, planned for Linux and Windows.

<sub>Earlier: **[VibeBloat](https://github.com/veltri-23/vibebloat)**, built for the 2026 OpenAI Hackathon. It turned coding agents' past mistakes into guards they had to follow. No longer maintained.</sub>

### Back upstream

<p>
<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="./assets/dispatch-mobile-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/dispatch-still.svg">
  <source media="(max-width: 600px)" srcset="./assets/dispatch-mobile.svg">
  <img src="./assets/dispatch.svg" alt="An animated patch workshop: reproduce the problem, trace the cause, make a patch, and share it upstream." width="100%">
</picture>
</p>

I contribute to the open-source tools I use. In GBrain, I traced a five-minute relink timeout to a missing database index; on my 116,000-page database the same run now takes **0.6 seconds**, and [the fix shipped in a release with credit](https://github.com/garrytan/gbrain/pull/7485). [Printing Press](https://github.com/mvanhorn/printing-press-library) has merged eight of my CLIs, and I have a display fix open for Omarchy.

<!-- COUNTS:START -->
<sub>Data updated 2026-12-01 04:12 UTC · 9 directly merged upstream PRs · 5 GBrain contributions credited in releases · 5 open PRs</sub>
<!-- COUNTS:END -->

<picture>
  <source media="(max-width: 600px)" srcset="./assets/work-log-mobile.svg">
  <img src="./assets/work-log.svg" alt="GitHub contribution activity over the past 365 days, including anonymized private contributions shared on my profile." width="100%">
</picture>

<details>
<summary>Recent pull requests</summary>

<!-- RECENT:START -->
- [omacom/omarchy #18429](https://github.com/omacom/omarchy/pull/18429): Keep the last physical display enabled beside headless outputs (4.5) (open).
- [garrytan/gbrain #7380](https://github.com/garrytan/gbrain/pull/7380): fix(facts): index live pages by (source&#95;id, created&#95;at) so relink --conversation stops timing out (#7379) (incorporated in release with credit).
- [garrytan/gbrain #7136](https://github.com/garrytan/gbrain/pull/7136): v0.60.324.0 perf(search): title arm OR fallback drops repeated words and matches titles only (#7135) (diagnosis credited in release).
<!-- RECENT:END -->

</details>

<details>
<summary>Merged work, release credits, and open PRs</summary>

#### Merged CLI additions

[Paperclip #1502](https://github.com/mvanhorn/printing-press-library/pull/1502) · [Zillow #1627](https://github.com/mvanhorn/printing-press-library/pull/1627) · [Greenhouse #1669](https://github.com/mvanhorn/printing-press-library/pull/1669) · [Lever #1670](https://github.com/mvanhorn/printing-press-library/pull/1670) · [OpenSky #1672](https://github.com/mvanhorn/printing-press-library/pull/1672) · [Discord #1687](https://github.com/mvanhorn/printing-press-library/pull/1687) · [FEC #1783](https://github.com/mvanhorn/printing-press-library/pull/1783) · [Scryfall #1793](https://github.com/mvanhorn/printing-press-library/pull/1793).

#### GBrain: original contributions → release

GBrain lands community work through maintainer release PRs. These original PRs are closed; the linked releases document the adoption or credit.

- Missing relink index: [investigation #7379](https://github.com/garrytan/gbrain/issues/7379), [my PR #7380](https://github.com/garrytan/gbrain/pull/7380) → [#7485](https://github.com/garrytan/gbrain/pull/7485).
- GitHub source: [#4104](https://github.com/garrytan/gbrain/pull/4104) → [#4311](https://github.com/garrytan/gbrain/pull/4311).
- Semantic retrieval: [#3776](https://github.com/garrytan/gbrain/pull/3776) → [#4565](https://github.com/garrytan/gbrain/pull/4565).
- Windows autopilot: [#3832](https://github.com/garrytan/gbrain/pull/3832) → [#4050](https://github.com/garrytan/gbrain/pull/4050).
- Title-search diagnosis: [#7136](https://github.com/garrytan/gbrain/pull/7136) → maintainer implementation in [#7201](https://github.com/garrytan/gbrain/pull/7201).

#### Reports and superseded work

- Hermes configuration report [#86661](https://github.com/NousResearch/hermes-agent/issues/86661) → fixed by another contributor in [#86873](https://github.com/NousResearch/hermes-agent/pull/86873).
- Orca web-usage report [#25727](https://github.com/stablyai/orca/issues/25727) → implemented by another contributor in [#27135](https://github.com/stablyai/orca/pull/27135).
- GBrain deep-research fetch [#4434](https://github.com/garrytan/gbrain/pull/4434) helped shape the equivalent fix in [#4475](https://github.com/garrytan/gbrain/pull/4475); the original PR was superseded.
- last30days configuration parser [#948](https://github.com/mvanhorn/last30days-skill/pull/948) was superseded by [#1121](https://github.com/mvanhorn/last30days-skill/pull/1121), with the maintainer acknowledging the substance of my work.

#### Open contributions

<!-- PENDING:START -->
- [omacom/omarchy #18429](https://github.com/omacom/omarchy/pull/18429): Keep the last physical display enabled beside headless outputs (4.5)
- [NousResearch/hermes-agent #82649](https://github.com/NousResearch/hermes-agent/pull/82649): feat(memory): support standalone memory providers end to end
- [block/buzz #4742](https://github.com/block/buzz/pull/4742): fix(workflow): honor enabled: false flag at execution time and persist it
- [stablyai/orca #12139](https://github.com/stablyai/orca/pull/12139): fix(tasks): correct cross-repository GitHub work-item pagination
- [NousResearch/hermes-agent #76616](https://github.com/NousResearch/hermes-agent/pull/76616): feat(desktop): add safe current backend restart
<!-- PENDING:END -->

Direct merges, credited release contributions, and open proposals are counted separately.

</details>

<picture>
  <source media="(max-width: 600px)" srcset="./assets/lifetime-mobile.svg">
  <img src="./assets/lifetime.svg" alt="Lifetime GitHub stats: contributions, authored merged PRs, and indexed authored commits, including public and private activity." width="100%">
</picture>

---

[Portfolio](https://hunter-cv.vercel.app) &nbsp; / &nbsp; [LinkedIn](https://www.linkedin.com/in/hveltri)
