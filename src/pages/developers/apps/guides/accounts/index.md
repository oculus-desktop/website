---
title: 'Accounts guide | Oculus Desktop'
description: "Get a token for the person's Oculus Desktop account through Online Accounts: the permission, the D-Bus call, approval and errors."
section: appdev
h1: 'Oculus Desktop accounts'
lead: 'Ask Online Accounts for a token of your own.'
back: /developers/apps/guides/
---

A person adds their Oculus Desktop account once, in **System Settings → Online Accounts**. Your app can then ask for an access token for it, without showing a sign-in page of its own.

The token is **made for your app**. Online Accounts never hands out its own: it exchanges it for one issued to the app that asks. It works out which app that is from the system, so there is nothing for you to pass.

[TOC]

## Permission {: #permission }

Add this to your Flatpak manifest:

```yaml
finish-args:
  - --talk-name=org.gnome.OnlineAccounts
```

This lets your app reach all of Online Accounts, not only Oculus Desktop accounts. Ask for it only if you need it.

## Your app on the server {: #registration }

The authorization server, `https://accounts.oculusdesktop.com`, must know your app before it gives it a token:

- **A Flatpak app** is known by its Flatpak application ID.
- **A program built into the system image** is known by an OAuth client ID, which its desktop file names with `X-Oculus-ClientId=`.

Other programs installed on the computer are refused.

## Ask for a token {: #token }

Find the account whose `ProviderType` is `oculus`, then call `GetAccessToken` on it:

```vala
async string oculus_token () throws Error {
    var bus = yield Bus.get (BusType.SESSION);
    var reply = yield bus.call (
        "org.gnome.OnlineAccounts", "/org/gnome/OnlineAccounts",
        "org.freedesktop.DBus.ObjectManager", "GetManagedObjects",
        null, new VariantType ("(a{oa{sa{sv}}})"), DBusCallFlags.NONE, -1
    );

    var objects = reply.get_child_value (0).iterator ();
    string path;
    Variant interfaces;
    while (objects.next ("{o@a{sa{sv}}}", out path, out interfaces)) {
        var account = interfaces.lookup_value ("org.gnome.OnlineAccounts.Account", null);
        var type = account?.lookup_value ("ProviderType", VariantType.STRING);
        if (type?.get_string () != "oculus") {
            continue;
        }

        // The first time, this waits while the person allows your app
        var token = yield bus.call (
            "org.gnome.OnlineAccounts", path,
            "org.gnome.OnlineAccounts.OAuth2Based", "GetAccessToken",
            null, new VariantType ("(si)"), DBusCallFlags.NONE, 11 * 60 * 1000
        );
        return token.get_child_value (0).get_string ();
    }

    throw new IOError.NOT_FOUND ("No Oculus Desktop account");
}
```

The reply also holds the number of seconds the token has left. Don't store the token: ask again when you need one. There is no refresh token for you to keep.

## Approval {: #approval }

The first time an app asks, a window opens where the person allows it, and your call waits. **Raise the D-Bus timeout**, as above: the default of 25 seconds is too short. The person has about 10 minutes. A second call made while the window is open joins the same wait.

## Errors {: #errors }

| Error | Meaning |
|---|---|
| `org.freedesktop.Goa.Error.NotAuthorized` | The person didn't allow your app, the server refused it, or the program has no client ID. Don't ask again until the person wants to. |
| `org.freedesktop.Goa.Error.Failed` | Something else went wrong, such as no network. Try again later. |
