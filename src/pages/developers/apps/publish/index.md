---
title: 'Get listed in Oculus Software | Oculus Desktop'
description: 'How apps get into Oculus Software: automatically from elementary AppCenter, or by submitting a packaging recipe.'
section: appdev
h1: 'Get listed in Oculus Software'
lead: 'Oculus Software shows apps from the Oculus Apps source.'
---

## Already in elementary AppCenter {: #elementary }

You don't need to do anything to be in both stores. **By default, open-source and free-of-charge apps in elementary AppCenter are rebuilt against the Oculus SDK and listed in Oculus Software.**

- We build the same commit elementary reviewed, and keep your app ID. Updates follow your AppCenter releases, usually within a few days.
- **Oculus Software has no payments.** Paid and pay-what-you-want apps with an open-source license are listed free. Add a donation link to your metadata and Software shows a Sponsor button.
- Paid apps without an open-source license aren't listed.
- We may adjust the build for Oculus. An app that doesn't build isn't listed.
- **Don't want to be listed?** [Open an issue](https://github.com/oculus-desktop/flatpak-remote/issues/new) with your app ID and we'll remove it.

## Submit directly

For apps that aren't in AppCenter, or that target Oculus specifically. Your app can be open source or proprietary. It must be free to install, because Oculus Software has no payments.

**The packaging recipe must be free and open source.** That's your manifest and the files it needs to package the app, in a public Git repository (on any host) under an open-source license. Your app's own source can stay private.

The recipe needs:

- A manifest using the Oculus runtime. Every download is listed in `sources`, with a checksum or commit.
- A metadata file (with your app's license, description, screenshots, content rating and release notes), a desktop file and an icon.
- A version tag for each release.

[Check your files](../guides/metadata/#check-them), then open a pull request adding your app to [`apps/apps.yml`](https://github.com/oculus-desktop/flatpak-remote/blob/main/apps/apps.yml):

```yaml
- {id: io.github.yourname.hello, git: "https://codeberg.org/yourname/hello.git", manifest: io.github.yourname.hello.yml, ref: release, native: true}
```

We review it by hand. After it's merged, new version tags are picked up daily. A direct entry replaces the AppCenter copy of the same app.

## Proprietary apps

- Set your license in the metadata, for example `<project_license>LicenseRef-proprietary</project_license>`.
- If we may not redistribute your binaries, use an `extra-data` source. The app is then downloaded from your server when someone installs it, and Oculus stores no copy.

## Updates

Add a `<release>` entry to your metadata and push a matching version tag.
