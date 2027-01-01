---
name: frontend-delivery
description: Implement and verify a web interface against user journeys, design constraints, and supported browsers.
---

# Frontend Delivery

Map the requested user journey, current components, supported devices, data states, and existing design conventions. Preserve the chosen framework and avoid replacing working architecture without a requirement.

Implement loading, empty, error, and success states where relevant; support keyboard use, accessible names, responsive layouts, and appropriate semantic HTML. Treat all rendered untrusted content safely and avoid exposing credentials in client code.

Run relevant component and integration checks. When browser access is available, exercise the changed journey at representative desktop and mobile widths, including keyboard behavior and errors. Report actual browsers and gaps rather than claiming cross-browser coverage from one preview.
