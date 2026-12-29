import os

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix asset paths
content = content.replace('href="styles.css', 'href="/styles.css')
content = content.replace('src="script.js', 'src="/script.js')
content = content.replace('src="assets/', 'src="/assets/')
content = content.replace('url(\'assets/', 'url(\'/assets/')

# Update Title & Meta
content = content.replace(
    '<title>General Contractor in Massachusetts | RS Development Group</title>',
    '<title>Framing Contractor in Massachusetts | RS Development Group</title>'
)
content = content.replace(
    'content="Licensed & insured Massachusetts contractor specializing in framing, roofing, siding, decks, remodeling and additions. Free estimates. Call (774) 512-3176."',
    'content="Expert structural framing for new homes, additions and renovations across Massachusetts. Licensed & insured MA contractor. Request a free estimate."'
)

# Update H1
content = content.replace(
    '<span class="line-wrapper"><span class="line">General Contractor &</span></span>',
    '<span class="line-wrapper"><span class="line">Structural Framing</span></span>'
)
content = content.replace(
    '<span class="line-wrapper"><span class="line">Framing Contractor</span></span>',
    '<span class="line-wrapper"><span class="line">Contractor</span></span>'
)

# Save to /services/framing/index.html
os.makedirs('services/framing', exist_ok=True)
with open('services/framing/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

# Save to /locations/marlborough-ma/index.html
os.makedirs('locations/marlborough-ma', exist_ok=True)
with open('locations/marlborough-ma/index.html', 'w', encoding='utf-8') as f:
    f.write(content.replace('Structural Framing', 'General Contractor').replace('Contractor', 'in Marlborough, MA'))
