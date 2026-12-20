# Changelog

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

