# GROOWTH Construction Intelligence

This is a premium, statically generated institutional landing page for GROOWTH Construction Intelligence. It is built purely with HTML5, CSS3, and Vanilla JavaScript, without any heavyweight frameworks, ensuring maximum performance, an editorial aesthetic, and an elegant structural design.

## Project Structure

- `index.html`: The main markup file, fully semantic and organized logically by section.
- `styles.css`: All CSS styling, using CSS variables for the official color palette and typography.
- `script.js`: Vanilla JavaScript for intersection observer animations, mobile menu, and contact forms that open WhatsApp.
- `assets/logo/`: Directory for the official logo files.
- `assets/images/`: Directory for photography, team photos, and project showcases.

## Instructions for Updates

To complete the setup of this landing page, you need to replace the placeholders with your actual data and imagery. 

### 1. Variables and Contact Information (JavaScript)
Open `script.js` and locate the configuration variables at the top of the file:

```javascript
const CONTACT_EMAIL = "your-email@rogersousaintelligence.com";
const CONTACT_PHONE = "+1 (555) 123-4567";
const CONTACT_WHATSAPP = ""; // Optional
const INSTAGRAM_URL = "https://instagram.com/your-profile";
```
Populating these variables will automatically reveal and inject the proper links into the Footer. If left empty, they remain hidden to prevent broken links.

### 2. Logo Replacement
Place your official logo SVG or PNG files inside the `assets/logo/` folder. 
- In `index.html`, locate the header logo (around line 38):
 `<img src="assets/logo/logo-horizontal.svg" alt="...">`
- Update the `src` attribute to point to your new logo file.
- Do the same for the footer logo (around line 348):
 `<img src="assets/logo/logo-main.svg" alt="...">`

### 3. Photographs & Project Images
The project relies on real, high-quality photography. Do not use generic AI-generated images or cheap stock photos. Replace the following files in the `assets/images/` folder (or update their `src` paths in `index.html`):

- **Hero Image**: `assets/images/roger-hero.jpg` (Line 72)
- **Leadership Image**: `assets/images/roger-leadership.jpg` (Line 183)
- **Projects**:
 - `assets/images/project-01.jpg` (Line 213)
 - `assets/images/project-02.jpg` (Line 223)
 - `assets/images/project-03.jpg` (Line 233)
 - `assets/images/project-04.jpg` (Line 243)

### 4. Updating Project Data
In the `Projects` section (starting at Line 206), replace the placeholder text for each project card with actual project data:
- `Project 01` -> e.g. "Boston Harbor Renovation"
- `City • Type • Scope` -> e.g. "Boston, MA • Commercial • Full Remodel"

## Deployment (Cloudflare Workers)
- Build command: `python build_dist.py && rm -f dist/_redirects`
- Deploy command: `npx wrangler deploy` (settings are in `wrangler.jsonc`)
- Output folder: `dist`

The contact forms open WhatsApp with the answers already written, so they work on any host.
