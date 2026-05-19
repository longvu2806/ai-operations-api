---
name: LogiAI Predict
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#3c4a42'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#6c7a71'
  outline-variant: '#bbcabf'
  surface-tint: '#006c49'
  primary: '#006c49'
  on-primary: '#ffffff'
  primary-container: '#10b981'
  on-primary-container: '#00422b'
  inverse-primary: '#4edea3'
  secondary: '#3755c3'
  on-secondary: '#ffffff'
  secondary-container: '#708cfd'
  on-secondary-container: '#00217a'
  tertiary: '#a43a3a'
  on-tertiary: '#ffffff'
  tertiary-container: '#fc7c78'
  on-tertiary-container: '#711419'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#6ffbbe'
  primary-fixed-dim: '#4edea3'
  on-primary-fixed: '#002113'
  on-primary-fixed-variant: '#005236'
  secondary-fixed: '#dde1ff'
  secondary-fixed-dim: '#b8c4ff'
  on-secondary-fixed: '#001453'
  on-secondary-fixed-variant: '#173bab'
  tertiary-fixed: '#ffdad7'
  tertiary-fixed-dim: '#ffb3af'
  on-tertiary-fixed: '#410005'
  on-tertiary-fixed-variant: '#842225'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: DM Sans
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: DM Sans
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: DM Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: DM Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  title-md:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  data-mono:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: -0.01em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  container-padding: 24px
  gutter: 16px
  section-gap: 32px
  card-padding: 20px
---

## Brand & Style
The design system embodies a "Precision Minimalism" aesthetic, optimized for high-stakes predictive logistics and data analysis. The visual language prioritizes clarity, stability, and professional trust. By utilizing an "Apple-esque" philosophy, the UI leverages generous white space, subtle depth, and a refined color palette to reduce cognitive load when navigating complex datasets. The goal is to evoke a sense of calm reliability and technological sophistication, ensuring that the AI-driven insights remain the focal point of the user experience.

## Colors
The palette is rooted in a crisp, light-mode foundation to ensure maximum legibility. 
- **Primary Emerald (#10B981):** Reserved for success states, positive growth metrics, and "Safe" status indicators. It represents the "Go" signal in logistics.
- **Deep Blue (#1E40AF):** Used for primary action buttons and navigational focus, providing a sturdy, professional contrast to the emerald green.
- **Surface Strategy:** Use #FFFFFF for interactive cards and modals to lift them off the #F8FAFC background.
- **Semantic Logic:** Risk levels follow a strict progression from Green (Safe) to Red (Critical), ensuring immediate pre-attentive processing of system health.

## Typography
This design system utilizes a dual-font approach. **DM Sans** is used for headlines to provide a modern, slightly geometric character that feels premium. **Inter** is the workhorse for body copy and data points, chosen for its exceptional legibility in dense interfaces. 
- Use **Display-LG** sparingly for dashboard hero metrics.
- **Label-MD** should be used for table headers and small metadata categories.
- Ensure all numerical data in tables uses the "Data-Mono" style (Inter with slashed zeros if available) to maintain vertical alignment in columns.

## Layout & Spacing
The layout follows a 12-column fluid grid for desktop and a single-column stack for mobile. 
- **Sidebar:** A fixed-width (260px) sleek sidebar is preferred for desktop navigation.
- **Rhythm:** Use a 4px baseline grid. Most components should use 16px (4 units) or 24px (6 units) of internal padding to maintain the "breathable" Apple-esque feel.
- **Margins:** Page margins scale from 16px on mobile to 24px on tablet and 40px on large desktops to frame the content effectively.

## Elevation & Depth
Depth is communicated through a combination of subtle borders and "soft-touch" ambient shadows. 
- **Level 0 (Background):** #F8FAFC. Flat.
- **Level 1 (Cards/Containers):** #FFFFFF surface with a 1px solid border of #E2E8F0. 
- **Level 2 (Hover/Active):** Add an ambient shadow: `0px 4px 6px -1px rgba(0, 0, 0, 0.05), 0px 2px 4px -1px rgba(0, 0, 0, 0.03)`.
- **Level 3 (Modals/Popovers):** Focused depth with a more pronounced shadow: `0px 20px 25px -5px rgba(0, 0, 0, 0.1), 0px 10px 10px -5px rgba(0, 0, 0, 0.04)`.
Avoid heavy shadows; the goal is to make elements look like they are resting lightly on the surface, not floating high above it.

## Shapes
In line with the professional minimalist theme, the system uses a "Soft" rounding strategy. 
- **Standard Components:** Buttons, inputs, and small widgets use a **0.5rem (8px)** radius.
- **Large Containers:** Data cards and modals use a **0.75rem (12px)** radius for a more approachable feel.
- **Icon Enclosures:** Small status chips or icon backgrounds can use a full pill shape (999px) to distinguish them from interactive buttons.

## Components
- **Buttons:** Primary buttons use the Deep Blue background with White text. Secondary buttons use a white background with #E2E8F0 border and #1E293B text.
- **Data Cards:** High-contrast cards with a white background, subtle 1px border, and a 4px colored accent bar at the top or side to indicate risk level (Green, Yellow, etc.).
- **Input Fields:** Use a 1px border (#E2E8F0). On focus, the border transitions to Primary Emerald with a soft 2px outer glow.
- **Chips/Badges:** Small, low-saturation backgrounds with high-saturation text (e.g., Light Emerald background with Dark Emerald text) for status indicators.
- **Sidebar:** A clean, semi-transparent or white sidebar with "active state" navigation items highlighted by a subtle background tint and a 3px vertical "pill" indicator on the left edge.
- **Data Tables:** Row-based layouts with #F8FAFC zebra striping on hover and clear, bolded "Primary Text" for the first column.