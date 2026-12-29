# GROOWTH Construction Intelligence

This is a premium, statically generated institutional landing page for GROOWTH Construction Intelligence. It is built purely with HTML5, CSS3, and Vanilla JavaScript, without any heavyweight frameworks, ensuring maximum performance, an editorial aesthetic, and an elegant structural design.

## Project Structure

- `index.html`: The main markup file, fully semantic and organized logically by section.
- `styles.css`: All CSS styling, using CSS variables for the official color palette and typography.
- `script.js`: Vanilla JavaScript for intersection observer animations, mobile menu, and Netlify form handling via AJAX.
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

## Deployment (Netlify)
This site is designed specifically for direct deployment to Netlify. The contact form at the bottom of `index.html` is structured with `data-netlify="true"` and a `netlify-honeypot` field.
When you upload this folder to Netlify, their build system will automatically detect the form and route submissions to your Netlify dashboard.

No build tools or node modules are required. Just drag and drop the `groowth` folder into your Netlify dashboard, or link it to a Git repository.
