import re

with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

# Replace styles.css?v=...
c = re.sub(r'styles\.css(\?v=[0-9\.]+)?', 'styles.css?v=4.0', c)

# Replace script.js?v=...
c = re.sub(r'script\.js(\?v=[0-9\.]+)?', 'script.js?v=4.0', c)

# Replace forcePulse keyframes and .btn-primary
old_pulse = """    @keyframes forcePulse {
      0% {
        transform: scale(1);
        box-shadow: 0 4px 15px rgba(176, 141, 58, 0.3), 0 0 0 0 rgba(176, 141, 58, 0.7);
      }

      50% {
        transform: scale(1.05);
        box-shadow: 0 4px 15px rgba(176, 141, 58, 0.3), 0 0 0 15px rgba(176, 141, 58, 0);
      }

      100% {
        transform: scale(1);
        box-shadow: 0 4px 15px rgba(176, 141, 58, 0.3), 0 0 0 0 rgba(176, 141, 58, 0);
      }
    }

    .btn-primary {
      animation: forcePulse 1.5s infinite !important;
    }"""

new_pulse = """    @keyframes forcePulse {
      0%, 100% { transform: scale(1); }
      50% { transform: scale(1.03); }
    }

    .btn-primary {
      animation: forcePulse 2.4s ease-in-out infinite !important;
      will-change: transform;
    }"""

c = c.replace(old_pulse.replace('\n', '\r\n'), new_pulse.replace('\n', '\r\n'))
c = c.replace(old_pulse, new_pulse)

# Update video source
if 'personagem-60fps.mp4' not in c:
    c = c.replace(
        '<source src="personagem-transparente.webm?v=3.2" type="video/webm">',
        '<source src="personagem-transparente.webm?v=4.0" type="video/webm">\n              <source src="personagem-60fps.mp4?v=4.0" type="video/mp4">'
    )

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print('Updated index.html successfully')

