---
title: 'Agent task guide | Oculus Desktop'
description: "Give the person's AI agent a task in the background from your Flatpak, with their permission."
section: appdev
h1: 'Agent tasks'
lead: "Give the person's AI agent a job to do while they carry on."
back: /developers/apps/guides/
---

Your app hands over a prompt and a folder. The person's agent works on it in a sandbox and you get back its answer and the files it wrote. It suits work that takes minutes: a first pass over a change, sorting a set of documents, building a report.

## Asking the bus

Add one line to your manifest. There is no policy file and nothing to approve in Software.

~~~yaml
finish-args:
  - --talk-name=com.oculusdesktop.AgentTasks
~~~

The first time your app sends a task, the system asks the person whether to allow it this time, always, or not at all. Apps they always allow are listed in AI Settings.

## Sending a task

<p class="filename">src/AgentTask.vala</p>

{{ example("agent-tasks/src/AgentTask.vala", "vala") }}

It needs `gio-unix-2.0` and Vala's `posix` library.

`ListAgents` returns each installed agent's ID, name, whether it can take a task, and whether it is the default. Its signature is `a(ssbb)`.

`Run` takes these options:

| Option | Type | Meaning |
|---|---|---|
| `agent` | string | Which agent. Without it, the person's default. |
| `commands` | boolean | Whether it may run programs, for example to build and test. Default false. |
| `model` | string | An ID from `ListModels`. Without it, the model the person chose for that agent. |

`ListModels` takes an agent's ID and returns what it can run with, as ID, name and group (`a(sss)`), followed by the ID the person chose. The group is `cloud` or `older` for the vendor's models and `local` for a model on this computer. An empty ID stands for the agent's own choice. Claude Code and Codex can run a task with a local model: nothing goes to their vendor, and no sign-in is put in the sandbox. Older systems do not have this method, so offer no choice when it is missing.

A task is `asking`, `queued`, `running`, then `done`, `failed`, `cancelled` or `denied`. `Changed` carries its ID, state and a message, and `Status` returns the last two.

## What the agent sees

- Your folder is at `/work`. It can write there, on a layer of its own: your folder is never changed.
- Files for you go in `/out`. You get up to 32 of them, 4 MB in all.
- Without `commands` it can reach only its own vendor. With `commands` it has the internet, but not this computer or the local network.
- It does not see the person's home folder. With `commands`, it can read the installed toolchains and package download caches.

The folder can be in your app's own data or cache, or one the person chose. Tasks run two at once at most, for up to 30 minutes, and are forgotten when the service restarts.

## Treat the result as untrusted

The agent reads whatever you gave it, and text in those files can steer it. Check what comes back, show it to the person before acting on it, and never run it. With `commands` allowed, code in the folder runs with the agent's sign-in within reach, so say so before sending code you don't trust.

## Older systems

Systems without the service have nobody to own the name. Ask the bus to start it first, and hide the feature if that fails.
