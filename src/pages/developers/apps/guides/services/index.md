---
title: 'Services guide | Oculus Desktop'
description: 'Ship a background service with a Flatpak app on Oculus Desktop: the policy file, permissions, schedules, approval and signing.'
section: appdev
h1: 'Services'
lead: 'Run part of your app outside the sandbox, with only the access the person approves.'
back: /developers/apps/guides/
---

A Flatpak app can't normally install anything outside its sandbox. On Oculus Desktop, an app can also ship **services**: programs the computer runs for it, in the background, on a schedule or when the app asks. Services can ask to run specific things as administrator. People see the whole list before they allow it.

**Try the sandbox and [portals](../../platform/#portals) first.** A service is for what they can't do.

<div class="callout" markdown="1">
Services work only on Oculus Desktop, and only when the app is installed from Oculus Software. An app with services is always installed for everyone on the computer, though each person still allows what runs as them.
</div>

[TOC]

## How it works {: #how }

```text
your app (sandbox) ──D-Bus──▶ your service (sandbox) ──D-Bus──▶ Oculus (root) ──▶ one declared action
```

- Your app talks only to its own services.
- Your service runs with no capabilities and, unless you ask, no home folder and no network.
- Anything that needs administrator rights is an **action** you declare in advance. A **policy** groups actions, describes them in one sentence and says whether the person must enter a password.

## What the app ships {: #files }

| Path in the app | What it is |
|---|---|
| `share/oculus-service/policy.ini` | Services, policies and actions |
| `libexec/` or `bin/` | The programs the policy names |

You don't write systemd units, D-Bus policy or polkit files. The computer generates them.

Programs run on the computer, **not in your Flatpak runtime**. They can't use libraries you bundle. Scripts use the computer's own interpreters. A compiled program may link only to glibc, `libstdc++`, GLib, GObject, GIO and JSON-GLib.

## An example {: #example }

This app shows how much space your home folder uses. The sandbox can't read your home folder, so a service asks for one action. That action runs as administrator, so an administrator approves the install.

### policy.ini

```ini
[Manifest]
App=com.example.DiskUse

[Service manager]
Type=user
Activation=dbus
Exec=libexec/diskuse-manager
Policies=measure;

[Policy measure]
Description=See how much space your home folder uses
Auth=yes
Actions=measure;

[Action measure]
Command=/usr/bin/du;--summarize;--block-size=1;{caller.home}
Capabilities=CAP_DAC_READ_SEARCH
```

### The service

`libexec/diskuse-manager` serves the app, and checks that it is the app calling:

```python
#!/usr/bin/python3 -I
from gi.repository import Gio, GLib

NAME = "com.oculusdesktop.Services.com.example.DiskUse.manager"
XML = """<node><interface name="com.example.DiskUse">
  <method name="GetUsage"><arg type="t" direction="out"/></method>
</interface></node>"""
HOST = ("com.oculusdesktop.AppServices", "/com/oculusdesktop/AppServices", "com.oculusdesktop.AppServices")

session = Gio.bus_get_sync(Gio.BusType.SESSION)
system = Gio.bus_get_sync(Gio.BusType.SYSTEM)


def host(method, arguments, reply):
    # No time limit: the person may be typing a password
    return system.call_sync(*HOST, method, arguments, GLib.VariantType(reply),
                            Gio.DBusCallFlags.ALLOW_INTERACTIVE_AUTHORIZATION, GLib.MAXINT32, None).unpack()


def call(connection, sender, path, interface, method, parameters, invocation):
    pid = session.call_sync("org.freedesktop.DBus", "/org/freedesktop/DBus", "org.freedesktop.DBus",
                            "GetConnectionUnixProcessID", GLib.Variant("(s)", (sender,)),
                            GLib.VariantType("(u)"), Gio.DBusCallFlags.NONE, -1, None).unpack()[0]
    if not host("IsOwnApp", GLib.Variant("(u)", (pid,)), "(b)")[0]:
        invocation.return_dbus_error("com.example.DiskUse.Error.NotAllowed", "Only the app may ask this")
        return
    status, output = host("RunAction", GLib.Variant("(sa{ss}s)", ("measure", {}, "")), "(is)")
    if status != 0:
        invocation.return_dbus_error("com.example.DiskUse.Error.Failed", output.strip())
        return
    invocation.return_value(GLib.Variant("(t)", (int(output.split()[0]),)))


session.register_object("/com/example/DiskUse", Gio.DBusNodeInfo.new_for_xml(XML).interfaces[0], call)
Gio.bus_own_name_on_connection(session, NAME, Gio.BusNameOwnerFlags.NONE, None, None)
GLib.MainLoop().run()
```

A service started on demand should also quit after a while without calls.

### The manifest and build

Give the app access to its own service, and nothing else:

```yaml
finish-args:
  - --talk-name=com.oculusdesktop.Services.com.example.DiskUse.manager
```

```meson
install_data('policy.ini', install_dir: get_option('datadir') / 'oculus-service')
install_data('diskuse-manager', install_dir: get_option('libexecdir'), install_mode: 'rwxr-xr-x')
```

The app then calls `GetUsage` like any D-Bus method, on `/com/example/DiskUse`.

## Policy reference {: #reference }

### [Manifest] {: #manifest }

`App` is required and must be your app ID. `OSVersion` is optional.

### [Service name] {: #service }

Its bus name is `com.oculusdesktop.Services.<app-id>.<name>`.

| Key | Values |
|---|---|
| `Type` | `user` (runs as the person) or `system` (runs as its own account) |
| `Activation` | `dbus`, `timer`, `socket`, `persistent`; more than one is allowed |
| `Exec` | Program in `libexec/` or `bin/`, then arguments, separated by `;`. `{schedule}` is the timer that fired. |
| `Home` | `none` (default), `read-only` or `read-write`. User services only. |
| `Network` | `yes` or `no` (default) |
| `Talk`, `SystemTalk` | Other names it may call. systemd, the bus itself and Flatpak are refused. |
| `Policies` | The policies whose actions it may run |
| `ListenStream`, `ListenDatagram` | For `socket`: a socket name, or a port (1024 or above, needs `Network=yes`) |

A service can keep data in `$STATE_DIRECTORY`, which your app's services share.

### [Policy name] {: #policy }

| Key | Values |
|---|---|
| `Description` | One sentence, up to 200 characters. People read it before installing, and in the password prompt. Translate it with `Description[de]=` and so on. |
| `Auth` | `yes` (no password), `auth_self`, `auth_self_keep` or `auth_admin` |
| `Actions` | Actions this policy allows. Every action needs a policy. |

### [Action name] {: #action }

| Key | Values |
|---|---|
| `Command` | A program in `/usr/bin` or `/usr/sbin` and its arguments, separated by `;`. Shells, interpreters and programs that run other programs are refused. |
| `Helper`, `Arguments` | Or: a program your app ships, and its arguments |
| `Capabilities` | `CAP_SYS_ADMIN`, `CAP_DAC_OVERRIDE`, `CAP_DAC_READ_SEARCH`, `CAP_FOWNER`, `CAP_CHOWN`, `CAP_SETUID`, `CAP_SETGID`, `CAP_NET_ADMIN`, `CAP_NET_BIND_SERVICE` |
| `Write` | What it may change: full paths, `{store}` or `{caller.home}` |
| `As` | `caller` runs it as the person, with no capabilities |
| `HostMounts` | `yes` if it makes a mount that others must see. This removes the path limits. |
| `When` | `now` (default), `boot` (at the next start) or `uninstall` |

Arguments can use `{caller.uid}`, `{caller.user}`, `{caller.home}`, `{store}` (a folder only administrators can read, one per app and person), `{id:name}` (letters, digits, `.`, `_`, `-`) and `{path:name}` (a relative path without `..`). The service supplies `name` values in `RunAction`; each stays a single argument.

**Check every value again in a helper,** and don't follow links out of a folder a person can write to. A helper with `CAP_SYS_ADMIN` or host mounts is effectively root.

A helper reads `OCULUS_CALLER_UID`, `OCULUS_CALLER_USER`, `OCULUS_CALLER_HOME` and `OCULUS_STORE` from its environment.

## Schedules {: #schedules }

A service with `Activation=timer` can have any number of named schedules:

```ini
[Timer snapshot.daily]
OnCalendar=daily
Persistent=yes
Enabled=no
```

`OnCalendar`, `Cron` and `AfterStart` each take a list. `Persistent=yes` runs a missed one later. Set `UserEditable=no` to fix a schedule.

A system service's schedule applies to the whole computer, so changing it asks for an administrator's password. To ask for less, set `ScheduleAuth=` in its `[Service]` group (the same values as `Auth`); people are told before installing.

Your app can change its own schedules. Add `--talk-name=com.oculusdesktop.AppSchedules` and use the interface of the same name on `/com/oculusdesktop/AppSchedules`:

| Method | Arguments |
|---|---|
| `List` | Returns JSON |
| `Set` | service, schedule, calendar expressions, cron expressions, delays, enabled |
| `Remove` | service, schedule |
| `GetNextRuns` | Returns JSON: when each schedule fires next |

An app can have 32 schedules, and none may fire more than once a minute.

## What people approve {: #approval }

Software lists your policy descriptions and what the services may do before installing. Some lines are worked out from the policy, so you can't reword them: for example **Runs its own program as administrator**.

| Your app has | Who approves |
|---|---|
| Only user services, with no administrator actions | The person, with their own password |
| Any administrator action or system service | An administrator |

On a supervised account, a parent approves and sees the same list.

Each person on the computer allows user services for themselves. Until then they don't run for that account, and the app's page in Software offers **Allow…**. Make your app say so when it can't reach its service.

**Asking for more in an update needs approval again.** Until then the old version stays installed. Asking for less installs without asking, so keep the list short. The review marks each line that is **New** or **Changed**.

These apps can't be installed from a downloaded file or link, or from another source.

## Check and publish {: #publish }

Check the policy against a built app's `files` folder:

```bash
oculus-app-access facts com.example.DiskUse build-dir/files
```

It prints what people will be told, or what is wrong. Services can't be installed from your own build: the computer accepts only apps signed by Oculus. Test your programs on their own, and in a throwaway virtual machine if you need the whole path.

To publish, the app's entry in [`apps/apps.yml`](https://github.com/oculus-desktop/flatpak-remote/blob/main/apps/apps.yml) sets `host_service: true`. We build the app and sign the policy and its programs, after a review that is repeated [whenever they change](../../publish/#services). They must be produced by the build: files downloaded at install time (`extra-data`) can't be services. See [Get listed](../../publish/#services).
