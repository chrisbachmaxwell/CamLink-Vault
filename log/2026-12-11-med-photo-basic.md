# 2026-12-11 Med Photo Basic

Chris requested a camera-only edition without patient details. SDK 60672e7 on
claude/camera-sdk-adapter-pattern-4pj5r8 adds a separate local browser UI,
a Mac launcher and docs/BASIC.md. The instructions specified this branch.
GitHub main has diverged. No main integration, installation or release.

Basic stores each transfer separately under ~/.medphoto/basic and shows
local receipt time plus capture time if EXIF is present. FTP cameras share
a receiver. Canon PTP is a separate single-camera option. LAN access is
opt-in after owner enrollment. All signed-in users can download originals.
HTTP and FTP are unencrypted. Use test photos only.

The browser gate caught a login form field shadowing the form ID. Fixed and
verified owner and viewer sign-in, same-name concurrent FTP uploads, downloads,
isolation and restart persistence. Build, workspace tests (one macOS skip),
PTP simulator, simulator, FTP, multi-room, clinic UI and Basic gates passed.
No live hardware or second physical workstation verification.
