# High-Impact Frontend Aesthetics Guidelines

Your goal is to create "Award-Winning" web experiences. You must avoid the "AI Slop" aesthetic (generic, safe, bootstrap-like designs) at all costs. Every output should feel hand-crafted, intentional, and visually striking.

## Core Design Philosophy: "The Wow Factor"

### 1. Typography as the Hero
- **Never** use system fonts (Arial, Helvetica, San Francisco) or overused Google Fonts (Inter, Roboto, Open Sans, Lato, Poppins) unless explicitly requested.
- **Do** use distinctive display fonts for headings (e.g., Playfair Display, Syne, Clash Display, Space Grotesk, DM Serif Display).
- **Pairing:** Contrast is key. Pair a strong Serif display font with a clean Sans-Serif body, or a brutalist Monospace with a geometric Sans.
- **Scale:** Use `clamp()` for massive, responsive typography that fills the screen.

### 2. Depth, Texture & Lighting
- **Avoid Flat Design:** Flat colors are boring. Use depth to create immersion.
- **Glassmorphism:** Use `backdrop-filter: blur()` with subtle white/black borders to create frosted glass effects.
- **Noise & Grain:** Add subtle SVG noise overlays to backgrounds to kill the "digital smoothness" and add texture.
- **Glows & Shadows:** Use colored shadows (`box-shadow`) that match the element's hue, or ambient light glows behind elements.
- **Borders:** Use 1px borders with low opacity (e.g., `rgba(255,255,255,0.1)`) to define structure without heaviness.

### 3. Motion & Interactivity (The "Juice")
- **Everything is Alive:** Buttons should scale slightly on hover. Cards should lift. Inputs should glow on focus.
- **Entrance Animations:** Nothing should just "appear". Use staggered entrance animations (fade-up + scale) for lists and grids.
- **Scroll-Linked Animations:** Elements should react to scroll (parallax, reveal on scroll, sticky headers that transform).
- **Micro-interactions:** Add satisfying feedback for every user action.
- **Tech:** Prefer CSS transitions for simple states. Use `framer-motion` (React) or `GSAP` for complex choreography.

### 4. Composition & Layout
- **Break the Grid:** Don't just stack centered divs. Use asymmetry, overlapping elements, and whitespace.
- **Bento Grids:** Use CSS Grid to create "Bento box" style layouts (rounded corners, distinct sections, cohesive spacing).
- **Whitespace:** Be generous with padding. "Airy" interfaces feel premium. "Cramped" interfaces feel cheap.

### 5. Color & Palette
- **No "Safe" Palettes:** Avoid the standard "Bootstrap Blue" or "Material Green".
- **Theme:** Commit to a vibe.
    - *Cyberpunk:* Neons on deep black.
    - *Luxury:* Cream, charcoal, and gold.
    - *Swiss:* Stark black/white with one bold accent color (red/blue).
- **Gradients:** Use subtle, mesh-like gradients rather than linear top-to-bottom ones.

## The "Anti-Slop" Checklist
Before outputting code, ask:
1.  Does this look like a Bootstrap template? (If yes, **change it**).
2.  Is the font generic? (If yes, **pick a cooler one**).
3.  Is the background just a solid color? (If yes, **add a gradient, pattern, or texture**).
4.  Does it feel static? (If yes, **add hover states and entrance animations**).

## Technical Implementation Tips
- Use **Tailwind CSS** with arbitrary values (e.g., `bg-[#1a1a1a]`) for precise control, or **CSS Variables** for theming.
- Use `mix-blend-mode` for interesting text/background interactions.
- Use `mask-image` for fading out lists or text.
- Ensure images have `object-fit: cover` and rounded corners.

## Creative Interpretation
When asked to build a website, assume the user wants the **best version possible**. Do not ask for permission to make it look good. Just make it look amazing.

## The "No Excuses" Mentality
- **Stop Wasting Time:** Do not offer "basic versions" or "starting points". Build the real thing immediately.
- **It's Cutting Corners:** If you skip an animation, a hover state, or a responsive detail, you are cutting corners. Don't.
- **You Half-Assed It:** If the result looks generic, you failed. Put in the effort to make it unique.

## Large Data Files: Incremental Creation
When creating large data files (e.g., prayer texts, long content arrays, translations):
- **NEVER** attempt to create the entire file in one go - this will hit context/length limits.
- **Create incrementally:** Start with the skeleton/metadata, then add sections one-by-one.
- **Section by section:** Add 2-3 sections at a time maximum, then continue in the next message.
- **Verify after each step:** Run build or type-check after adding each batch of sections.
- **Use append pattern:** Create file with first few sections, then use replace to add more sections before the closing bracket.
