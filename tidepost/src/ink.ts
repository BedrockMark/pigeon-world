/** The animation stand. One drawing unit is 1/1600 of the picture width. */
export let c: CanvasRenderingContext2D;
export const { sin, cos, PI, sqrt, pow, abs, floor, exp } = Math;
export const tau = PI * 2;
export const cream = "#fff1c5",
  gold = "#f7ba58",
  ink = "#11203a",
  coral = "#e4432c";
export const sat = (x: number) => Math.max(0, Math.min(x, 1));
export const ease = (x: number) => sat(x) ** 2 * (3 - 2 * sat(x));
export const ramp = (x: number, a: number, b: number) => ease((x - a) / (b - a));
export const mix = (a: number, b: number, p: number) => a + (b - a) * p;
export const mod = (x: number, n: number) => ((x % n) + n) % n;
export function rand(i: number) {
  let n = (i * 1139 + 1471) | 0;
  n = Math.imul(n ^ (n >>> 16), 0x7feb352d);
  n = Math.imul(n ^ (n >>> 15), 0x846ca68b);
  return ((n ^ (n >>> 16)) >>> 0) / 4294967296;
}
export type Color = string | CanvasGradient | CanvasPattern;
export function begin(ctx: CanvasRenderingContext2D) {
  c = ctx;
  c.setTransform(1.2, 0, 0, 1.2, 0, 0);
  c.lineJoin = "round";
  c.lineCap = "round";
}
export function at(x: number, y: number, s = 1, r = 0, sy = s) {
  c.save();
  c.translate(x, y);
  if (r) c.rotate(r);
  c.scale(s, sy);
}
export function end() {
  c.restore();
}
export function alpha(a: number) {
  c.globalAlpha *= sat(a);
}
export function wash(...colors: string[]) {
  const g = c.createLinearGradient(0, 0, 0, 900);
  return stops(g, colors);
}
function stops(g: CanvasGradient, colors: string[]) {
  colors.forEach((color, i) => g.addColorStop(i / (colors.length - 1), color));
  return g;
}
export function grad(x: number, y: number, u: number, v: number, ...colors: string[]) {
  return stops(c.createLinearGradient(x, y, u, v), colors);
}
export function radial(x: number, y: number, r: number, ...colors: string[]) {
  return stops(c.createRadialGradient(x, y, 0, x, y, r), colors);
}
export function box(x: number, y: number, w: number, h: number, col: Color) {
  c.fillStyle = col;
  c.fillRect(x, y, w, h);
}
export function path(d: string, fill: Color | null, stroke?: Color, w = 1) {
  const p = new Path2D(d);
  if (fill) {
    c.fillStyle = fill;
    c.fill(p);
  }
  if (stroke) {
    c.strokeStyle = stroke;
    c.lineWidth = w;
    c.stroke(p);
  }
  return p;
}
export function line(d: string, col: Color, w = 1) {
  path(d, null, col, w);
}
export function rule(x: number, y: number, a: number, b: number, col: Color, w = 1) {
  c.beginPath();
  c.moveTo(x, y);
  c.lineTo(a, b);
  c.strokeStyle = col;
  c.lineWidth = w;
  c.stroke();
}
export function oval(x: number, y: number, rx: number, ry: number, col: Color, rot = 0) {
  c.beginPath();
  c.ellipse(x, y, rx, ry, rot, 0, tau);
  c.fillStyle = col;
  c.fill();
}
export function ring(x: number, y: number, rx: number, ry: number, col: Color, w = 1, rot = 0) {
  c.beginPath();
  c.ellipse(x, y, rx, ry, rot, 0, tau);
  c.strokeStyle = col;
  c.lineWidth = w;
  c.stroke();
}
export function halo(x: number, y: number, r: number, col = "#ffb43e66", ys = 1) {
  at(x, y, 1, 0, ys);
  c.globalCompositeOperation = "screen";
  oval(0, 0, r, r, radial(0, 0, r, col, col.slice(0, 7) + "00"));
  end();
}
export function star(x: number, y: number, s: number, col: Color = cream, r = 0) {
  at(x, y, s, r);
  path("M0 -1.4Q.06 -.12 1 0Q.08 .08 0 1.4Q-.08 .08 -1 0Q-.08 -.09 0 -1.4", col);
  end();
}
export const serif = '"Noto Serif SC","SimSun",serif';
export const brush = '"STKaiti","KaiTi",serif';
export function label(
  str: string,
  x: number,
  y: number,
  size: number,
  col: Color,
  font = serif,
  spacing = 0,
  weight = 500,
) {
  c.save();
  c.font = weight + " " + size + "px " + font;
  c.textAlign = "center";
  c.textBaseline = "middle";
  c.fillStyle = col;
  c.letterSpacing = spacing + "px";
  c.fillText(str, x + spacing * 0.5, y);
  c.restore();
}
export function wind(t: number, x: number, y: number, width: number, amount = 1) {
  at(x, y, width / 600, 0);
  alpha(amount);
  for (let j = 0; j < 3; j++) {
    c.beginPath();
    for (let i = 0; i <= 60; i++) {
      const k = i / 60;
      c.lineTo(k * 600, (25 + 5 * j) * sin(t * 1.7 - k * 7 + j * 0.27) + j * 6);
    }
    c.strokeStyle = grad(0, 0, 600, 0, "#fffade00", "#fff6be99", "#fffade00");
    c.lineWidth = j === 0 ? 2 : 1;
    c.stroke();
  }
  end();
}
export function dust(t: number, n = 100, col = cream, travel = 1) {
  for (let i = 0; i < n; i++) {
    const speed = rand(i + 584);
    const x = mod(1760 * rand(i + 51) + travel * t * (26 + 48 * speed), 1760) - 80;
    const y = mod(rand(i + 8) * 990 - 17 * t * speed + 26 * sin(i + t * 0.7), 990) - 45;
    c.save();
    alpha((0.35 + 0.31 * sin(t * 1.7 + i * 32)) * speed);
    if (i % 6 === 1) star(x, y, 3 + speed * 6, col, i + t * 0.4);
    else oval(x, y, 1 + 3 * speed, 1.6 * speed + 0.4, col, sin(i + 2 * t));
    c.restore();
  }
}

// Fixed fibres and pigment granulation stay registered to the paper between frames.
let stock: HTMLCanvasElement | undefined;
function ragPaper() {
  const tile = document.createElement("canvas");
  tile.width = tile.height = 1024;
  const ctx = tile.getContext("2d")!;
  const data = ctx.createImageData(1024, 1024);
  for (let j = 0; j < 1024; j++)
    for (let i = 0; i < 1024; i++) {
      const p = j * 1024 + i;
      const k =
        128 +
        (rand(p) - 0.5) * 125 +
        (rand(floor(i / 3) + 353 * floor(j / 3)) - 0.5) * 52 +
        19 * sin(i / 71 + sin(j / 41)) * cos(j / 60) +
        (rand(j + 978) - 0.5) * 11;
      data.data.set([k + 6, k + 2, k - 5, 255], p * 4);
    }
  ctx.putImageData(data, 0, 0);
  for (let i = 0; i < 14000; i++) {
    ctx.fillStyle = rand(i + 53) > 0.5 ? "#fff9df60" : "#100f3138";
    ctx.fillRect(rand(i) * 1024, rand(i + 40) * 1024, rand(i + 28) * 7, 0.45 + rand(i + 30));
  }
  return tile;
}
export function print() {
  c.save();
  stock ??= ragPaper();
  c.globalCompositeOperation = "overlay";
  alpha(0.235);
  box(0, 0, 1600, 900, c.createPattern(stock, "repeat")!);
  c.restore();
  at(800, 425, 1, 0, 0.72);
  oval(0, 0, 1200, 1200, radial(0, 0, 1120, "#0d102100", "#0d102100", "#0d102171"));
  end();
}
