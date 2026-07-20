# PRD — M&A Precision Mechanical Inc Landing Page

## Original Problem Statement
Create a modern, high-converting automotive service website for a mobile mechanic business (M&A Precision Mechanical Inc). Dark theme, aggressive performance-pro aesthetic (Red/Black/White), similar to BMW M/Audi Sport. User pivoted away from booking forms — the ONLY call-to-action is direct phone dialing.

## Core Requirements (final)
- Pure HTML, CSS, JavaScript landing page (NO React) — user explicitly requested conversion (June 2026)
- All CTAs dial `tel:+14378756383` (437-875-6383)
- NO booking forms, NO email booking — phone calls only
- Business: M&A Precision Mechanical Inc, Greater Toronto Area, 24/7
- Email display only: precisionfix12@gmail.com
- Hero copy: "Trusted mobile mechanics serving the Greater Toronto Area..."

## Current Architecture (as of June 2026 conversion)
```
/app/frontend/static/
├── index.html        # Full single-page landing (all sections, inline lucide SVGs)
├── css/styles.css    # Complete custom CSS (no Tailwind)
└── js/script.js      # Loading screen, header scroll, mobile menu, footer year, scroll reveal
```
- Served by `serve` package: package.json `start` = `serve -s static -l tcp://0.0.0.0:3000`
- `build` script copies static/ → build/ (for Deploy)
- React code fully deleted (src/, public/, craco/tailwind/postcss configs)
- Backend: minimal FastAPI (`/api/`, `/api/health` only) — booking routes & Resend removed

## Sections
Loading screen → Header (sticky, blur on scroll, mobile hamburger) → Hero (bg image, logo glow, call CTA, marquee) → Services (4 cards, call-to-book) → About (pillars, trust list, image) → Contact (giant phone, info cards, map pin) → Google Search CTA → Footer → Floating mobile call button

## Implemented History
- [Earlier] React site built, booking flow added then fully removed per user; phone updated to 437-875-6383
- [June 2026] Converted entire site to pure HTML/CSS/JS, deleted React, cleaned backend. Tested: iteration_2.json — 100% backend & frontend pass.

## Known Notes
- External preview URL was stuck in platform hibernation wrapper during testing; site verified fully on localhost:3000. App code is healthy.
- frontend/.env keeps REACT_APP_BACKEND_URL (protected variable, unused by static site).

## Backlog
- P2: Optional SEO extras (Open Graph tags, JSON-LD LocalBusiness schema) for Google visibility
- P2: Custom domain hookup after Deploy
