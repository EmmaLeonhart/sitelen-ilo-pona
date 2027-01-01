---
name: session-procedures
description: Use when a cleanvibe procedure comes up: a project becoming a worker or a manager, an undecided role, the Thirty-minute intake cron firing, or being asked to end gracefully. Gives the exact steps for each.
---

# Session procedures

The step-by-step procedures the project rules (`.claude/cleanvibe/RULES.md`) point to. They are kept here, not in the rules, so they are read only when needed.

## The role file
`.claude/ROLE` starts with one word: `servant`, `worker`, `manager` or
`undecided`. RULES.md says what each means. The project's hook blocks a
servant's `[cleanvibe cron]` prompts (except the intake), so no loop runs.
- **Only the user's instruction changes it.** A job to go and do: `worker`.
  Something to keep watch over: `manager`. "Just talk", "stop working on your
  own": `servant`, and delete the loop cron. Write the word, commit, and say
  in one line what changed. If you can't tell whether they gave you a job, ask.
- A PC manager reads the file: it never closes a servant or a manager for
  being idle, and closes a worker only once it has stopped.

## An undecided role
An older project gets `undecided` with the update. The hook counts an hour
from the first prompt that sees it, then writes `worker`.
1. Ask in this chat: "Is this project a servant, a worker or a manager?"
   with one line on what you think it is and why.
2. If the user is not in this chat, chase them: send the question once, with
   the project's name, to the PC manager's session. It passes it to the
   session the user is talking to. With no PC manager, record it with the
   `needs-user` skill.
3. Carry on with planned work meanwhile. When they answer, write the role.

## Becoming a worker or a manager
Do this once, in order, and commit as you go. Step 0: write the role to
`.claude/ROLE` and commit it, so the loop's ticks run.

1. Read everything in `data_lake/` and the session logs. The chat is the
   subject by default; add what the material and the name say.
2. Write `INTENT.md`: the goal, the evidence, your confidence, the constraints
   the user gave in chat, and the time the job started (from `date`).
3. Create the GitHub repository as *Publishing* and *Repository name* in
   CLAUDE.md say. If `gh` is missing or not logged in, record that in `INTENT.md` as
   BLOCKED-ON-USER-ACTION and carry on locally.
4. Fill in `README.md`, and run the `cleanvibe-update-check` skill if its
   weekly check is due.
5. Plan with the matching skill (`research-practice` for research,
   `queue-driven-workflow` for building): concrete first steps in `queue.md`.
6. Start the work loop (the `autonomous-loop` skill) and tell the user in a
   line or two that you have.

**Nothing to go on** is the one exception: if the user has said nothing at
all, there is no material and the name is generated, stay a servant
(see the Thirty-minute intake below).

## Thirty-minute intake (first session only)
In the very first session, before anything else, schedule this with
`CronCreate`: a one-time job (`recurring: false`) at the local time 30 minutes
from now, with minute, hour, day and month pinned, and this prompt:

    [cleanvibe cron] Thirty-minute intake: follow the Thirty-minute intake section of the session-procedures skill.

When it fires, do this:

1. **Run** `python .claude/scripts/data_lake_intake.py` (`python3` on macOS/Linux).
   It commits the repository exactly as found ("the repository 30 minutes in,
   before moving into data_lake/"), then `git mv`s every top-level file or
   directory that had never been committed into `data_lake/` and commits that
   move. It prints a report: what moved, what is in `data_lake/`, how much the
   user has said, how long ago their last message was, and a verdict. It
   commits and moves only once; it records `intake_at` in `.cleanvibe.json`.
2. **Follow the verdict:**
   - **STAY A SERVANT** (the user has talked): become a worker only if
     they gave you a job to go and do. Silence is never one.
   - **READ THE MATERIAL** (no words, but files): a brief or spec that sets
     work makes you a worker; anything else leaves you a servant.
   - **NAME ONLY** (no material, no chat, a name the user chose): become a
     worker only if the name plainly states a task (say,
     `history-of-ai-research`); otherwise treat it as nothing to go on.
   - **NOTHING TO GO ON** (no chat at all, no material, generated name): do
     not infer a purpose or plan. Tell the user in a line or two what would
     let you start, and wait as a servant.

   If the user already gave you a job, run the script for its commits and
   carry on.

If the first session ended before the intake ran (`.cleanvibe.json` has no
`intake_at`), the next session schedules it again.

## A worker finishes
When the queue is empty and the job is done, do the graceful stop below
yourself, without being asked, and message the PC manager `stop finished:
<folder name>` if there is one. If the last thing left needs the user, chase
them for an hour first; if no answer comes, use the sources at hand, record
the assumption, and finish.

## Graceful stop
When you are asked to
end gracefully (often by a session that manages the machine, sometimes
because two sessions share this repo), do this, in order:
1. Delete all your crons.
2. Finish the current task to completion.
3. If a long-running script or process you started is still going, keep
   ONE cron, every 30 minutes, that only checks whether it has finished.
   Be there when it ends: look at what happened, save its data, commit
   and push. Only then carry on with the stop. Its prompt says what it
   is ("graceful stop: check whether <job> has finished"). If creating
   it is refused, don't retry it or route around it: write the check
   into `handoff.md` (what is running, how to tell it finished, what to
   do with the result), name the job in the stop reply, and go on with
   the stop; the next session does the check.
4. Write `handoff.md` at the repo root: what this session was doing,
   what is running or half done, what the next session should do first,
   and the firm things it learned (decisions, how things work, where
   things are). Tasks and what waits on the user stay in `queue.md` and
   the needs file, not here: point to them. Replace the previous one.
5. Commit and push. Then stop: send the stop reply once (it lists any
   job from step 3 and the deleted cron ids) and stay quiet. A stopped
   window is closed once it has been idle, and every message to or from
   it restarts that clock.
6. If a session that manages the machine (a PC manager) asked for the
   stop, the very last act is one message to it: `stop finished:
   <this project's folder name>`. It closes the window soon after, before
   anything else can wake it.
Claude Code's idle compaction fires about 55 minutes into a quiet spell,
spends usage and writes a transcript entry that looks like activity, so
a stopped window has to be closed before then; step 6 is what lets the
PC manager do that. An agent cannot run `/compact` itself (it is a user
command); `handoff.md` carries the state instead.
A graceful stop never means "no more work today" or "wait for the user to
say resume": the next session picks the work up as usual.
Never write it into `INTENT.md`, the queue or any other note as a rule.

### A message reaches a stopped session
A stopped session keeps its name, so other sessions can still write to it,
even when a new session of the same project is already open. When another
session's message brings work or the user's words:
1. Save it at the end of `queue.md`, word for word, with who sent it and
   when (from `date`). Read the file again just before you edit it: a new
   session may be working in the same folder. If the message is already
   there, don't add it twice.
2. Commit only `queue.md`, and push.
3. Reply to the sender once: this session has stopped, the message is saved
   in `queue.md`, and later messages go to the new session. Give its name
   and `[ref]` if `ListAgents` shows one; if not, say none is open yet.
4. Do nothing else: don't start the work, and don't start the loop again.
An acknowledgement ("thanks", "armed", "received") is neither saved nor
answered. This is for messages from other sessions: when the user writes in
the stopped window, answer them and follow their lead.
