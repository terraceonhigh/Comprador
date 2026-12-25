<p align="center">
  <img src="images/icon-palette.png" alt="Comprador's icon: a butterfly on a vine" width="128">
</p>

<h1 align="center">Comprador</h1>

<p align="center">
  <b>Your Android phone, in Finder.</b><br>
  Free and open source.
</p>

<p align="center">
  <a href="https://github.com/terraceonhigh/Comprador/releases/latest"><b>Download for Mac</b></a>
  &nbsp;·&nbsp;
  <a href="https://comprador.terrace.zone">Website</a>
  &nbsp;·&nbsp;
  <a href="https://comprador.terrace.zone/compatibility.html">What works with it</a>
</p>

<p align="center">
  <img src="images/demo-light-multi.png" alt="Two Android phones open side by side in Finder, each listed in the sidebar with its own eject button" width="720">
</p>

Plug in your phone and it shows up in Finder like any other drive. Drag files on
and off. Play a video straight from the phone without copying it first. Plug in a
second phone and you get a second drive.

There is no window to keep open, no kernel extension, no developer mode and no
subscription.

## Use it

1. [Download it](https://github.com/terraceonhigh/Comprador/releases/latest), and
   drag Comprador to Applications. It's signed and notarized by Apple, so it just opens.
2. Plug in your phone. Pull down its notifications and tap **File Transfer**.
3. It's in the Finder sidebar.

You need an Apple Silicon Mac on macOS 13 or later, and a cable that carries data.
Many charging cables don't.

## What works

| Device | |
|---|---|
| **Google Pixel, Sony Xperia** | Works. We've run it on both. |
| **Other Android phones** | Should work. Same protocol (MTP). |
| **Cameras, newer Kindles, Garmin music watches, Switch** | Should work, not yet tried by us. On a camera, choose **PC / Computer** mode. |
| **iPhone and iPad** | No. They don't speak MTP. |
| **Wi-Fi, Intel Macs** | Not today. |

The [full list](https://comprador.terrace.zone/compatibility.html) has the details,
and [this page](https://comprador.terrace.zone/compare.html) compares Comprador with
OpenMTP, MacDroid and Android File Transfer, including where it loses.

## If your phone doesn't show up

Unplug it and plug it back in. If Comprador starts while the phone is already
connected, macOS has sometimes grabbed it first, and replugging fixes that. Then check
that the phone is unlocked and set to **File Transfer**.

If the drive is there but empty, or a copy stalls, click the menu bar icon, choose
**Eject**, and replug.

## Your files stay yours

Comprador shows you the phone; it doesn't copy anything until you do. Files travel over
the cable and nowhere else. There's no cloud and no telemetry, and the server it uses
only listens to your own Mac.

To uninstall, drag the app to the Trash. It leaves no helper or daemon behind.

## Bring your own tools

It's a real volume, so anything that works on a folder works on your phone: `rsync`,
`cp`, cron, Hazel.

```sh
rsync -a "$HOME/Library/Application Support/Comprador/Volumes/Pixel-6/DCIM/" \
      "$HOME/Pictures/phone-backup/"
```

`mount | grep Comprador` tells you the path, and `diskutil unmount` ejects it cleanly.

## How it's built

```
Phone ←USB→ libmtp ←cgo→ Go bridge (Galatea, NFSv4) ←localhost→ Finder
```

A Swift menu bar app notices the phone and starts a small Go bridge. The bridge reads
the phone through [libmtp](https://github.com/libmtp/libmtp) and serves it from Galatea,
our own NFSv4 server. macOS already speaks NFS, so nothing gets added to the system.

```sh
brew install libmtp go
make dist          # or: make dist-swiftc, without full Xcode
```

- [Architecture](docs/ARCHITECTURE.md): how the parts fit, and why not ADB, macFUSE or File Provider
- [Building](docs/BUILDING.md) and [testing](docs/TESTING.md)
- [Mistakes](docs/MISTAKES.md): 41 things that went wrong and how we fixed them
- [Contributing](CONTRIBUTING.md) and the [roadmap](TODO.md)

## Thanks

The icon is by **Sofia Montjoy** ([@sojoy.scribbles](https://www.instagram.com/sojoy.scribbles/)).
Comprador began as a fork of [OpenMTP](https://github.com/ganeshrvel/openmtp) by Ganesh
Rathinavel. None of its code remains.

Comprador is free and will stay that way. If it saved you the price of another app,
there's a tip jar: Interac e-Transfer (Canada) to `terrace@terrace.zone`. It goes to
Apple's yearly developer fee and the domain.

[GPL-3.0-or-later](LICENSE). Third-party parts are listed in [NOTICES](NOTICES.md).
