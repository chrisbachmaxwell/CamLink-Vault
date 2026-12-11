# 2026-12-11 Camera setup in Basic

SDK cc83c3e on claude/camera-sdk-adapter-pattern-4pj5r8. Chris had
trouble moving networks and entering receiver details. The earlier R6 II
FTPS trial was time-limited. No hosted receiver or certificate changes here.

Basic now separates adding a camera from changing networks. Choose the model,
join the same Wi-Fi, read the local settings, and verify a test shot. The
New Wi-Fi path leaves accounts in place. The proof uses a per-login count
of completed writes. Camera sign-in alone or another camera’s shot cannot
complete this check. Reviewed Canon’s FTP setup instructions in
[[canon-eos-r6-mark-ii]]. Basic remains unencrypted, for test images only.

Caught a stale network warning after accepting a new address. Refresh the
status immediately before displaying the transfer step. The green camera
dot now follows live connection evidence.

Build, workspace tests (one platform skip), PTP simulator, simulator, FTP,
multi-room, clinic UI and Basic browser gate passed. Browser test simulated
the Mac losing its address and changing networks, checked login preservation
and sent JPEGs from two FTP clients. Physical camera and network change
remain unverified. No installed app replacement or production release.
