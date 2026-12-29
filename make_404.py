import sys
import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

start = content.find('<main>')
end = content.find('</main>')

if start != -1 and end != -1:
    main_content = """
    <section class="section bg-light" style="min-height: 60vh; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;">
      <div class="container">
        <h2 style="font-size: 3rem; margin-bottom: 1rem;">404 - Page Not Found</h2>
        <p style="font-size: 1.2rem; margin-bottom: 2rem;">The page you are looking for does not exist.</p>
        <div style="display: flex; gap: 1rem; justify-content: center;">
          <a href="/" class="btn btn-primary">Back to Home</a>
          <a href="/#method" class="btn btn-secondary">Our Services</a>
        </div>
      </div>
    </section>
"""
    new_content = content[:start+6] + main_content + content[end:]
    
    # Also update title for 404
    new_content = new_content.replace('<title>General Contractor in Massachusetts | RS Development Group</title>', '<title>404 Page Not Found | RS Development Group</title>')
    
    with open('404.html', 'w', encoding='utf-8') as out:
        out.write(new_content)
