# Kuya Rod writing guide

Use this for every new story in any visual preset. A specific episode brief can change the format. A demo request alone does not authorize a new story, voice session or public post.

## Copy this prompt

```text
Write a Kuya Rod episode about [TOPIC]. Read SCRIPTWRITING.md on main at
https://github.com/rodnie-x/kuya-rod-setup and follow it before drafting.
Write 90–120 seconds of conversational Filipino/Taglish. Open on action
within three seconds. Renew curiosity every 8–12 seconds. Show cause and
effect, verify the lesson, land a dry callback and end on a viewer question.
Check and revise the draft yourself. Show me the script first, then wait
for approval. Keep my material private. No voice generation or rendering.
```

## Voice and world

- Tell a story someone in the barangay might actually tell over merienda. Use everyday Filipino with natural English where it fits. Prefer short breaths, often 3–8 words. Read aloud and cut anything that sounds translated.
- Kuya Rod drives the outcome. Give him a decision, an observation and an action that changes what happens. Give the other person a believable reason to make a mistake. Let helpers do something useful.
- Honor a requested narrator or point of view. When only viewers hear a character's thoughts, nobody answers them. Show feelings through behavior. Keep an animal's movements natural.
- Keep humor dry. Put the confident claim next to the inconvenient result. Use a three-step escalation when it helps. Never announce, label or explain the punchline in dialogue. Give serious moments room. Skip horror framing, courts, trials, police stations and prison themes by default.
- Check the last approved private continuity notes if available. Track homes, paths, objects, plants, relationships and unfinished changes. Keep the provincial setting until the move to the city is established. Never invent prior episodes to fill missing context.

## Six beats for a two-minute story

| Approximate time | What viewers should see or hear |
| --- | --- |
| 0–8s | Start mid-action. Give viewers a specific puzzle in the first three seconds. No greeting or title readout. |
| 8–23s | Show what someone wants, what could go wrong and who disagrees. Plant a small detail for later. |
| 23–43s | Show the attempt, visible failure, clue and adjustment. Let us see hands, props and reactions. |
| 43–61s | Increase the stakes. Let Rod's choice cause a visible result. Hold briefly for the reaction. |
| 61–95s | Explain why it worked with a familiar object or situation before a technical term. Give one useful takeaway. |
| 95–120s | Return to the opening detail with a changed meaning. Land the dry or emotional callback, then ask one specific viewer question. |

Scale the beats to the requested runtime. Beats can span several scenes. For urgent safety topics, correct dangerous behavior immediately and show the safe alternative. Never delay a warning for suspense.

## Keep viewers curious

Use a fresh turn every 8–12 seconds through the final line. Rotate a missed clue, wrong belief, consequence, guess, countdown, new obstacle, surprising result or reversal. Pay off earlier questions. Avoid repeatedly saying “Alam mo ba?” or “Hulaan mo.” A new camera angle alone is not a re-hook.

Plan visible steps for each action. Show the approach, contact, effect and reaction. Follow people between nearby spaces. Keep eyes, hands and feet readable, and preserve the direction of travel. No teleporting or unexplained prop changes.

## Before showing the draft

1. Verify claims with reliable, relevant sources. Prefer original agencies, professional associations or veterinary guidance for pet safety. Check local applicability, numbers and exceptions. Cite the actual sources you read. Flag anything unverified and omit unsupported advice.
2. Read the lines aloud at a natural pace. Include reaction time. Split crowded scenes and check that every re-hook changes what the viewer knows or expects. Vary the story and jokes each episode.
3. Save local drafts only under work/. For the standard format run `python3 writing/check.py work/draft.md` when execution is available. Fix failures and recheck. It checks structure only. If unavailable, check manually and say so. Never claim a test ran unless it did.
4. Review the facts, character motivation, continuity, spoken rhythm and ending yourself. Revise before presenting. The viewer should understand the lesson even if the technical term is cut.

## Deliver in stages

For a dated release, give a recommended Philippine posting time and one-line reason above the title. Favor morning for preparations needed before dark. This is advice only. Put source links above the scenes so the final spoken line remains the viewer question.

Use one title, then repeat this Markdown format with contiguous timestamps starting at 0:00. Use one speaker per line. Re-hook labels stay in headings only.

```text
# [Title]
## 0:00–0:10 | [Re-hook used]
[Speaker]: [Spoken words]
```

Show the script first and wait for approval. After approval, prepare one continuous ElevenLabs prompt with one short emotion tag at the start of each spoken line. Preserve the approved words, including names actually spoken. Remove speaker labels, timestamps, headings, links and stage directions. Never add extra dialogue or captions. Confirm any required credit approval before generation. Keep transcript-only captions, check their mobile margins and match timing to the actual recording.

Keep scripts, recordings, photos, timings and continuity notes private. Never include them in public commits, Actions, logs or gateway inputs. Use only separately approved public demos for public workflows.
