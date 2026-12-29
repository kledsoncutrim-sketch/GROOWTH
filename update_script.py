with open('script.js', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace initHeroTransparentVideo
start_marker = '// HERO TRANSPARENT VIDEO RENDERER (iOS / Mobile Fix)'
end_marker = 'rafId = requestAnimationFrame(checkAndRenderVideo);\n}'

new_fn = '''// HERO TRANSPARENT VIDEO RENDERER (Hardware-Accelerated 60 FPS WebGL / Mobile Fix)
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
}'''

# Find the start index
idx_start = code.find(start_marker)
if idx_start != -1:
    code_before = code[:idx_start]
    # Find the end of initHeroTransparentVideo
    idx_end = code.find(end_marker, idx_start)
    if idx_end != -1:
        code_after = code[idx_end + len(end_marker):]
        new_code = code_before + new_fn + code_after
        with open('script.js', 'w', encoding='utf-8') as f:
            f.write(new_code)
        print("Updated script.js successfully!")
    else:
        print("Could not find end marker")
else:
    print("Could not find start marker")

