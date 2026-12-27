# Photobooth Capture Recovery

**Keep your photo session alive, even when a camera capture fails.**

Version 0.2.1

A plugin for Photobooth App 9.0.0 providing automatic
camera recovery and configurable error handling for
single-image and collage sessions.

## Features

- Single-image capture recovery
- Independent single-image and collage settings
- Separate activation switches for both capture types
- Improved WebSocket LiveView recovery
- Automatic migration of previous configurations
- Restoration of a previously active systemd kiosk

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

Single-image sessions support automatic retries,
manual retry and abort. Replacement images, previous
photos and empty slots are available for collages only.

During tracked camera recovery, WebSocket LiveView
can wait for the camera instead of immediately
displaying the original stream error.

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

## Upgrading from an earlier release

Uninstall the previous version using its own uninstall
script before installing version 0.2.1.

Existing collage retry and fallback settings are migrated
automatically. Single-image recovery is disabled by default.

Keep a backup of your configuration before downgrading.
Older versions do not support independent activation
switches and may discard newer settings when saving.

## Configuration

Open the Photobooth administration interface and
select **Capture Recovery**.

The plugin is disabled by default on a fresh installation.

The administration interface contains four sections:

- General
- Single Image
- Collage
- Notifications

Enable the master switch and the desired capture type.
Each capture type has independent retry, delay,
notification and fallback settings.

Configure:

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

Historical validation of earlier releases:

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
- Recovery supports single-image and collage sessions.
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



---

## Version 0.2.0 validation

Tested on Debian x86-64, Python 3.11,
Photobooth App 9.0.0 and Canon EOS 1000D.

- 12 automated single-image regression tests passed.
- Python and JavaScript syntax checks passed.
- Automatic single-image retry tested successfully.
- Manual retry and abort tested successfully.
- Automatic abort tested successfully.
- Configuration migration and round-trip checks passed.
- Independent capture-type settings verified by model tests.
- WebSocket LiveView recovery confirmed in practical testing.
- Installation and uninstallation tested in an isolated system.

### Remaining test limitations

- No repeated full collage test after the final configuration
  and LiveView changes.
- Permanent camera failure after the final LiveView change
  has not been practically tested.
- Version 0.2.0 has not yet been validated on Raspberry Pi.
- Forced installer rollback has not yet been practically tested.
- Historical test counts refer to earlier releases.

---

## Production validation

Version 0.2.0 was successfully installed on a customized
production Photobooth App 9.0.0 installation on Debian
x86-64 with Python 3.11.

- Upgrade from Capture Recovery 0.1.2 successful.
- Automatic restoration of the active kiosk verified.
- Photobooth web interface available.
- Existing Rclone Recovery RC interface operational.
- No failed systemd services.

### Browser cache

Manual browser cache clearing may be required after
upgrading, even if the kiosk restarts automatically.

If the administration interface displays a mixture of
English and German labels, clear the browser cache
manually and reload the page.

See the version 0.2.1 validation results below.

---
## Version 0.2.1 - Raspberry Pi compatibility

Version 0.2.1 is a maintenance release for Photobooth App 9.0.0.

### Changes

- Restored the missing AdminConfigPage compatibility variant
  for customized Raspberry Pi installations.
- Preserved existing Overlay Analyzer, Designer and Live Collage
  Preview integrations.
- Retained the recovery implementation of version 0.2.0.

### Raspberry Pi validation

Test environment:

- Raspberry Pi 4B, ARM64
- Debian 13.8
- Python 3.13.5
- Photobooth App 9.0.0
- GPhoto2 camera backend

Successfully verified:

- Upgrade from Capture Recovery 0.1.2 after uninstalling it.
- Installation and uninstallation.
- Exact restoration of the original customized admin asset.
- Reinstallation with unchanged plugin settings.
- Configuration migration and admin interface.
- Normal single-image capture.
- Recovery from an actual camera capture failure.
- Camera release and reinitialization.
- Automatic retry and successful image capture.
- Subsequent successful single-image capture.
- Preservation of all five Rclone Recovery files.
- Active Photobooth and kiosk services.
- No failed systemd units.
- JavaScript, Python and shell syntax checks on chrimibox.

### Remaining limitations

- The practical collage regression test on Raspberry Pi was skipped.
- Picamera2 failure recovery was not validated in this test.
- Forced installer rollback was not tested.
- Compatibility with other customized installations is not guaranteed.

Uninstall the previously installed Capture Recovery version
before installing version 0.2.1. Back up the configuration
before upgrading.

If the admin interface displays outdated labels, clear the
browser cache and reload the page.
