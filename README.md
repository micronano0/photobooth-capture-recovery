# Photobooth Capture Recovery 0.1.2

**Keep your collage alive, even when a photo capture fails.**

A plugin for Photobooth App 9.0.0 that allows collage sessions
to continue after a failed camera capture instead of losing
the entire collage.

## Features

- Automatic capture retries
- Configurable number of retries and retry delay
- Automatic camera recovery
- Reuse the previous successful photo
- Use a custom replacement image
- Leave the affected photo slot empty
- Manual retry, skip or abort dialog
- Configurable notification messages
- German and English user interface
- Integration with Photobooth Live Collage Preview
- Installation and uninstallation scripts
- Automatic backups and rollback

## How it works

If a photo capture fails during a collage session,
Capture Recovery attempts to recover the camera and
repeat the capture.

If the configured number of retries is exhausted,
the selected fallback action is applied.

Previously captured photos are retained.

### Fallback modes

| Mode | Behaviour |
| --- | --- |
| Replacement | Uses a configured replacement image |
| Previous | Reuses the previous successful photo |
| Empty | Leaves the affected photo slot empty |
| Manual | Displays retry, skip and abort buttons |
| Abort | Cancels the collage session |

If no previous photo or valid replacement image is
available, the affected slot remains empty.

## Requirements

- Photobooth App 9.0.0
- Linux
- Photobooth installed using pipx
- systemd user service named photobooth-app.service
- Git
- gPhoto2 or Picamera2 capture backend

The installer modifies selected Photobooth backend
and frontend files. It is not a standalone plugin
that can simply be copied into the plugins directory.

## Installation

Download and extract the release archive.

Open a terminal inside the extracted directory.

Run:

```bash
bash install.sh
```

Do not use sudo.

To check compatibility without modifying files:

```bash
bash install.sh --dry-run
```

The installer creates backups of the original files
and restarts Photobooth automatically.

Clear the browser cache after installation.
A full browser restart is recommended for kiosk systems.

## Configuration

Open the Photobooth administration interface and
select **Capture Recovery**.

The plugin is disabled by default on a fresh installation.

Enable the plugin and configure:

- Automatic retries
- Retry delay
- Notifications
- Fallback mode
- Replacement image, if required

Notification messages can be customized individually.

A null value uses the automatic language default.
An empty string disables the corresponding message.

## Live Collage Preview

Capture Recovery supports integration with:

[Photobooth Live Collage Preview](https://github.com/micronano0/photobooth-live-collage-preview)

If Live Collage Preview is already installed,
the installer applies the required compatibility patch.

The live collage preview can then represent captured,
reused, replacement and empty photo slots.

When using both plugins, install Live Collage Preview first.

Uninstall Capture Recovery before uninstalling or
updating Live Collage Preview.

## Uninstallation

Run from the extracted release directory:

```bash
bash uninstall.sh
```

The original Photobooth files are restored.

The plugin configuration and backups are retained.

Clear the browser cache after uninstallation.

## Compatibility and testing

Developed and tested with Photobooth App 9.0.0.

Test environments:

| System | Camera configuration |
| --- | --- |
| Debian x86-64, Python 3.11 | Canon EOS 1000D, gPhoto2 |
| Raspberry Pi 4, Debian ARM64, Python 3.13 | Raspberry Pi Camera Module 3 and Canon EOS 1000D |

Validation:

- 117 automated tests passed
- Practical collage recovery tests
- Automatic retry and fallback tests
- Camera disconnection and reconnection tests on Raspberry Pi
- Live Collage Preview integration tests
- Complete release installation, uninstallation and
  reinstallation tested on Debian x86-64

## Important notes

- This release targets Photobooth App 9.0.0 only.
- Other Photobooth versions are not supported.
- Capture Recovery currently focuses on collage sessions.
- Other capture backends have not been validated.
- Camera recovery requires the camera to become available again.
- Recovery behaviour may depend on camera hardware and drivers.
- Locally modified Photobooth installations may require
  additional compatibility work.
- The installer refuses unsupported merge conflicts.
- Uninstall Capture Recovery before updating Photobooth.
- Test the plugin before using it at an important event.

## Documentation

- [German manual](docs/Handbuch-DE.md)
- [English manual](docs/Manual-EN.md)
- [Changelog](CHANGELOG.md)

## License

MIT License.

This project is an independent community extension
for Photobooth App.


---

### Compatibility and testing

Version 0.1.1 has been validated against an unmodified
Photobooth App 9.0.0 installation obtained from PyPI.

- 117 automated tests passed.
- All 10 practical tests on the original installation passed.
- Installation, uninstallation and reinstallation successful.
- All nine modified original files restored byte-for-byte
  after uninstallation.
- Plugin configuration retained after uninstallation.
- Normal single-image and collage operation verified
  with Capture Recovery disabled.
- Automatic retries, empty-slot fallback and manual
  recovery verified with a Canon EOS 1000D.
- No additional plugins required.

Tested environments:

| Environment | Validation |
| --- | --- |
| Debian x86-64, Python 3.11 | Original Photobooth 9.0.0, version 0.1.1 |
| Debian x86-64, Python 3.11 | Customized installation, version 0.1.0 |
| Raspberry Pi 4, Debian ARM64, Python 3.13 | Customized installation, version 0.1.0 |

The complete version 0.1.0 release installation cycle was
successfully tested on both Debian x86-64 and Raspberry Pi.

Version 0.1.1 retains the existing compatibility patches.
The original-system test used an isolated installation
and the installer redirected to its separate service.

Other camera models and environments may require
additional testing.


## Version 0.1.2 - Compatibility with multiple plugins

Version 0.1.2 improves the modular integration of Capture Recovery
into the original Photobooth App 9.0.0 administration interface.

The installer preserves the administration menu entries and
integration code of the other supported plugins.

Tested installation order:

1. OverlayAnalyzer 1.0.1
2. Designer 0.12.3
3. Live Collage 1.0.1
4. Capture Recovery 0.1.2

All plugins are independent extensions.

All six additional automated frontend compatibility tests passed.

All twelve combined practical tests passed, including normal
single-image capture, collage capture, live collage preview,
induced capture failure, recovery and subsequent normal operation.

After uninstalling all four plugins in reverse order, all twelve
affected Photobooth program files were restored byte-for-byte.

Other installation and uninstallation orders have not been
explicitly tested.

Unsupported frontend modifications may still prevent installation.

### Updating Capture Recovery

Uninstall the previous version using its corresponding
uninstallation script before installing version 0.1.2.

Capture Recovery must be uninstalled before removing or updating
Live Collage Preview when both plugins are installed.

Observe the tested reverse uninstallation order.

Clear the browser cache and restart the browser after installation,
uninstallation or updating.

Existing configuration files are retained.

### Test environment

Version 0.1.2 was tested with official Photobooth App 9.0.0
on Debian x86-64, Python 3.11.2 and Canon EOS 1000D.

The isolated test installation used a redirected Python installer.

Previous Raspberry Pi tests refer to version 0.1.0.
Version 0.1.2 has not yet been retested on ARM64.
