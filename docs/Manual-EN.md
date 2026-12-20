# Photobooth Capture Recovery

## User Manual

Version 0.1.2
December 20, 2026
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

### 5.2 Automatic retries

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
- Make sure a collage session is being used.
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
- Recovery limited to collage sessions
- Other camera backends have not been validated
- Camera recovery depends on hardware
- Local modifications may cause compatibility conflicts

Test the plugin with your own hardware before
using it at an important event.

## 17. License

MIT License.

Photobooth Capture Recovery is an independent
community extension for Photobooth App.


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
