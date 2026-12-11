# 2026-12-11 Testing offices and trial coupons

Chris requested trial coupon entry and complimentary accounts for testing
offices. SDK 0059f62 on claude/camera-sdk-adapter-pattern-4pj5r8.
See docs/TESTING-OFFICES.md. Office owner copies the installation ID from
Plans. Med Photo Offices.command issues a signed code for that installation.
Default trial 14 days from activation, adjustable 1–365. Complimentary
testing has no scheduled expiry. No card, Stripe change or automatic charge.

Offline redemption requires the receiving Mac. A new code supersedes an
old one only after application. No remote enforcement. A Clinical visit
already open can finish. Basic gallery remains available after expiry.
The administrator key stays outside the checkout. Back up the private
operator directory securely. Do not copy it to testing offices.

Caught and fixed the initial local browser sign-in redirect and form reset
handling. Build, workspace tests, camera simulations, clinic, Basic and
office browser checks passed with synthetic data and disposable signing
fixtures. No actual office grants issued or sent. Local development
preview only. No production or clinical release.
