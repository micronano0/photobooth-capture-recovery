# Changelog

## 0.2.1 - 2026-12-27

### Fixed

- Restored missing compatibility variant for customized
  Raspberry Pi admin frontend installations.

### Verified

- Raspberry Pi 4B, Debian 13.8, ARM64, Python 3.13.5.
- Upgrade, installation, uninstallation and reinstallation.
- Actual GPhoto2 capture failure and successful automatic recovery.
- Configuration preservation and unchanged Rclone Recovery files.
- JavaScript, Python and shell syntax checks.

### Notes

- No changes to the recovery implementation of version 0.2.0.
- Practical Raspberry Pi collage regression and Picamera2 failure
  recovery tests remain open.
- Uninstall the previous version before installing this release.

## 0.2.0 - 2026-12-27

### Added

- Single-image capture recovery.
- Automatic and manual single-image retries.
- Manual and automatic single-image abort.
- Independent activation and retry settings for both capture types.
- Unified administration pages for Single Image and Collage.
- Automatic migration of legacy configuration settings.
- Legacy configuration fields restored during uninstallation.
- WebSocket LiveView recovery waiting period.
- Restoration of a previously active production kiosk.
- 12 automated single-image regression tests.

### Improved

- Manual recovery dialog adapts to the capture type.
- Single-image sessions cannot skip a failed photo.
- Notification settings are independent for each capture type.
- Temporary camera recovery no longer immediately triggers
  the original LiveView error in the tested scenario.
- WebSocket disconnect handling.
- German and English administration translations.

### Validation

- Production upgrade from 0.1.2 verified.
- Automatic production kiosk restoration verified.
- Manual browser cache clearing may be required after upgrading.

- Single-image practical tests passed on Debian x86-64
  with Canon EOS 1000D.
- Automatic retry, manual retry and abort verified.
- Successful LiveView recovery confirmed in application logs.
- Configuration migration checks passed.
- Python and JavaScript syntax checks passed.

### Upgrade

Uninstall the previous version with its original uninstall
script before installing version 0.2.0.

Existing collage settings are migrated automatically.
Single-image recovery is disabled by default.

### Known limitations

- Final collage regression test was not repeated.
- Permanent camera failure was not practically retested.
- Raspberry Pi validation of version 0.2.0 remains open.
- Forced installer rollback has not yet been practically tested.
- Older versions may discard newer configuration fields.


## 0.1.1 - 2026-12-20

### Compatibility

- Added support for unmodified Photobooth App 9.0.0
  installations from PyPI.
- Added SHA256-based frontend compatibility variants.
- Added SHA256-based backend compatibility variants.
- Preserved original gPhoto2 capture-error handling
  when Capture Recovery is disabled on the original installation.
- Retained compatibility patches for existing customized installations.
- Removed dependencies on unrelated frontend modifications
  from the original-system compatibility variants.

### Validation

- 117 automated tests passed.
- All 10 practical original-system tests passed.
- Successful installation, uninstallation and reinstallation.
- Byte-for-byte restoration of all nine original files.
- Plugin configuration preserved after uninstallation.
- Updated English and German documentation.

### Upgrade

Uninstall version 0.1.0 using its original uninstall script
before installing version 0.1.1.

Existing Capture Recovery settings are retained.

Clear the browser cache after upgrading.


## 0.1.0 - 2026-12-20

Initial release.

### Added

- Recovery of failed collage captures
- Automatic capture retries with configurable delay
- Configurable fallback actions
- Previous photo reuse
- Custom replacement images
- Empty photo slots
- Manual retry, skip and abort dialog
- Camera request tracking and recovery readiness checks
- gPhoto2 and Picamera2 backend integration
- Camera resource recovery after disconnection
- German and English notification messages
- Custom notification texts
- Capture Recovery administration settings
- Live Collage Preview compatibility
- Installation and uninstallation scripts
- Installation dry-run support
- Original file backups and checksums
- Installation rollback
- Compatibility handling for supported local modifications

### Validation

- 113 automated tests passed
- Practical testing on Debian x86-64 and Raspberry Pi 4
- Complete release installation cycle tested on Debian x86-64

### Known limitations

- Photobooth App 9.0.0 only
- Recovery currently limited to collage sessions
- Other camera backends have not been validated
- Final release installer not yet tested on Raspberry Pi
- Camera reconnection may cause additional mechanical
  camera activity during the first recovery attempt
- Unsupported local source modifications may prevent
  installation or uninstallation

