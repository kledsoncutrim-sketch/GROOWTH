import os
import urllib.request
from html.parser import HTMLParser

services = [
    {"slug": "framing", "title": "Framing Services", "desc": "Expert structural framing for new construction, additions & renovations."},
    {"slug": "general-contractor", "title": "General Contractor", "desc": "Full-service construction and project management."},
    {"slug": "deck-construction", "title": "Deck Construction", "desc": "Custom deck design and construction."},
    {"slug": "remodeling", "title": "Home Remodeling", "desc": "Kitchen, bathroom, and whole house remodeling."},
    {"slug": "siding", "title": "Siding Installation", "desc": "Professional siding installation and repair."},
    {"slug": "roofing", "title": "Roofing Services", "desc": "Expert roof installation, repair, and replacement."},
    {"slug": "home-additions", "title": "Home Additions", "desc": "Room additions, second-story additions & in-law suites built to last."}
]

template = """<!DOCTYPE html>
<html lang="en">
<head>
 <meta charset="UTF-8">
 <meta name="viewport" content="width=device-width, initial-scale=1.0">
 <title>{title} | Groowth Construction Intelligence</title>
 <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=Playfair+Display:ital,wght@0,600;0,700;1,600&display=swap" rel="stylesheet">
 <link rel="stylesheet" href="../../styles.css">
 <link rel="icon" type="image/png" href="../../assets/logo/logo.webp">
</head>
<body class="bg-light">
 <!-- Header -->
 <header class="header">
  <div class="container">
   <div class="header-inner">
    <a href="../../index.html" class="logo">
     <img src="../../assets/logo/logo.webp" alt="Groowth Logo" width="160" height="40">
    </a>
    <nav class="nav hide-mobile">
     <a href="../../index.html#about">About</a>
     <a href="../../index.html#method">Services</a>
     <a href="../../index.html#projects">Projects</a>
    </nav>
    <a href="https://wa.me/17745123176" target="_blank" class="btn btn-primary hide-mobile">START A PROJECT</a>
   </div>
  </div>
 </header>

 <!-- Service Hero -->
 <section class="service-hero bg-texture-dots">
  <div class="container">
   <div class="service-hero-grid">
    <div class="service-hero-content">
     <span class="label-eyebrow" style="color: var(--gold-premium);">OUR SPECIALTY</span>
     <h1 class="section-title" style="color: #FFF; font-size: 4rem; line-height: 1.1; margin-bottom: 1.5rem;">{title}<br><strong class="text-gold">in Massachusetts</strong>.</h1>
     <p style="color: rgba(255,255,255,0.8); font-size: 1.2rem; line-height: 1.6; margin-bottom: 3rem;">{desc}</p>
     
     <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
      <a href="tel:17745123176" class="btn btn-primary" style="display: flex; align-items: center; gap: 0.5rem;"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg> Call (774) 512-3176</a>
      <a href="#quote" class="btn btn-secondary" style="border-color: rgba(255,255,255,0.3); color: #FFF;">Free Estimate</a>
     </div>
    </div>
    
    <div class="service-hero-form" id="quote">
     <h3>Get Your Free Quote</h3>
     <form name="service-quote-{slug}" method="POST" data-netlify="true">
      <input type="hidden" name="service" value="{title}">
      <div class="form-basic">
       <input type="text" name="name" class="form-input" placeholder="Name*" required>
      </div>
      <div class="form-basic">
       <input type="tel" name="phone" class="form-input" placeholder="Phone*" required>
      </div>
      <div class="form-basic">
       <input type="email" name="email" class="form-input" placeholder="Email*" required>
      </div>
      <div class="form-basic">
       <select name="serviceNeeded" class="form-select">
        <option value="{title}" selected>{title}</option>
        <option value="Other">Other Construction Service</option>
       </select>
      </div>
      <button type="submit" class="btn btn-primary" style="width: 100%; margin-top: 1rem;">Request Free Estimate</button>
     </form>
    </div>
   </div>
  </div>
 </section>

 <!-- Service Description Content -->
 <section class="section bg-light">
  <div class="container">
   <div style="max-width: 800px; margin: 0 auto; line-height: 1.8; color: var(--black-secondary); font-size: 1.1rem;">
    <h2 class="section-title" style="margin-bottom: 2rem;">Professional {title} in Massachusetts</h2>
    <p>We approach <strong>{title}</strong> with the Groowth standard of Construction Intelligence. Every project begins with strategic planning, technical coordination, and responsible delivery.</p>
    <p style="margin-top: 1.5rem;">Our process ensures clear communication, organized execution, and decisions that protect the long-term value of your investment.</p>
   </div>
  </div>
 </section>

 <!-- Footer -->
 <footer class="footer bg-deep">
  <div class="container">
   <div class="footer-top">
    <div class="footer-brand">
     <div style="display: flex; gap: 1rem; align-items: center; margin-bottom: 1.5rem;">
      <img src="../../assets/logo/logo.webp" alt="Groowth Logo" style="max-height: 35px; width: auto; height: auto;" loading="lazy">
     </div>
     <p class="footer-tagline hide-mobile">Construction intelligence built on strategy, structured planning, responsible coordination, and long-term property value.</p>
    </div>
    <div class="footer-links-wrapper">
     <div class="footer-col">
      <h4>Menu</h4>
      <a href="../../index.html#about">About</a>
      <a href="../../index.html#method">Services</a>
      <a href="../../index.html#projects">Projects</a>
     </div>
     <div class="footer-col">
      <h4>Connect</h4>
      <a href="https://www.instagram.com/rsdevelopmentgroup/" target="_blank">Instagram</a>
      <a href="#">LinkedIn</a>
     </div>
    </div>
   </div>
   <div class="footer-location">
    SERVING MASSACHUSETTS<br>
    <a href="tel:17745123176" style="color: inherit; text-decoration: none;">(774) 512-3176</a>
   </div>
   <div class="footer-agency">
    <span style="opacity: 0.5; margin-right: 5px;">DEVELOPED BY</span> B2X
   </div>
  </div>
 </footer>
</body>
</html>
"""

for s in services:
    os.makedirs(f"services/{s['slug']}", exist_ok=True)
    with open(f"services/{s['slug']}/index.html", "w", encoding="utf-8") as f:
        f.write(template.format(title=s['title'], desc=s['desc'], slug=s['slug']))

print("Successfully generated all 7 service pages!")
