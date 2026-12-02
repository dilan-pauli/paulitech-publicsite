# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

**Primary: non-technical business owners and executives.** Founders, executives, and everyday owners of small or growing businesses and practices across Canada. None of them have in-house technical leadership. They need someone they can trust for cloud technology: setting up domains and email correctly, judging vendor quotes and software decisions, and keeping their systems running without having to touch admin panels. This tech consulting work earns most of the revenue.

**Secondary: everyday people needing hands-on help.** Individuals and families who need practical technical help. Today that is personal data consolidation and drive recovery. In future it may include 3D printing through the online shop the founder plans to help their father run. Hands-on work (drive recovery, physical services) is Saskatoon-local. Cloud and tech help for small-business owners is remote, Canada-wide.

## Product Purpose

Pauli Technology Corp. is a one-principal systems consulting practice in Saskatoon, SK. It offers three things:

- objective technical advisory (Fractional CTO)
- turnkey digital identity launches (domain, DNS, email)
- low-cost managed infrastructure care

The public site exists to make a non-technical visitor trust a licensed engineer enough to start a conversation by email. Success means a qualified inquiry to info@paulitech.ca.

## Positioning

- **The corporation leads, not the service list.** The site presents the company first. It is not narrowed to email, domains or DNS: Pauli Tech takes on any cloud or technology problem, and the client and the engineer work out the solution together. Specific offers are examples, not the boundary. (User direction, 2026-12-02.)
- **A licensed Professional Engineer (P.Eng., APEGS) as the sole principal**, offering senior technical judgment to clients too small to hire it full-time.
- **"Fit Over Frameworks."** Systems are tailored to how the client actually operates. No bloated SaaS packages, shelfware, or AI hype.
- **Client owns everything.** Pauli Tech acts only as an authorized administrative agent. Clients keep 100% legal ownership of domains, tenants, and billing profiles, so there is no vendor lock-in.
- **Zero-markup pass-through billing** for third-party costs such as domain fees and Workspace/M365 seats.
- **Builds and runs its own software.** The founder builds and operates RideSignup, a SaaS product. This shows the advice comes from someone who ships and runs real systems.

## Operating Context

- Every call to action is a `mailto:info@paulitech.ca` link with a subject line pre-filled for each offer. There are no booking widgets or forms.
- **First-contact terms (confirmed):** the first conversation is free, and every inquiry gets a reply within 3 business days.
- The engagement flow is: diagnostic conversation → fit check → transparent execution → on-call partner (ongoing support negotiated per client, or ad-hoc advisory).
- Visitors are typically weighing a vendor bid, launching a new firm, or recovering from deliverability or DNS problems.

## Capabilities and Constraints

- **Stack:** Astro 6 static site (`output: "static"`) with Tailwind CSS v4, deployed to GitHub Pages via `.github/workflows/astro.yaml`. It is currently one page (`src/pages/index.astro`) built from section components.
- **Current offers:**
  - Digital Foundations launch
  - Ongoing IT support, negotiated per client (not a published offer)
  - Fractional CTO advisory (hourly)
  - Vendor/RFP review
  - Advanced Systems Architecture (scoped engagements)
  - Individual data recovery tiers
- **Scope-of-practice constraint:** under Saskatchewan's Engineering and Geoscience Professions Act, the practice offers systems architecture, software engineering and computer services, technical advisory, and cloud infrastructure consulting. It does **not** produce stamped public-safety engineering reports. Copy must not imply that it does.
- **Undecided:**
  - All prices and the exact copy are provisional, following the recent positioning pivot.
- **Confirmed terms (2026-12-02):**
  - Prices are in CAD, plus applicable taxes.
  - Price ranges are set by complexity and time involved.
  - Most projects take 3 to 6 weeks.
  - No urgent or after-hours contact path is offered.
  - RideSignup's public URL is https://ridesignup.org.
  - Quote Review is returned within 5 business days, and the attached quote is kept confidential.
  - Projects start from about $600.
  - APEGS registration is verifiable on the public register: https://register.apegs.ca/
  - RideSignup is check-in and ride scheduling software for cycling clubs.
  - The 3D printing offer is not live yet.

## Brand Commitments

- **Legal name:** Pauli Technology Corp. (confirmed 2026-12-02; "Pauli Tech" is the short form). Based in Saskatoon, Saskatchewan, Canada.
- **Founder:** Dilan Pauli, P.Eng., Founder & Principal Systems Technologist.
- **Core idea:** "Fit Over Frameworks" and the plain-English, anti-lock-in stance are the current positioning. The wording itself is provisional (see Capabilities and Constraints).

## Evidence on Hand

- **Credentials:**
  - P.Eng., registered with APEGS
  - B.Sc. Computer Engineering, University of Saskatchewan
  - Founder bio in `src/components/FounderCredentials.astro`
- **Product proof:** RideSignup, a SaaS the founder built and operates. URL: https://ridesignup.org. Assets are still to be supplied.
- **Founder headshot:** `src/assets/dilan-pauli.jpg`. Dilan in a slate blazer and black turtleneck, smiling, in a warmly lit office. Metadata stripped.
- **Absent:** no testimonials, client logos, named clients, case studies, or metrics. Future work must not invent any of these.
- **Logo mark:** a skyline-over-bridge mark (`src/components/LogoMark.astro`), rebuilt as SVG from a Gemini concept the user chose on 2026-12-02. Favicons in `public/` derive from a simplified 32px version. The wordmark is set in Michroma, not drawn.
- **Individuals illustration:** `src/assets/individuals-desk.jpg`, Gemini-generated, flat-vector style; it is an illustration, not a photo of a real workspace.

## Product Principles

1. **Plain English for non-technical people.** Lead with business outcomes such as reputation, cost, and ownership, not technical plumbing.
2. **Trust is earned through verifiable facts:** licensure, ownership guarantees, and transparent pricing. Never through invented social proof.
3. **The executive consulting offer comes first.** Everyday-people help is real but secondary, and must not dilute the main offer.
4. **Recommend only what is needed.** The site should practise the restraint it sells.
