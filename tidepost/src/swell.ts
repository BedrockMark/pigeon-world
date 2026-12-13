import {
  c,
  at,
  end,
  alpha,
  grad,
  halo,
  oval,
  ring,
  path,
  line,
  rule,
  box,
  star,
  sin,
  cos,
  cream,
  ink,
  gold,
  rand,
  mod,
  dust,
  ramp,
  wind,
  tau,
  exp,
  PI,
  radial,
} from "./ink";
import { ocean, sky, cirrus, hills, row, tower, beam, bunting, cloud } from "./harbor";
import { boat, pip, whale, blink, shell, drop, papers } from "./cast";
import { sill, chime } from "./post";

export function trial(t: number) {
  at(801, 367, 1.065);
  at(-800, -450);
  sill(t);
  chime(t, 268, 237, 0.86);
  const disappoint = ramp(t, 4.92, 6.7);
  const flinch = exp(-((t - 4.47) ** 2) / 0.075);
  pip(t, 460, 544 - 54 * flinch, 1.51, -0.1 * flinch + 0.084 * disappoint, {
    look: 1,
    tilt: 0.12 + 0.06 * cos(t * 5) + 0.46 * disappoint - 0.41 * flinch,
    blink: Math.max(blink(t, 0.5, 2.3, 4.46, 7.47), ramp(t, 5.5, 6) - ramp(t, 7.1, 7.5)),
    reach: 0.5 * flinch,
  });
  for (let i = 0; i < 3; i++) {
    const x = 762 + i * 227;
    const active = exp(-((t - 0.92 - i * 1.18) ** 2) / 0.18) + exp(-((t - 4.35) ** 2) / 0.22);
    oval(x, 767, 110, 11, "#28172b8d");
    boat(
      x,
      717 - 155 * active,
      1.09,
      -0.19 * active * cos(8 * t + i),
      i,
      0.42 + 0.56 * active,
      active,
    );
    halo(x, 672, 150, papers[i] + "36");
  }
  dust(t, 85);
  end();
  end();
}

// Memory in a single brass porthole. A little bird falls asleep on the downbeat.
export function lullaby(t: number) {
  box(0, 0, 1600, 900, radial(800, 423, 965, "#bb6542", "#4b2734", "#151528"));
  at(800, 415, 1.03 + t * 0.014);
  for (let j = 0; j < 7; j++)
    ring(0, 0, 354 + j * 12, 354 + j * 12, j % 2 ? "#754331" : "#f6b755", j === 2 ? 8 : 2);
  for (let j = 0; j < 36; j++) {
    at(0, 0, 1, (tau * j) / 36 + 0.04 * t);
    oval(0, 397, 6, 6, gold);
    rule(-3, 394, 3, 400, ink, 2);
    if (j % 3 === 0) star(0, 441, 14);
    end();
  }
  c.save();
  c.beginPath();
  c.arc(0, 0, 355, 0, tau);
  c.clip();
  at(-800, -450);
  sky(t, "sunset", 928, 302, 79);
  cloud(688, 439, 0.67, "#ffeabf8c");
  for (let j = 0; j < 8; j++) {
    const y = 444 + 27 * j;
    c.beginPath();
    c.moveTo(335, 930);
    for (let i = 350; i < 1280; i += 5)
      c.lineTo(i, y + (23 + 3 * j) * sin(i * 0.019 - t * 2 + j * 0.4) + 9 * sin(i * 0.041 - t * 4));
    c.lineTo(1280, 950);
    c.fillStyle = grad(0, y - 31, 0, y + 105, "#a8caae", "#367a87", "#254062");
    c.fill();
    c.strokeStyle = cream;
    c.lineWidth = 4;
    c.stroke();
  }
  at(780 + 24 * sin(t * 2), 495 + 22 * sin(t * 2), 1, 0.088 * sin(t * 2));
  pip(t, -83, -50, 0.88, 0.16, { tilt: 0.17 + 0.093 * sin(t * 2), blink: blink(t, 1, 3.4) });
  pip(t, 93, -11, 0.52, 0.05, { left: true, tilt: -0.1, blink: ramp(t, 1, 2.6) });
  path(
    "M-272 -22Q-3 26 282 -18L219 62Q-9 113 -210 69Z",
    grad(0, 0, 0, 83, "#c6502c", "#622635"),
    ink,
    4,
  );
  line("M-272 -22Q-3 26 282 -18", cream, 7);
  for (let j = -3; j <= 3; j++) {
    oval(j * 58, 34 - j * j, 14, 14, ink);
    ring(j * 58, 34 - j * j, 14, 14, gold, 3);
  }
  end();
  box(0, 0, 1600, 900, "#f4ae5733");
  end();
  c.restore();
  end();
  for (let j = 0; j < 3; j++) {
    wind(t, -186, 390 + j * 67, 650, 0.58);
    wind(t, 1154, 390 + j * 67, 650, 0.58);
  }
  dust(t, 172, gold);
}

export function lantern(t: number) {
  sky(t, "night", 1290, 243, 94);
  cirrus(t, "night");
  hills(t, "night", t * 19);
  row(4, 650, 116, 47 * t);
  const p = ramp(t, 0, 6);
  const x = 449 - 155 * p,
    y = 355 + 34 * p;
  const d = 0.29 * sin(t * 2.094 - 1.25);
  beam(t, x, y, d, 1);
  tower(t, x, y, 2.24 + 0.56 * p);
  pip(t, 836 + p * 402, 448 + 66 * sin(2.094 * t) - p * 70, 0.96, -0.11, {
    fly: 1,
    tilt: -0.18 * cos(t * 2),
    blink: blink(t, 2.24, 4.3),
    coo: blink(t, 0.43, 0.59, 3.43, 3.59),
  });
  for (let i = 0; i < 3; i++) {
    const u = ramp(t - 0.24 * i, 1.6, 5.8);
    boat(
      x + 363 + u * 899 + 155 * i,
      663 - u * 391 + 54 * sin(t * 2 - i * 0.37),
      0.67,
      0.14 * sin(t * 2 + i),
      i,
      0.85,
      u,
    );
  }
  dust(t, 218);
  halo(x, y, 392, "#ffc64464");
}
export function answer(t: number) {
  sky(t, "night", 1094, 264, 95);
  cirrus(t, "night");
  hills(t, "night", 24 * t, 47);
  const v = ramp(t, 0, 8);
  const x = 515 - 128 * v,
    y = 322 + 120 * v;
  row(2, 567, 74, 75 * v, false, 0.25 + 0.74 * ramp(t, 0.12, 3));
  beam(t, x, y, 0.14 + 0.33 * cos((t * tau) / 4), 1);
  tower(t, x, y, 1.22 - 0.27 * v);
  row(3, 696, 123, 160 * v, false, 0.13 + 0.87 * ramp(t, 1.3, 3.66));
  row(4, 821, 163, 270 * v, false, 0.05 + 0.94 * ramp(t, 2.1, 4.35));
  for (let j = 0; j < 68; j++) {
    const origin = rand(j + 31) * 1630;
    const k = ramp(t - (2 * origin) / 1600 - 3 * rand(j + 16), 0.25, 5.1);
    if (k === 0) continue;
    const u = origin + 320 * k;
    const h = 712 + 139 * rand(j) - k * 717 + 46 * cos(u * 0.007 + t * 3);
    boat(
      u,
      h,
      (0.17 + rand(j) * 0.33) * ramp(k, 0, 0.1),
      -0.23 + 0.2 * cos(j + t * 2),
      j % 3,
      0.84,
    );
  }
  pip(t, 460 + t * 143, 400 + 65 * cos(2.1 * t) - t * 21, 0.43 + 0.2 * v, -0.12, {
    fly: 1,
    tilt: -0.09,
  });
  bunting(t, -138, 632, 948, 201, true);
  bunting(t, 1241, 688, 839, 137, true);
  dust(t, 185);
}

// Three strands of coloured mail follow one travelling swell.
function train(
  t: number,
  y: number,
  amp: number,
  size: number,
  n: number,
  phase: number,
  slope: number,
) {
  const h = (x: number) =>
    y +
    amp * sin(x * 0.0047 - 1.39 * t + phase) +
    0.24 * amp * cos(x * 0.008 - 0.96 * t + phase) -
    x * slope;
  for (let k = 0; k < 5; k++) {
    c.beginPath();
    for (let x = -60; x <= 1670; x += 8) c.lineTo(x, h(x) + k * 6 + 8 * sin(x * 0.009 - t * 2 + k));
    c.strokeStyle = k % 2 ? "#fff6c19d" : "#83f4f182";
    c.lineWidth = k === 1 ? 2.8 : 1.2;
    c.stroke();
  }
  for (let i = 0; i < n; i++) {
    const x = mod((i * 2350) / n + rand(i + 362) * 93 + (149 + size * 142) * t, 2350) - 356;
    const d = rand(i + 61);
    const a = h(x) + (rand(i + 17) - 0.5) * (40 + size * 146);
    const r = Math.atan((h(x + 8) - h(x - 8)) / 16);
    const s = (0.1 + 0.9 * d ** 1.88) * size;
    boat(x, a, s, r * 0.75, i % 3, 0.9);
    for (let j = 0; j < 3; j++) {
      const u = x - 147 * rand(i + j + 28);
      star(
        u,
        h(u) + 130 * size * (rand(61 * j + i) - 0.5),
        1 + rand(i + j + 600) * 5,
        cream,
        t + i,
      );
    }
  }
}
export function flotilla(t: number) {
  const p = ramp(t, 0, 9);
  sky(t, "night", 1255 - 266 * p, 272 + p * 112, 159);
  cirrus(t, "night", 270 * t);
  hills(t, "night", 47 * t, 173 + t * 25);
  train(t, 365, 79, 0.27, 99, 3, 0.12);
  train(t, 645, 136, 0.5, 67, 0, 0.25);
  const x = 225 + t * 134;
  pip(
    t,
    x,
    414 + 95 * sin(x * 0.0047 - 1.39 * t) - t * 13,
    0.9 + 0.26 * sin(t * 0.6),
    -0.17 + 0.15 * cos(t),
    { fly: 1, tilt: -0.11, blink: blink(t, 2.14, 6.27) },
  );
  for (let j = 0; j < 7; j++)
    cloud(
      mod(rand(j) * 2700 - 157 * t, 2700) - 560,
      811 + j * 24,
      1.67,
      j % 2 ? "#4787a3" : "#214c71",
    );
  train(t, 863, 114, 0.87, 28, 2, 0.12);
  dust(t, 306, cream, 3.1);
}

export function tide(t: number) {
  sky(t, "night", 1167, 326, 191);
  ocean(t, 93, 18 * t);
  for (let i = 0; i < 6; i++)
    cloud(rand(i) * 2352 - 450 - t * 33, 660 + rand(i + 66) * 216, 1.29, "#93c5c7c7");
  const p = ramp(t, 0, 8);
  train(t + 4, 391, 87, 0.29, 110, 2, 0.13);
  whale(
    t,
    1556 - 699 * p,
    486 + 74 * cos(t * 1.4),
    0.95 + 0.16 * sin(0.45 * t),
    -0.135 + 0.16 * sin(1.42 * t),
    blink(t, 4.17, 7.12),
  );
  const xx = 92 + 150 * p;
  pip(t, xx, 454 + 56 * sin(2 * t), 0.47, 0.086 * cos(2 * t), { fly: 1, tilt: 0.1 });
  train(t + 4, 713, 129, 0.47, 83, 0.25, 0.05);
  dust(t, 272);
  cloud(917 + 104 * t, 944, 2.25, "#164365");
  cloud(123 + 36 * t, 887, 1.74, "#153755");
}

export function ear(t: number) {
  sky(t, "night", 342, 316, 161);
  cirrus(t, "night");
  const p = ramp(t, 0, 7);
  for (let i = 0; i < 3; i++) {
    cloud(166 + i * 739 - 39 * t, 734 + i * 39, 1.28, "#6da9b896");
  }
  const rest = ramp(t, 0.6, 1.77) - ramp(t, 3.66, 4.33);
  whale(
    t * 0.65,
    1720 + 53 * p,
    376 + 14 * sin(t * 1.6),
    2.17,
    0.025 * cos(t * 1.57),
    rest,
    0.44 + 0.5 * p,
  );
  pip(t, 375 + 122 * p, 438 + 31 * sin(t * 2), 1.14, -0.09, {
    fly: 1,
    tilt: 0.24 * ramp(t, 3.52, 4.6) - 0.14,
    blink: blink(t, 1.23, 4.16, 5.53),
    coo: blink(t, 6, 6.17),
  });
  for (let j = 0; j < 3; j++) {
    const x = 509 + t * 91 + j * 158;
    boat(
      x,
      601 + 57 * sin(t * 1.84 + j) - 25 * j,
      0.54,
      0.16 * cos(t * 1.84 + j),
      j,
      0.94,
      0.42 * rest,
    );
  }
  dust(t, 160);
  if (t > 5.9) {
    c.save();
    alpha(ramp(t, 5.9, 7));
    box(0, 0, 1600, 900, "#09253f");
    c.restore();
  }
}

export function returnStroke(t: number) {
  sky(t, "night", 447, 428, 169);
  cirrus(t, "night");
  const windup = ramp(t, 0, 3.5),
    slap = ramp(t, 3.5, 4.25);
  const lift = windup - slap;
  ocean(t, 199 - 99 * lift + 105 * exp(-((t - 4.34) ** 2) / 0.09));
  const x = 939 - t * 24;
  whale(
    t * 0.53,
    x,
    408 + 104 * lift - 75 * slap,
    1.05,
    0.04 + 0.32 * windup - 0.93 * slap,
    0.6 * lift,
  );
  for (let i = 0; i < 5; i++) wind(t, 782 + i * 111, 273 + i * 57, 694, 1 - lift);
  pip(t, 145 + 42 * windup, 345 + 90 * windup + 27 * cos(t * 2.7), 0.43, 0.11, {
    fly: 1,
    tilt: -0.3,
  });
  dust(t, 196);
  for (let i = 0; i < 343; i++) {
    const a = rand(i + 840) * PI;
    const d = t - 4.08 - rand(i) * 0.82;
    if (d < 0) continue;
    const speed = 220 + rand(i + 483) * 588;
    const u = 1224 + cos(a) * speed * d;
    const v = 104 + (speed * sin(a) - 175) * d + 95 * d * d;
    if (v < 84) continue;
    const m = 0.17 + 0.54 * rand(i + 310);
    if (i % 3 === 0) drop(u, v, m);
    else star(u, v, 15 * m, cream, t * 1.4);
  }
  if (t < 1) {
    c.save();
    alpha(1 - ramp(t, 0, 0.75));
    box(0, 0, 1600, 900, "#09253f");
    c.restore();
  }
  if (t >= 4) {
    c.save();
    alpha(0.88 * exp(-((t - 4.24) ** 2) / 0.16));
    box(0, 0, 1600, 900, cream);
    c.restore();
    halo(1214, 126, 686, "#bcfff48f");
  }
  for (let i = 0; i < 3; i++) cloud(328 + i * 783 - t * 63, 846, 1.79, "#265674");
}

function rain(t: number, n: number, weight: number) {
  c.save();
  alpha(weight);
  for (let i = 0; i < n; i++) {
    const z = rand(i + 61);
    const h = mod(1260 * rand(i + 113) + t * (462 + 523 * z), 1260) - 195;
    const x = mod(1800 * rand(i) - 0.19 * h, 1840);
    rule(x, h, x - 8 * z, h + 44 * z, "#ccfffc86", 0.6 + 2.2 * z * z);
    if (i % 14 === 0) oval(x - 8 * z, h + 44 * z, 1.7 * z, 5 * z, cream, 0.16);
  }
  c.restore();
}
export function descent(t: number) {
  const p = ramp(t, 0, 6);
  sky(t, "night", 1039, 608 - 342 * p, 127);
  ocean(t, 207 - 382 * p);
  cirrus(t, "night", t * 38);
  hills(t, "night", 28 * t, 520 - 466 * p);
  row(1, 1233 - p * 495, 106, 42 * t);
  rain(t, 255, p);
  for (let i = 0; i < 64; i++) {
    const y = mod(1340 * rand(i + 311) + t * (190 + 200 * rand(i)), 1340) - 172;
    const x = rand(i) * 1900 - 0.19 * y;
    drop(x, y, 0.21 + rand(i + 421) * 0.95, 0.9);
  }
  const y = 152 + 91 * t;
  at(818 - 16 * t, y, 2.3 + 0.76 * sin(t * 0.57), 0.16);
  halo(0, 0, 134, "#fafd9a91");
  drop(0, 0, 1.83);
  star(-7, -6, 13);
  end();
}
export function reply(t: number) {
  const p = ramp(t, 0, 7);
  sky(t, "night", 551, 247, 127);
  cirrus(t, "night", t * 31);
  hills(t, "night", 89 * p);
  row(2, 564, 88, 116 * p);
  rain(t, 325, 0.65);
  beam(t, 1066 - 91 * p, 280, -3.32 + 0.34 * sin(t * 1.44), 0.85);
  tower(t, 1066 - 91 * p, 280, 1.04 + 0.14 * p);
  row(3, 677, 138, 156 * p);
  row(7, 793, 170, 245 * p);
  for (let i = 0; i < 14; i++)
    boat(
      mod(rand(i) * 2050 + 56 * t, 2000) - 220,
      720 - 71 * t + 117 * sin(i * 4 + t),
      0.12 + 0.3 * rand(i + 62),
      0.08 * sin(i + t),
      i % 3,
    );
  bunting(t, -170, 521, 1092, 243, true);
  bunting(t, 1300, 529, 889, 150, true);
  pip(t, 151 + 206 * t, 237 + 56 * t + 42 * sin(t * 2), 0.59 + 0.1 * p, 0.31, {
    fly: 1,
    tilt: 0.14,
  });
  rain(t + 1, 311, 0.9);
  dust(t, 88);
}
export function coda(t: number) {
  at(800, 380, 1.02 + 0.083 * ramp(t, 0, 6));
  at(-800, -450);
  sill(t, true);
  rain(t, 277, 0.71);
  chime(t, 314, 191, 0.76);
  pip(t, 495, 544, 1.43, 0.053, {
    tilt: 0.19 + 0.14 * sin(t * 1.5),
    look: 0.82,
    blink: Math.max(blink(t, 1.6, 3.09), ramp(t, 4.15, 4.59)),
    coo: blink(t, 3.59, 3.74),
  });
  oval(1000, 751, 323, 51, grad(0, 706, 0, 806, "#348699", "#84d2bc", "#1f748b"));
  ring(1000, 751, 323, 51, "#fff8c785", 3);
  shell(1204, 674, 0.93, 0.04);
  for (const a of [0.77, 2.38, 3.99, 5.6]) {
    const k = t - a;
    if (k < 0 && k >= -1.15) drop(969, 742 + 1008 * k + 214 * k * k, 1.11);
    if (k >= 0 && k < 1.6) {
      c.save();
      alpha(1 - k / 1.6);
      for (let j = 0; j < 3; j++)
        ring(970, 748, 15 + 155 * k - 4 * j, 4 + k * 29 - j * 2, cream, 2.4);
      c.restore();
    }
  }
  boat(829 + 14 * sin(t * 3.9), 718 + 9 * cos(t * 3.9), 0.99, 0.14 * sin(t * 3.9), 3, 0.9);
  dust(t, 78);
  end();
  end();
  const fade = ramp(t, 5.21, 6.92);
  c.save();
  alpha(fade);
  box(0, 0, 1600, 900, "#071528");
  c.restore();
}
