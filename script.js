/**
 * GROOWTH Construction Intelligence
 * Main JavaScript File
 */

// ==========================================
// CONFIGURATION VARIABLES
// Replace these with actual data when available
// ==========================================
const CONTACT_EMAIL = "";
const CONTACT_PHONE = "+1 (774) 578-2057";
const CONTACT_WHATSAPP = "https://wa.me/17745782057";
const INSTAGRAM_URL = "https://www.instagram.com/groo.wth/";
const LINKEDIN_URL = "https://www.linkedin.com/in/rogerio-groowth-185a0542b/";
const LOCATION = "Massachusetts, USA";

// ==========================================
// DOM ELEMENTS & INITIALIZATION
// ==========================================
document.addEventListener('DOMContentLoaded', () => {
  initMobileMenu();
  initScrollEffects();
  initFormValidation();
  initFloatingWidget();
  initHeroTransparentVideo();
  
  // Set current year in footer
  const yearEl = document.getElementById('currentYear');
  if (yearEl) yearEl.textContent = new Date().getFullYear();
});

// ==========================================
// DYNAMIC CONTACT INFO
// ==========================================
function initContactInfo() {
  if (CONTACT_EMAIL) {
    const emailContainer = document.getElementById('footerEmailContainer');
    const emailLink = document.getElementById('footerEmailLink');
    emailLink.href = `mailto:${CONTACT_EMAIL}`;
    emailLink.textContent = CONTACT_EMAIL;
    emailContainer.classList.remove('hidden');
  }

  if (CONTACT_PHONE) {
    const phoneContainer = document.getElementById('footerPhoneContainer');
    const phoneLink = document.getElementById('footerPhoneLink');
    phoneLink.href = `tel:${CONTACT_PHONE.replace(/\D/g, '')}`;
    phoneLink.textContent = CONTACT_PHONE;
    phoneContainer.classList.remove('hidden');
  }

  if (LOCATION) {
    const locContainer = document.getElementById('footerLocationContainer');
    locContainer.textContent = LOCATION;
    locContainer.classList.remove('hidden');
  }

  if (INSTAGRAM_URL) {
    const instaContainer = document.getElementById('footerInstagramContainer');
    const instaLink = document.getElementById('footerInstagramLink');
    instaLink.href = INSTAGRAM_URL;
    instaContainer.classList.remove('hidden');
  }
}

// ==========================================
// MOBILE MENU
// ==========================================
function initMobileMenu() {
  const menuToggle = document.getElementById('menu-toggle');
  const navLinks = document.getElementById('nav-links');
  if (!menuToggle || !navLinks) return;
  const navItems = navLinks.querySelectorAll('a');

  menuToggle.addEventListener('click', () => {
    const isExpanded = menuToggle.getAttribute('aria-expanded') === 'true';
    menuToggle.setAttribute('aria-expanded', !isExpanded);
    navLinks.classList.toggle('active');
    
    // Toggle menu icon (hamburger to close)
    if (!isExpanded) {
      menuToggle.innerHTML = `
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square">
          <line x1="18" y1="6" x2="6" y2="18"></line>
          <line x1="6" y1="6" x2="18" y2="18"></line>
        </svg>
      `;
    } else {
      menuToggle.innerHTML = `
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="square">
          <line x1="3" y1="12" x2="21" y2="12"></line>
          <line x1="3" y1="6" x2="21" y2="6"></line>
          <line x1="3" y1="18" x2="21" y2="18"></line>
        </svg>
      `;
    }
  });

  // Close menu when clicking a link
  navItems.forEach(item => {
    item.addEventListener('click', () => {
      if (navLinks.classList.contains('active')) {
        menuToggle.click();
      }
    });
  });
}

// ==========================================
// SCROLL EFFECTS & INTERSECTION OBSERVER
// ==========================================
function initScrollEffects() {
  const header = document.getElementById('header');
  
  // Header scroll state
  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  }, { passive: true });

  // Intersection Observer for scroll animations
  // Respects prefers-reduced-motion
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  
  if (!prefersReducedMotion) {
    const observerOptions = {
      root: null,
      rootMargin: '0px',
      threshold: 0.15
    };

    const observer = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('active');
          observer.unobserve(entry.target);
        }
      });
    }, observerOptions);

    const revealElements = document.querySelectorAll('.reveal');
    revealElements.forEach(el => {
      observer.observe(el);
    });
  } else {
    // If reduced motion is preferred, show all elements immediately
    const revealElements = document.querySelectorAll('.reveal');
    revealElements.forEach(el => {
      el.classList.add('active');
    });
  }
}

// ==========================================
// CONTACT FORMS -> WHATSAPP
// Opens WhatsApp with the answers already written; the visitor presses send.
// ==========================================
function initFormValidation() {
  document.querySelectorAll('form[data-whatsapp-form]').forEach((form) => {
    const status = document.createElement('div');
    status.className = 'form-message';
    status.setAttribute('role', 'status');
    status.style.cssText = 'display:none;background:rgba(176,141,58,0.1);border:1px solid var(--gold-premium);color:inherit;padding:1rem;margin-top:1rem;border-radius:4px;';
    form.appendChild(status);

    // Only runs once the browser has accepted the required fields
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const data = new FormData(form);
      if (data.get('bot-field')) return;

      const labels = {
        fullName: 'Name', name: 'Name', phone: 'Phone', email: 'Email',
        projectType: 'Project type', serviceNeeded: 'Service', message: 'Project details'
      };
      const lines = ['*' + (data.get('subject') || 'Free Estimate Request: ' + data.get('service')) + '*'];
      Object.keys(labels).forEach((key) => {
        const value = (data.get(key) || '').trim();
        if (value) lines.push(labels[key] + ': ' + value);
      });
      const url = CONTACT_WHATSAPP + '?text=' + encodeURIComponent(lines.join('\n'));

      // The answers stay in the form, so nothing is lost if WhatsApp is closed
      status.textContent = 'Almost done: press send in WhatsApp to deliver your request. ';
      const link = document.createElement('a');
      link.href = url;
      link.target = '_blank';
      link.rel = 'noopener';
      link.textContent = 'WhatsApp did not open? Tap here.';
      link.style.cssText = 'color:inherit;text-decoration:underline;';
      status.appendChild(link);
      status.style.display = 'block';

      const win = window.open(url, '_blank');
      if (win) win.opener = null;
      else window.location.href = url;
    });
  });
}

// ==========================================
// FLOATING CONTACT WIDGET
// ==========================================
function initFloatingWidget() {
  const widget = document.querySelector('.floating-widget');
  if (!widget) return;

  const btn = widget.querySelector('.floating-btn');
  const message = widget.querySelector('.floating-message');
  const closeBtn = widget.querySelector('.message-close');

  if (!btn || !message) return;

  // Always starts closed. Mouse: opens on hover, closes on leaving. Touch: tap to open/close.
  const setOpen = (open) => {
    message.classList.toggle('hidden', !open);
    message.classList.toggle('mobile-open', open);
    btn.setAttribute('aria-expanded', open);
  };
  setOpen(false);

  let closeTimer;
  let lastPointer = 'mouse';
  btn.addEventListener('pointerdown', (e) => { lastPointer = e.pointerType; });
  btn.addEventListener('pointerenter', (e) => {
    if (e.pointerType === 'mouse') setOpen(true);
  });
  // Short delay so the mouse can travel from the photo to the box
  widget.addEventListener('pointerover', () => clearTimeout(closeTimer));
  widget.addEventListener('pointerleave', (e) => {
    if (e.pointerType !== 'mouse') return;
    clearTimeout(closeTimer);
    closeTimer = setTimeout(() => setOpen(false), 400);
  });

  if (closeBtn) {
    closeBtn.addEventListener('click', (e) => {
      e.stopPropagation();
      setOpen(false);
    });
  }

  const toggle = () => setOpen(message.classList.contains('hidden'));
  // The mouse already opened it on hover, so a click must not close it
  btn.addEventListener('click', () => (lastPointer === 'mouse' ? setOpen(true) : toggle()));
  btn.addEventListener('keydown', (e) => {
    if (e.key === 'Enter' || e.key === ' ') {
      e.preventDefault();
      toggle();
    }
  });
}



// ==========================================
// HERO TRANSPARENT VIDEO RENDERER (Hardware-Accelerated 60 FPS WebGL / Mobile Fix)
// ==========================================
function initHeroTransparentVideo() {
  const wrapper = document.getElementById('heroImageWrapper') || document.querySelector('.hero-image-wrapper');
  const video = document.getElementById('heroVideo') || (wrapper && wrapper.querySelector('video'));
  let canvas = document.getElementById('heroVideoCanvas');

  if (!wrapper || !video) return;

  if (!canvas) {
    canvas = document.createElement('canvas');
    canvas.id = 'heroVideoCanvas';
    canvas.className = 'hero-image hero-video-canvas';
    canvas.setAttribute('aria-hidden', 'true');
    wrapper.appendChild(canvas);
  }

  // Optimize canvas resolution for mobile & retina screens (super sharp, 60fps)
  const renderWidth = 540;
  const renderHeight = 540;
  canvas.width = renderWidth;
  canvas.height = renderHeight;

  // Try WebGL for 100% GPU-accelerated 60 FPS real-time chroma keying
  let gl = null;
  try {
    gl = canvas.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: false }) ||
         canvas.getContext('experimental-webgl', { alpha: true, antialias: true, premultipliedAlpha: false });
  } catch (e) {
    gl = null;
  }

  let useWebGL = false;
  let webglProgram = null;
  let videoTexture = null;

  if (gl) {
    const vsSource = `
      attribute vec2 a_pos;
      varying vec2 v_uv;
      void main() {
        gl_Position = vec4(a_pos, 0.0, 1.0);
        v_uv = (a_pos + 1.0) * 0.5;
        v_uv.y = 1.0 - v_uv.y;
      }
    `;

    // High precision GPU shader: keys out dark black background smoothly at 60 FPS
    const fsSource = `
      precision mediump float;
      uniform sampler2D u_tex;
      varying vec2 v_uv;
      void main() {
        vec4 col = texture2D(u_tex, v_uv);
        float maxC = max(col.r, max(col.g, col.b));
        // Soft key threshold for natural edge blend
        float a = smoothstep(0.038, 0.125, maxC);
        gl_FragColor = vec4(col.rgb, col.a * a);
      }
    `;

    function createShader(gl, type, source) {
      const s = gl.createShader(type);
      gl.shaderSource(s, source);
      gl.compileShader(s);
      return s;
    }

    const vs = createShader(gl, gl.VERTEX_SHADER, vsSource);
    const fs = createShader(gl, gl.FRAGMENT_SHADER, fsSource);
    webglProgram = gl.createProgram();
    gl.attachShader(webglProgram, vs);
    gl.attachShader(webglProgram, fs);
    gl.linkProgram(webglProgram);

    if (gl.getProgramParameter(webglProgram, gl.LINK_STATUS)) {
      gl.useProgram(webglProgram);
      const posBuf = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, posBuf);
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([
        -1, -1,  1, -1, -1,  1,
        -1,  1,  1, -1,  1,  1
      ]), gl.STATIC_DRAW);

      const aPos = gl.getAttribLocation(webglProgram, 'a_pos');
      gl.enableVertexAttribArray(aPos);
      gl.vertexAttribPointer(aPos, 2, gl.FLOAT, false, 0, 0);

      videoTexture = gl.createTexture();
      gl.bindTexture(gl.TEXTURE_2D, videoTexture);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);

      useWebGL = true;
    }
  }

  // 2D Canvas Fallback if WebGL isn't supported
  let ctx2d = null;
  if (!useWebGL) {
    ctx2d = canvas.getContext('2d', { willReadFrequently: true });
  }

  // Load static fallback frame immediately so mobile shows hero without delay
  const posterImg = new Image();
  posterImg.decoding = 'async';
  posterImg.onload = () => {
    wrapper.classList.add('canvas-alpha-active');
    if (useWebGL) {
      renderWebGLFrame(posterImg);
    } else if (ctx2d) {
      render2DFrame(posterImg);
    }
  };
  posterImg.src = '0822_frame.webp';

  function renderWebGLFrame(source) {
    if (!gl || !webglProgram || !videoTexture) return;
    try {
      gl.viewport(0, 0, renderWidth, renderHeight);
      gl.clearColor(0, 0, 0, 0);
      gl.clear(gl.COLOR_BUFFER_BIT);
      gl.bindTexture(gl.TEXTURE_2D, videoTexture);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, source);
      gl.drawArrays(gl.TRIANGLES, 0, 6);
    } catch (e) {}
  }

  function render2DFrame(source) {
    if (!ctx2d) return;
    ctx2d.clearRect(0, 0, renderWidth, renderHeight);
    try {
      ctx2d.drawImage(source, 0, 0, renderWidth, renderHeight);
      const imgData = ctx2d.getImageData(0, 0, renderWidth, renderHeight);
      const d = imgData.data;
      for (let i = 0; i < d.length; i += 4) {
        const m = Math.max(d[i], d[i+1], d[i+2]);
        if (m <= 12) d[i+3] = 0;
        else if (m < 36) d[i+3] = ((m - 12) * 255 / 24) | 0;
      }
      ctx2d.putImageData(imgData, 0, 0);
    } catch (e) {}
  }

  let rafId = null;
  let lastTime = -1;

  function renderLoop() {
    if (video.readyState >= 2) {
      wrapper.classList.add('canvas-alpha-active');
      wrapper.classList.remove('native-alpha-ready');

      if (video.currentTime !== lastTime) {
        lastTime = video.currentTime;
        if (useWebGL) {
          renderWebGLFrame(video);
        } else {
          render2DFrame(video);
        }
      }
    }
    rafId = requestAnimationFrame(renderLoop);
  }

  video.addEventListener('loadeddata', renderLoop);
  video.addEventListener('play', renderLoop);

  const triggerPlay = () => {
    if (video.paused) {
      video.play().catch(() => {});
    }
  };
  window.addEventListener('touchstart', triggerPlay, { once: true, passive: true });
  window.addEventListener('scroll', triggerPlay, { once: true, passive: true });

  video.play().catch(() => {});
  rafId = requestAnimationFrame(renderLoop);
}
