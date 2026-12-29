import os

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract header (up to </header>)
header_end_idx = content.find('</header>') + len('</header>')
header_part = content[:header_end_idx]

# Extract footer
footer_start_idx = content.find('<!-- Footer -->')
footer_part = content[footer_start_idx:]

pages = [
    ('about.html', 'About'),
    ('roger-souza.html', 'Roger Souza'),
    ('services.html', 'Services'),
    ('projects.html', 'Projects'),
    ('contact.html', 'Contact'),
    ('privacy-policy.html', 'Privacy Policy')
]

for filename, title in pages:
    page_header = header_part.replace(
        '<title>Groowth | Construction Intelligence in Massachusetts</title>',
        f'<title>{title} | Groowth Construction Intelligence</title>'
    )
    
    # We remove the hero section open tag from the header part so it doesn't leave an unclosed tag
    # Actually, the header is inside a <section class="hero ..."> in index.html,
    # so we'll just close it immediately or not include it. Let's just close it.
    
    main_content = f'''
    </section>
    <section class="section">
    <div class="container" style="padding-top: 150px; padding-bottom: 100px; min-height: 50vh;">
        <span class="label-eyebrow">GROOWTH</span>
        <h1 class="hero-title"><span class="line-wrapper"><span class="line">{title}</span></span></h1>
        <p style="margin-top: 2rem;">Page content coming soon.</p>
    </div>
    </section>
    '''
    
    full_content = page_header + main_content + footer_part
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(full_content)
    
    print(f"Created {filename}")
