// 3D hero for a HyperFrames composition. Every frame is drawn from HyperFrames time alone.
// Replace buildHero() with the object and shape the motion in renderAt(t).
import * as THREE from "three";
import { RoomEnvironment } from "./lib/jsm/RoomEnvironment.js";
import { RectAreaLightUniformsLib } from "./lib/jsm/lights/RectAreaLightUniformsLib.js";

const LOOP = Number(document.getElementById("root").dataset.duration); // seconds; motion repeats on this
const TEST = new URLSearchParams(location.search).has("test") || !!window.HERO_TEST; // one broad light only

// ---- Renderer
const canvas = document.getElementById("hero3d");
// Read the size once, before the renderer exists: setPixelRatio resizes the canvas itself, so reading
// canvas.width/height afterwards returns doubled values and skews the camera's aspect
const W = canvas.width / 2, H = canvas.height / 2; // the canvas is drawn at 2x for crisp edges
const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(2);
renderer.setSize(W, H, false);
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.VSMShadowMap;

const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(28, W / H, 0.1, 60);
// Where the hero sits in the frame, as a fraction of the frame from centre (+x = right, +y = up).
// The view is shifted rather than the camera turned, so perspective stays centred on the hero.
const FRAME_OFFSET = { x: 0.22, y: 0 };
function frameCamera(az, dist, elev, lookY) {
  camera.position.set(dist * Math.sin(az), elev, dist * Math.cos(az));
  camera.lookAt(0, lookY, 0);
  camera.setViewOffset(W, H, -FRAME_OFFSET.x * W, FRAME_OFFSET.y * H, W, H);
}

// ---- Studio light: environment reflections, a softbox for glossy highlights, a rim strip,
// and a directional key that only casts the soft shadows
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = TEST ? 0.12 : 0.4;
RectAreaLightUniformsLib.init();
const softbox = new THREE.RectAreaLight(0xfff3e4, TEST ? 9 : 7, 4.2, 2.6);
softbox.position.set(-2.8, 4.2, 3.0); softbox.lookAt(0, 0, 0); scene.add(softbox);
const keyLight = new THREE.DirectionalLight(0xfff1de, 1.5);
keyLight.position.set(-3.5, 4.5, 3.5);
keyLight.castShadow = true;
keyLight.shadow.mapSize.set(2048, 2048);
keyLight.shadow.radius = 9; keyLight.shadow.blurSamples = 20;
keyLight.shadow.bias = -0.0004; keyLight.shadow.normalBias = 0.02;
Object.assign(keyLight.shadow.camera, { left: -6, right: 7, top: 7, bottom: -6, near: 0.5, far: 26 }); // cover the whole motion
scene.add(keyLight);
if (!TEST) {
  scene.add(new THREE.HemisphereLight(0xfff0dc, 0x2a1408, 0.25));
  const rimStrip = new THREE.RectAreaLight(0xffaa66, 6, 0.9, 4.5);
  rimStrip.position.set(3.4, 1.4, -2.8); rimStrip.lookAt(0, 0.2, 0); scene.add(rimStrip);
}

// ---- Floor: shows only shadows, plus a soft contact blob under the hero
const FLOOR_Y = -1;
// Shadow strength and tint. Dark grounds: black at ~0.45. Light grounds: a warm dark tint at ~0.25,
// or the shadow looks grey and dirty (and match the page background in index.html's --ground).
const SHADOW_OPACITY = 0.45, SHADOW_COLOR = 0x000000;
const floor = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), new THREE.ShadowMaterial({ opacity: SHADOW_OPACITY, color: SHADOW_COLOR }));
floor.rotation.x = -Math.PI / 2; floor.position.y = FLOOR_Y; floor.receiveShadow = true; scene.add(floor);
const blobCanvas = document.createElement("canvas"); blobCanvas.width = blobCanvas.height = 256;
const bg = blobCanvas.getContext("2d"), grad = bg.createRadialGradient(128, 128, 10, 128, 128, 128);
grad.addColorStop(0, "rgba(0,0,0,0.75)"); grad.addColorStop(1, "rgba(0,0,0,0)"); bg.fillStyle = grad; bg.fillRect(0, 0, 256, 256);
const contact = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.6), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(blobCanvas), transparent: true, depthWrite: false }));
contact.rotation.x = -Math.PI / 2; contact.position.y = FLOOR_Y + 0.005; scene.add(contact);

// ---- Scene graph: root (position and squash) > hero (rotation). Add your meshes to `hero`.
const root = new THREE.Group(); scene.add(root);
const hero = new THREE.Group(); root.add(hero);

// ---- Motion helpers, all functions of t (declared before the hero code uses them)
const TAU = Math.PI * 2;
const clamp01 = (x) => Math.min(1, Math.max(0, x));
const smooth = (a, b, x) => { const t = clamp01((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const easeInOut = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const easeOutBack = (x) => { const c = 1.6; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
// Loop-periodic wave: n is a whole number of cycles per loop, so the motion repeats exactly
const wave = (t, n, phase) => Math.sin((TAU * n * t) / LOOP + phase);
// Seeded randomness for scatter (leaves, crumbs, sparks): same values on every render
const rng = (seed) => () => { seed |= 0; seed = (seed + 0x6d2b79f5) | 0; let x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; };

// ---- PBR loading. Put a set in assets/tex/<name>/ and list the maps it has (check fails on any
// 404, so never probe for optional files). Base colour is sRGB; every other map is linear.
const loader = new THREE.TextureLoader();
const tex = (url, srgb) => loader.loadAsync(url).then((t) => {
  t.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace;
  t.wrapS = THREE.RepeatWrapping; t.anisotropy = renderer.capabilities.getMaxAnisotropy(); return t;
});
const SLOTS = { BaseColor: "map", "Normal-OpenGL": "normalMap", Roughness: "roughnessMap", Height: "displacementMap", Alpha: "alphaMap" };
async function pbr(name, maps = ["BaseColor", "Normal-OpenGL", "Roughness"]) {
  const loaded = await Promise.all(maps.map((m) => tex(`assets/tex/${name}/${m}.png`, m === "BaseColor")));
  const params = {};
  maps.forEach((m, i) => { params[SLOTS[m]] = loaded[i]; });
  if (params.roughnessMap) params.roughness = 1; // the map carries it; scale down for a glossier finish
  return params;
}

// =====================================================================================
// HERO: replace this whole section (buildHero and animate) with your object and its motion.
// Everything above is the engine: renderer, light, shadows, floor, helpers. Keep it.
// =====================================================================================
const RADIUS = 1;

// Build the object once. Add meshes to `hero` and mark them shadowed.
// With a PBR set: const skin = await pbr("skin"); new THREE.MeshPhysicalMaterial({ ...skin, roughness: 0.6 })
async function buildHero() {
  // Placeholder: a waxy orange sphere
  const mat = new THREE.MeshPhysicalMaterial({ color: 0xf26622, roughness: 0.45,
    clearcoat: 0.6, clearcoatRoughness: 0.2, sheen: 0.35, sheenRoughness: 0.5, sheenColor: new THREE.Color(0xffa060) });
  const mesh = new THREE.Mesh(new THREE.SphereGeometry(RADIUS, 128, 96), mat);
  mesh.castShadow = mesh.receiveShadow = true;
  hero.add(mesh);
}

// Pose everything for time t (0 ≤ t < LOOP): the hero, any parts, the contact blob and the camera.
// Placeholder motion: a drop-in that lands on frame 0 squashed, two hops, and a periodic tumble.
const DROP_LEN = 1.6, DROP_H = 3.9;
function bounce(t) {
  const dropStart = LOOP - DROP_LEN;
  if (t >= dropStart) { const p = (t - dropStart) / DROP_LEN; return { h: DROP_H * (1 - p * p), sy: 1 + 0.08 * p, fall: 1 - p }; }
  let h = 0;
  if (t < 0.42) h = 0.5 * Math.sin((Math.PI * t) / 0.42); else if (t < 0.66) h = 0.12 * Math.sin((Math.PI * (t - 0.42)) / 0.24);
  let sy = 1 - 0.16 * Math.exp(-((t / 0.07) ** 2)) - 0.07 * Math.exp(-(((t - 0.42) / 0.06) ** 2)) - 0.03 * Math.exp(-(((t - 0.66) / 0.05) ** 2));
  if (t > 0.66) sy += 0.02 * Math.exp(-(t - 0.66) * 5) * Math.sin((t - 0.66) * 28);
  return { h, sy, fall: 0 };
}
function animate(t) {
  const { h, sy, fall } = bounce(t);
  hero.rotation.set(0.25 + 0.1 * wave(t, 2, 0.7) + 2.4 * fall * fall, -TAU * t / LOOP + 0.3 * wave(t, 3, 0.9), 0.08 * wave(t, 3, 1.3) - 1.6 * fall * fall);
  const sxz = 1 / Math.sqrt(sy); // squash and stretch, volume-preserving, about the contact point
  root.scale.set(sxz, sy, sxz);
  root.position.y = FLOOR_Y + RADIUS * sy + h;
  contact.scale.setScalar(1 + 0.35 * h);
  contact.material.opacity = SHADOW_OPACITY * 2 * Math.max(0, 1 - h / 3);
  frameCamera(0.18 * wave(t, 1, 0), 9.0, 1.9, -0.25); // a slow periodic orbit
}
// ===================================== end HERO ======================================

let ready = false;
const build = buildHero().then(() => { ready = true; return renderer.compileAsync(scene, camera); });
window.__hf = window.__hf || {};
window.__hf.buildReady = window.__hf.buildReady || {};
window.__hf.buildReady.hero = build;

function renderAt(t) {
  if (!ready) return;
  animate(((t % LOOP) + LOOP) % LOOP);
  renderer.render(scene, camera);
}
window.addEventListener("hf-seek", (e) => renderAt(e.detail.time));
build.then(() => renderAt(0));
