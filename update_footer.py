import os
import glob
import re

html_files = glob.glob('**/*.html', recursive=True)

target_pattern = re.compile(
    r'<div class="footer-col">\s*<h4>Connect</h4>.*?</div>',
    re.IGNORECASE | re.DOTALL
)

replacement = """<div class="footer-col">
      <h4>Connect</h4>
      <div style="display: flex; flex-direction: column; gap: 1rem;">
       <a href="tel:17745782057" style="display: flex; align-items: center; gap: 10px; margin: 0; color: #FFF; text-decoration: none;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--gold-premium)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path></svg>
        (774) 578-2057
       </a>
       <a href="https://www.instagram.com/groo.wth/" target="_blank" style="display: flex; align-items: center; gap: 10px; margin: 0; color: #FFF; text-decoration: none;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--gold-premium)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg>
        Instagram
       </a>
       <a href="https://www.linkedin.com/in/rogerio-groowth-185a0542b/" target="_blank" style="display: flex; align-items: center; gap: 10px; margin: 0; color: #FFF; text-decoration: none;">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="var(--gold-premium)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"></path><rect x="2" y="9" width="4" height="12"></rect><circle cx="4" cy="4" r="2"></circle></svg>
        LinkedIn
       </a>
      </div>
      <a href="https://wa.me/17745782057" target="_blank" class="btn btn-secondary" style="margin-top: 1.5rem; display: inline-block; padding: 8px 16px; font-size: 11px; letter-spacing: 1px; width: fit-content;">START A PROJECT</a>
     </div>"""

for filepath in html_files:
    if "SUPER_EM_HTML" in filepath:
        continue # ignore old folder
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if we already applied the replacement (it contains the CTA button)
    if "START A PROJECT" in content and "var(--gold-premium)" in content and "17745782057" in content:
        print(f"Already updated: {filepath}")
        continue

    # Only replace if it matches the general pattern
    if target_pattern.search(content):
        new_content = target_pattern.sub(replacement, content, count=1)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated: {filepath}")
    else:
        print(f"Pattern not found in: {filepath}")
