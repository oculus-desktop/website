---
title: 'Containers and local services | Oculus Desktop'
description: 'Rootless Podman with docker commands, Toolbox, local databases and local HTTPS on Oculus Desktop.'
section: developers
h1: 'Containers and local services'
lead: 'Containers without a root daemon, and local services in one command.'
---

## Podman and <code>docker</code>

Podman runs containers as you, without a root service. The <code>docker</code> and compose commands work against it, and tools such as Testcontainers find it. It is Podman, not Docker Engine, so a few features differ.

## Toolbox

A toolbox is a normal Fedora environment where you can install packages freely, with your home folder available. The first one you create comes with compilers and debuggers.

```
toolbox create
toolbox enter
```

## Local services

Start a database or a test mail server:

```
oculus-dev up postgres redis mailpit minio
oculus-dev list
oculus-dev down redis
```

## Local HTTPS

Give a local app a real HTTPS address:

```
oculus-dev proxy
oculus-dev route myapp 3000
```

Then open <code>https://myapp.localhost</code>. The certificate comes from a certificate authority your computer made for itself; see [Security](/security/).
