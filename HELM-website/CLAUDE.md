# Marine Only — Design and Development Standards

Renamed from HELM Marine Management on Dec 14, 2026. Audience widened from luxury-only to all boat owners in Naples and Marco Island; copy is short and plain. Site rebuilt: Home, Pricing, Hurricane prep, About, Book a free boat check. Primary CTA: "Book a free boat check".

## Brand Identity

HELM is a premium private marine management and concierge company serving affluent recreational boat owners.

The website must feel like an established luxury hospitality, private aviation, or estate management brand. It must never resemble a generic AI-generated startup website or inexpensive local service business.

## Design References

Use the following brands as aesthetic inspiration without directly copying their designs:

- Flexjet
- Barton & Gray Mariners Club
- Aman Resorts
- Four Seasons
- Fraser Yachts
- Sotheby's International Realty

## Design Philosophy

Quiet luxury. Editorial composition. Timeless typography. Exceptional photography. Restrained motion. Generous whitespace. Intentional visual hierarchy.

Every design decision must communicate professionalism, discretion, reliability, sophistication, and trust.

## Color Palette

Midnight Navy: #142B39

Warm Ivory: #F4F0E7

Champagne: #B9A384

Charcoal: #353B3E

Use these colors consistently throughout the website. Do not introduce unnecessary accent colors.

## Typography

Approved Dec 11, 2026: Direction C, "Clean Modern".

One typeface for everything: Instrument Sans (self-hosted in site/dist/fonts).

Headlines are large, weight 600, sentence case, with tight tracking (about -0.03em). Body text is 400 at 16-18px. Use weight and size for hierarchy, never italics.

The wordmark is "Marine Only" (capital M, capital O) in Instrument Sans 600. Domain: marineonly.com.

Avoid excessive bold text, unnecessary uppercase headings, and generic SaaS typography. Keep copy short: fewer words, more space.

## Shape

Buttons are pill-shaped (fully rounded). Cards, reports and inset photos use soft 14px corners. Full-bleed photos and page sections stay square.

## Layout

Use editorial layouts, asymmetrical compositions, large photography, generous margins, and intentional spacing.

Vary the composition of each section.

Allow imagery and typography to carry the design rather than relying on decorative UI components.

Use full-width photography where appropriate.

Avoid placing every piece of content inside a card.

## Prohibited Design Patterns

- Purple or blue gradients.
- Glassmorphism.
- Rounded corners beyond the 14px card radius.
- Pill shapes on anything other than buttons.
- Generic three-column feature cards.
- Excessive icons.
- Floating decorative elements.
- Gradient text.
- Neon colors.
- Excessive shadows.
- Generic startup illustrations.
- Decorative badges.
- Unnecessary animated counters.
- Fake testimonials.
- Fake customer statistics.
- Generic AI-generated marketing language.
- Repetitive section layouts.
- Excessive scroll animations.
- Unnecessary carousels.
- Generic nautical clip art.

## Photography

Photography should feel natural, aspirational, and editorial.

Prioritize authentic luxury recreational boats, private docks, waterfront estates, marinas, coastal environments, and professional marine service personnel.

Avoid visibly artificial AI imagery, unrealistic boats, excessive HDR, oversaturated colors, and generic stock photography.

Use properly licensed images and clearly identify temporary placeholders.

## Animation

Motion should be subtle, elegant, and purposeful.

Use restrained image reveals, gentle transitions, and refined hover states.

Do not sacrifice performance or usability for animation.

Respect reduced-motion accessibility preferences.

## Copywriting

Write with confidence, restraint, clarity, and sophistication.

Avoid generic marketing phrases such as "unlock," "revolutionize," "seamless solutions," "game-changing," and "elevate your experience" when they do not communicate specific value.

Explain what HELM actually does and why it matters to boat owners.

Do not invent testimonials, partnerships, certifications, company history, or performance statistics.

## Approved Site Structure

Keep the site simple, concise and premium. No long homepage, repetitive marketing copy or generic feature sections. The primary conversion goal on every page is requesting a consultation.

Homepage sections, in order:

1. Hero: "Boat Ownership Made Easy." (desktop and mobile approved)
2. The HELM Experience: "Your Week, Handled." A visual, chronological example of ownership with HELM, from routine inspections and maintenance coordination to departure preparation and a day on the water.
3. Our Services: Vessel Care, Vessel Management and Private Concierge.
4. Memberships: Essential, Signature and Reserve, with starting prices and key differences.
5. Digital Reporting: what a customer receives after an inspection (photographs, completed tasks, vessel condition, recommendations).
6. Who We Serve: private residential docks, boat lifts, deeded boat slips, marinas, and the Southwest Florida service area.
7. About HELM: a concise introduction to the company, marine industry experience, professionalism and personalized approach.
8. Final Call to Action: request a consultation.
9. Footer: minimal navigation and contact information.

Site pages: Home, Our Services, Memberships, Hurricane Preparedness, Service Area, About HELM, Request a Consultation.

Every section must have a distinct purpose and its own visual identity within the brand. Do not repeat layouts between sections. Sections are designed and approved one at a time, desktop and mobile.

## Desktop and Mobile Approval (Permanent Requirement)

Every website section requires both a desktop concept and a dedicated mobile concept before it is presented for approval.

- Design mobile intentionally. Never simply stack the desktop layout vertically.
- Present mobile at realistic viewport sizes, including 390 × 844, showing exactly what a visitor sees on first load (the visible viewport, not only a full-page capture).
- Mobile may use its own composition, type scale, spacing, shortened copy and portrait photography, while keeping the same brand identity.
- Keep the primary consultation CTA reachable without excessive scrolling on mobile.
- Changing one version must not alter an approved version of the other.

## Development Workflow

Before building any new page:

1. Review the existing design system.
2. Use the Frontend Design and UI/UX Pro Max skills when available.
3. Review the provided visual references.
4. Establish the page's layout and visual hierarchy.
5. Build using consistent reusable components.
6. Open the website in a browser using Playwright when available.
7. Capture desktop and mobile screenshots.
8. Critique the actual rendered design.
9. Identify and remove generic AI design patterns.
10. Refine until the page meets the HELM brand standard.

Do not consider a page complete simply because the code compiles.

The final website must look intentionally art-directed, not automatically generated.
