# Photobooth Capture Recovery

## User Manual

Version 0.2.1
December 27, 2026
Compatible with Photobooth App 9.0.0

---

## 1. Introduction

Photobooth Capture Recovery is an extension for
Photobooth App.

When a camera capture fails during a collage session,
the entire collage no longer needs to be discarded.

The plugin provides automatic retries, camera recovery
and configurable fallback actions.

Previously captured photos are retained.

## 2. Features

- Single-image capture recovery
- Independent single-image and collage settings
- Separate activation switches
- Improved WebSocket LiveView recovery
- Automatic configuration migration

- Automatic retries of failed captures
- Configurable number of retries
- Configurable retry delay
- Automatic camera recovery
- Previous photo reuse
- Custom replacement images
- Empty photo slots
- Manual recovery dialog
- Individually configurable notifications
- German and English user interface
- Photobooth Live Collage Preview integration

## 3. Requirements

- Photobooth App 9.0.0
- Linux
- Photobooth installed using pipx
- systemd user service photobooth-app.service
- Git
- gPhoto2 or Picamera2 capture backend

If Git is not installed:

```bash
sudo apt install git
```

Other Photobooth versions are not supported by this
plugin release.

## 4. Installation

### 4.1 Preparation

Download and extract the release archive.

Open a terminal inside the extracted directory.

Make sure no photo session is running.

### 4.2 Compatibility check

Optionally perform a dry run:

```bash
bash install.sh --dry-run
```

The installer prepares the required modifications
without changing the Photobooth installation.

### 4.3 Install the plugin

```bash
bash install.sh
```

Do not run the installer with sudo.

The installer automatically detects Photobooth,
backs up the affected original files, installs the
plugin and restarts Photobooth.

The plugin is disabled by default on a fresh installation.

### 4.4 Browser cache

Clear the browser cache after installation.

For kiosk systems, a complete browser restart after
clearing the cache is recommended.

Restarting Photobooth alone may not be sufficient
because the browser can retain older JavaScript files.

## 5. Configuration

Open the Photobooth administration interface.

Example:

http://localhost:8000/#/admin

Select Capture Recovery.

### 5.1 General settings

| Setting | Default |
| --- | --- |
| Plugin enabled | No |

Enable the plugin and save the settings.

### 5.2 Single Image and Collage

The administration interface contains four sections:

- General
- Single Image
- Collage
- Notifications

Enable the master switch and the desired capture type.

On a fresh installation, the master switch and
single-image recovery are disabled by default.
Collage recovery is enabled within its own settings.

Each capture type has independent retry, delay,
notification and fallback settings.

### 5.3 Automatic retries

| Setting | Default | Range |
| --- | --- | --- |
| Automatic retries | 2 | 0 to 10 |
| Retry delay | 2 seconds | 0 to 30 seconds |
| Show notifications | Yes | Yes / No |

The number of retries refers to additional attempts
after the initial failed capture.

With two retries, up to three capture attempts per
photo slot are possible.

With zero retries, the configured fallback action
is applied immediately.

An automatic retry may be skipped if the camera
state does not allow a safe retry.

## 6. Fallback actions

### Single Image

After automatic retries are exhausted, two fallback
modes are available:

- Manual: Retry or Abort dialog.
- Abort: Automatically terminate the photo session.

Single-image sessions do not support skipping,
replacement images or previous photo reuse.

Manual retry resets the retry counter.

### Collage

The following existing fallback modes apply
to collage sessions only.

When no further automatic retries are possible,
the configured fallback action is applied.

### 6.1 Replacement image

A previously selected image is inserted into the
collage instead of the failed capture.

The replacement image must be available through
the Photobooth file selection interface.

If no valid replacement image is available,
the affected slot remains empty.

### 6.2 Previous photo

The last successfully captured photo is reused.

The original photo is retained.

If the first capture fails and no previous photo
is available, the affected slot remains empty.

### 6.3 Empty photo slot

The failed photo slot is skipped.

Underlying collage design elements remain visible
according to the template.

The remaining captures continue.

### 6.4 Manual recovery

A dialog provides three options:

- Retry
- Skip
- Abort

Retry starts another capture attempt with a reset
retry counter.

Skip leaves the affected photo slot empty.

Abort terminates the current collage session.

This is the default fallback mode.

### 6.5 Abort

The current collage session is terminated when
no further automatic retries are possible.

## 7. Notifications

Notification visibility can be configured independently
for single-image and collage sessions.
Custom notification texts are shared.

Individual notification messages can be configured
for different events.

| Event | Meaning |
| --- | --- |
| Retry | Capture is being repeated |
| Previous photo | Previous photo is being reused |
| Replacement | Replacement image is being used |
| Empty slot | Photo slot remains empty |
| Camera recovery | Camera is being prepared |
| Manual recovery | User decision required |
| Abort | Photo session is being aborted |

Three options are available for each message:

- Automatic language-specific default
- Custom notification text
- Empty text to disable the corresponding message

The reset control restores the automatic default text.

The manual decision dialog remains necessary even
if its additional message is disabled.

## 8. Configuration examples

### 8.1 Unattended event

- Automatic retries: 2
- Retry delay: 2 seconds
- Fallback: Previous photo
- Notifications: Enabled

Goal: Complete as many collages as possible without
user intervention.

### 8.2 Custom replacement image

- Automatic retries: 2
- Retry delay: 2 seconds
- Fallback: Replacement image
- Replacement image: Event logo or custom graphic

Goal: Provide a deliberately designed substitute
for missing photos.

### 8.3 Maximum user control

- Automatic retries: 1
- Retry delay: 2 seconds
- Fallback: Manual

Goal: Allow the user to decide whether to repeat
or skip a failed capture.

### 8.4 No automatic retries

- Automatic retries: 0
- Fallback: Empty photo slot

Goal: Continue the collage as quickly as possible.

## 9. Camera recovery

For supported cameras, the plugin can attempt to
restore an operational camera state after a failure.

It checks whether previous capture operations have
finished and whether the camera is ready again.

If a USB camera is disconnected, it must be
reconnected or switched on again.

Recovery depends on the camera, its driver and
the type of failure.

The plugin cannot repair a permanently disconnected
or defective camera.

Additional mechanical camera activity was occasionally
observed on the tested Canon EOS 1000D after USB
reconnection.

### 9.1 LiveView recovery

During detected camera recovery, WebSocket LiveView
can wait for new camera frames.

The additional waiting period is nominally 15 seconds.
An ongoing frame request may extend this period.

Successful recovery should avoid the original red
LiveView error notification.

The original error handling remains intended for
persistent camera failures.

## 10. Live Collage Preview

Capture Recovery supports integration with
Photobooth Live Collage Preview.

Project:

https://github.com/micronano0/photobooth-live-collage-preview

Recommended installation order:

1. Install Live Collage Preview.
2. Install Capture Recovery.

Capture Recovery automatically detects an existing
Live Collage Preview installation and applies the
required compatibility patch.

The preview can then represent reused photos,
replacement images and empty photo slots.

Uninstall Capture Recovery before updating or
uninstalling Live Collage Preview.

## 11. Uninstallation

From the extracted release directory, run:

```bash
bash uninstall.sh
```

The original Photobooth files are restored.

The plugin configuration and backups are retained.

Photobooth is restarted automatically.

Clear the browser cache afterwards.

## 12. Updates

### Updating Capture Recovery

Uninstall the previous plugin version using its
original uninstall script.

Then install version 0.2.1.

Existing collage settings are automatically migrated.

Back up your configuration before downgrading.
Older versions may discard newer settings when saving.

### Updating Photobooth

Before updating Photobooth App:

1. Uninstall Capture Recovery.
2. Update Photobooth.
3. Check compatibility with the new version.
4. Install a compatible Capture Recovery release.

This plugin version must not be installed on
other Photobooth versions.

## 13. Troubleshooting

### Plugin is missing from the administration interface

- Clear the browser cache.
- Restart the browser.
- Check the Photobooth service status.

```bash
systemctl --user status photobooth-app.service
```

### Plugin does not react to capture failures

- Check whether the plugin is enabled.
- Check whether recovery is enabled for the capture type.
- Check the camera backend.
- Save the configuration.

### Camera recovery fails

- Check the camera power supply.
- Check the USB connection.
- Switch the camera on again.
- Check whether the operating system detects the camera.

For USB cameras:

```bash
lsusb
```

If the camera does not become available again,
restarting Photobooth may be necessary.

```bash
systemctl --user restart photobooth-app.service
```

### Installer reports a conflict

The installer may refuse installation if local
modifications cannot be merged unambiguously with
the required plugin changes.

Do not manually overwrite files in this situation.

Keep the error message for compatibility analysis.

### Check the logs

```bash
journalctl --user -u photobooth-app.service -n 100 --no-pager
```

If the systemd journal is unavailable, Photobooth
logs are usually located in the log directory
inside the Photobooth data directory.

## 14. Backups and configuration

Installer backups are located in:

```text
<Photobooth-data-directory>/plugin-backups/photoboothcapturerecovery/
```

The plugin configuration is located in:

```text
<Photobooth-data-directory>/config/photoboothcapturerecovery.json
```

Backups and configuration are retained during
uninstallation.

## 15. Tested systems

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

## 16. Limitations

- Photobooth App 9.0.0 only
- Recovery supports single-image and collage sessions
- Other camera backends have not been validated
- Camera recovery depends on hardware
- Local modifications may cause compatibility conflicts

Test the plugin with your own hardware before
using it at an important event.

## 17. License

MIT License.

Photobooth Capture Recovery is an independent
community extension for Photobooth App.



---

## 18. Version 0.2.0 validation

Tested on Debian x86-64, Python 3.11,
Photobooth App 9.0.0 and Canon EOS 1000D.

- 12 automated single-image regression tests passed.
- Automatic retry practically verified.
- Manual retry and abort practically verified.
- Automatic abort practically verified.
- Configuration migration and independent settings tested.
- Python and JavaScript syntax checks passed.
- LiveView recovery confirmed in practical testing.
- Installation and uninstallation tested in isolation.

The results in section 15 refer to earlier releases.

### Remaining test limitations

A complete collage regression test was not repeated
after the final configuration and LiveView changes.

Permanent camera failure was not practically retested
with the final LiveView patch.

Version 0.2.0 has not yet been tested on Raspberry Pi.

Forced installer rollback has not yet been practically tested.

## 19. Kiosk systems

The installer detects a previously active systemd user
service named photobooth-kiosk.service and starts it
again after restarting Photobooth.

An inactive or missing kiosk service is not started.

Other kiosk configurations may require a manual restart.

Clearing the browser cache is still recommended.

---

## 20. Production installation

Version 0.2.0 was successfully installed on a customized
production Photobooth App 9.0.0 installation on Debian
x86-64 with Python 3.11.

- Upgrade from version 0.1.2 successful.
- Automatic kiosk restoration verified.
- Photobooth web interface available.
- Rclone RC interface remains operational.
- No failed systemd services.

### Manual browser cache clearing

Manual browser cache clearing may be required after
upgrading, even after an automatic kiosk restart.

If English and German labels are mixed, clear the
browser cache manually and reload the page.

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
