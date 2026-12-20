# Changelog

## 0.1.2 - 2026-12-20

### Compatibility

- Improved modular administration frontend integration.
- Preserved existing menu entries of supported plugins.
- Added compatibility with OverlayAnalyzer 1.0.1,
  Designer 0.12.3 and Live Collage 1.0.1.
- Retained existing backend and frontend compatibility variants.
- Retained rejection of unsupported frontend modifications.

### Validation

- Six additional automated frontend compatibility tests passed.
- All twelve combined practical tests passed.
- Successful combined installation of all four plugins.
- Successful reverse-order uninstallation.
- Byte-identical restoration of all twelve affected
  Photobooth program files after complete uninstallation.
- Plugin configuration retained.
- Updated German and English documentation.

### Upgrade

Uninstall the previous version using its corresponding
uninstallation script before installing version 0.1.2.

Observe the tested reverse uninstallation order when
multiple plugins are installed.

Clear the browser cache and restart the browser.

Version 0.1.2 has not yet been retested on ARM64.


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

