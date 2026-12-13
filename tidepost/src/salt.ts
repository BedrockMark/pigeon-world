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
} from "./ink";
import { sky, cirrus, hills, row, cloud, bunting } from "./harbor";
import { boat, pip, blink, shell, drop, papers } from "./cast";

function wreck(t: number, x: number, y: number, s: number) {
  at(x, y, s, 0.102);
  const pole = "#613339",
    hull = "#9e4631";
  for (let j = 0; j < 2; j++) {
    at(j * 255 - 97, 0, 1 - j * 0.22);
    rule(0, -78, 0, -520, pole, 12);
    rule(-147, -379, 126, -407, pole, 8);
    for (let i = 0; i < 6; i++) rule(0, -489, -204 + i * 68, -103, pole, 2);
    line("M-140 -379Q-43 -310 126 -407M-34 -491H45", pole, 4);
    at(0, -520, 1, 0.09 * sin(t * 3 + j));
    path("M0 0Q52 -12 114 11L76 14L88 31Q35 13 0 47Z", "#c64024");
    end();
    if (j === 0) {
      line("M0 -501Q142 -318 254 -394Q287 -289 385 -98", pole, 3);
      line("M-458 -169Q-210 -178 2 -488", pole, 4);
      path(
        "M-143 -377L97 -400Q29 -331 68 -261L22 -287L14 -258L-31 -298L-37 -265L-95 -288L-123 -234Q-154 -290 -143 -377",
        grad(-133, 0, 30, 0, "#fff0bc", "#e7ad6e", "#b6683d"),
        pole,
        3,
      );
      line("M-117 -378Q-121 -321 -85 -296M-57 -384Q-61 -312 -41 -294", "#fcdea3", 4);
    }
    end();
  }
  // The deck has subsided into the salt. Its ribs still hold their curve.
  box(100, -179, 177, 85, hull);
  for (let i = 0; i < 6; i++) box(111 + i * 28, -168, 18, 31, ink);
  rule(92, -181, 289, -181, pole, 10);
  const shape = path(
    "M-412 -153Q37 -41 362 -161L333 -63Q100 91 -230 33Q-310 29 -412 -153Z",
    grad(0, -142, 0, 47, "#643135", "#ad5131", "#422a34"),
    pole,
    6,
  );
  c.save();
  c.clip(shape);
  for (let i = 0; i < 14; i++) {
    at(0, 17 * i - 29);
    line("M-408 -141Q-30 -44 364 -148", "#ed9f6188", 2.1);
    end();
  }
  for (let i = 0; i < 17; i++) rule(-402 + i * 50, -152, -291 + i * 37, 63, "#3c1e2b7d", 6);
  c.restore();
  line("M-489 -177Q-23 -37 371 -161", pole, 15);
  line("M-489 -186Q-23 -46 371 -170", "#f5b669", 4);
  for (let i = 0; i < 10; i++) {
    const u = i * 63 - 280,
      v = -62 - (u / 54) ** 2;
    oval(u, v, 13, 13, ink);
    ring(u, v, 13, 13, "#d48d4b", 4);
  }
  end();
}

function sand(t: number) {
  sky(t, "dawn", 1218, 312, 130);
  cirrus(t, "dawn", t * 20);
  hills(t, "dawn", t * 42, -114);
  path(
    "M-400 541Q300 500 833 521T2200 519V1320H-400Z",
    grad(0, 503, 0, 940, "#ffeca7", "#ed9f5c", "#bd5537"),
  );
  for (let i = 0; i < 315; i++) {
    const v = rand(i + 620);
    const x = mod(rand(i) * 2060 - t * (14 + 98 * v), 2060) - 320;
    rule(
      x,
      529 + v * 400,
      x + rand(i + 139) * 220 * v,
      529 + v * 400,
      i % 4 ? "#ffe5a868" : "#a64d3d7c",
      1 + v * 3,
    );
  }
}
function piling(x: number, y: number, s: number) {
  at(x, y, s, 0.045);
  box(-41, -190, 82, 225, grad(-42, 0, 41, 0, "#a85c36", "#6a3732", "#2c2433"));
  oval(0, -190, 41, 12, "#eb9852");
  for (let i = 0; i < 13; i++)
    rule(-40 + 6 * i, -163, -41 + i * 6, 19, "#331e2c73", 1 + rand(i) * 3);
  for (let i = 0; i < 4; i++) {
    at(0, i * 11);
    line("M-41 -138Q-20 -122 40 -140", ink, 14);
    line("M-41 -140Q-20 -124 40 -142", "#c78149", 10);
    end();
  }
  end();
}
export function salt(t: number) {
  sand(t);
  at(1418 - t * 27, 551, -0.31, 0, 0.31);
  alpha(0.59);
  wreck(t, 0, 0, 1);
  end();
  const x = 726 - 48 * t;
  oval(x + 142, 637, 534, 24, "#974f3a9c");
  wreck(t, x, 622, 1.09);
  path(
    "M0 682Q305 617 743 685T1600 662V1000H0Z",
    grad(0, 635, 0, 907, "#ffdb88", "#ce7344", "#894036"),
  );
  for (let i = 0; i < 95; i++) {
    const k = rand(i + 56);
    const u = mod(rand(i) * 1850 - t * 104, 1850) - 130;
    oval(u, 721 + k * 217, k * 36 + 14, k * 3, "#ffe7a88d");
  }
  for (let i = 0; i < 7; i++) {
    at(i * 470 - 122 * t, 770, 1.46);
    line("M0 -125Q170 -18 322 -125", "#4e2d31", 8);
    piling(0, 0, 1);
    end();
  }
  const p = ramp(t, 0, 9);
  pip(t, -124 + 1670 * p, 86 + 494 * p - 53 * sin(4 * t) * p, 0.39 + 0.22 * p, 0.42 - 0.45 * p, {
    fly: 1,
    tilt: 0.28,
    look: 1,
  });
  for (let i = 0; i < 4; i++)
    wind(t, mod(2300 * rand(i) + 215 * t, 2520) - 850, 500 + i * 64, 850, 0.69);
  dust(t, 137, cream, 3.4);
  c.save();
  alpha(1 - ramp(t, 0, 0.95));
  box(0, 0, 1600, 900, "#ffe2ac");
  c.restore();
}
export function listen(t: number) {
  const k = ramp(t, 0, 7);
  at(800, 450, 1 + 0.24 * k);
  at(-800, -450);
  sand(0);
  at(1310, 552, 0.41);
  alpha(0.76);
  wreck(t, 0, 0, 1);
  end();
  line("M-60 231Q19 215 185 282T481 334", "#6c362b", 11);
  piling(172, 644, 2.77);
  for (let i = 0; i < 80; i++) {
    const s = rand(i + 194);
    oval(
      rand(i) * 1790 - 65,
      719 + s * 173,
      4 + s * 18,
      2 + 7 * s,
      i % 2 ? "#894336" : "#ffbf70",
      -0.13,
    );
  }
  shell(316, 672, 0.28, 0.35);
  oval(626, 667, 301, 25, "#8d453c75");
  oval(926, 650, 144, 17, "#7331349b");
  const lean = ramp(t, 0.35, 2.55) - ramp(t, 5.4, 7.3);
  // Pivot about his feet and aim the opening at his cheek.
  const bow = 0.54 * lean;
  pip(t, 550 + 210 * sin(bow), 668 - 210 * cos(bow), 1.47, bow, {
    tilt: 0.11 * lean,
    blink: Math.max(blink(t, 0.64, 5.5, 7.3), ramp(t, 2.1, 2.65) - ramp(t, 4.85, 5.1)),
    look: 1,
  });
  at(1036, 539, -1, 0.49, 1);
  shell(0, 0, 1.47);
  end();
  for (let j = 0; j < 4; j++) {
    at(0, 0);
    alpha(ramp(t, 2.25, 3.1) - ramp(t, 4.76, 6.1));
    wind(t, 525 + mod(t * 205 + j * 116, 280), 480 + j * 32, 279 + j * 40);
    end();
  }
  dust(t, 158, cream, 1.5);
  end();
  end();
}

function reed(t: number, x: number, y: number, s: number, h: number, id: number, near = false) {
  const bend = 0.31 * sin(t * 2.2 - x * 0.005) + 0.13 * cos(t * 3.7 - x * 0.008) + 0.1;
  at(x, y, s, bend + 0.08 * rand(id));
  const stem = near ? "#51373a" : "#867440";
  const light = near ? "#d27833" : "#ffe296";
  line("M0 0Q-25 -120 24 -" + h, stem, 5);
  at(24, -h, 1, 0.21 + 0.07 * sin(t * 3 + id));
  path("M-4 19Q-31 -43 -1 -123Q17 -91 5 10Z", grad(-12, 0, 12, 0, stem, light));
  for (let i = 0; i < 18; i++) {
    const a = i % 2 ? 1 : -1;
    rule(a * 2, -5 * i, a * (11 + rand(i + id) * 11), -6 * i - 12, light, 2);
  }
  end();
  path("M-4 -40Q-45 -194 -120 -241Q-79 -165 -4 -20", stem);
  path("M-3 -74Q21 -213 93 -243Q34 -212 -3 -47", stem);
  end();
}
function marsh(t: number) {
  sky(t, "sunset", 1083, 305, 137);
  cirrus(t, "sunset", 38 * t);
  hills(t, "sunset", t * 36, 6);
  for (let j = 0; j < 4; j++) {
    const y = 540 + j * 125;
    for (let i = 0; i < 62; i++) {
      const x = mod(2100 * rand(i + 199 * j) - t * (17 + j * 14), 2100) - 200;
      reed(
        t,
        x,
        y + 56 * rand(i),
        0.24 + 0.09 * j + rand(i + 13) * 0.21,
        193 + rand(i + j) * 135,
        i,
        false,
      );
    }
    path(
      "M-240 " + y + "q550 -95 1060 -48t1020 -23v580h-2300Z",
      grad(0, y - 66, 0, y + 220, ["#fbb75e", "#d18738", "#a45431", "#6e3933"][j], "#63323b"),
    );
  }
  dust(t, 266, cream, 3);
}
export function rustle(t: number) {
  marsh(t);
  for (let i = 0; i < 7; i++)
    wind(t, mod(1720 * rand(i) + 285 * t, 2610) - 900, 277 + 63 * i, 860, 0.78);
  const p = ramp(t, 0.5, 7.7);
  pip(t, 1653 - 978 * p, 280 + 256 * p + 17 * sin(4 * t), 0.65 + 0.24 * p, -0.29 + 0.44 * p, {
    left: true,
    fly: 1,
    look: 0.95,
    tilt: 0.18 + 0.15 * sin(t * 2),
    blink: blink(t, 2.7, 5.19),
  });
  for (let j = 0; j < 32; j++) {
    const x = mod(2110 * rand(j + 573) - t * 100, 2140) - 214;
    reed(t, x, 1048, 0.45 + rand(j) * 1.21, 239 + 132 * rand(j + 88), j, true);
  }
}

function collect(t: number, x: number, y: number, id: number, sourceX: number, sourceY: number) {
  const v = ramp(t, 2.3, 4.6),
    rise = ramp(t, 4.7, 7.2);
  halo(x, y, 240, papers[id] + "46");
  for (let i = 0; i < 34; i++) {
    const p = ramp(t - i * 0.047, 1.2, 3.5);
    if (p > 0 && p < 1) {
      const a = x + (sourceX - x) * (1 - p) + 63 * sin(p * tau + i * 0.11);
      const b = y + (sourceY - y) * (1 - p) + 55 * sin(i * 0.15 + 8 * p);
      star(a, b, 6 + 5 * sin(p * 3), cream);
      halo(a, b, 21, papers[id] + "c7");
    }
  }
  if (v < 1) {
    at(x, y, 1.3 - 0.36 * v, cos(t * 3) * 0.12);
    path("M-107 -42Q-32 -16 88 -45L108 26Q0 47 -89 21Z", cream, papers[id], 3);
    end();
  }
  boat(
    x + 260 * rise,
    y - 559 * rise,
    1.46 * v,
    -0.04 - 0.26 * rise + 0.08 * cos(3 * t),
    id,
    1,
    0.45 * sin(v * 3.14),
  );
}
export function reedBoat(t: number) {
  marsh(t + 7);
  pip(t, 576, 437 + 15 * sin(t * 3), 1.35, 0.05, {
    fly: 0.78,
    look: 0.76,
    tilt: 0.27 - 0.55 * ramp(t, 4, 6),
    blink: blink(t, 1.2, 4.72),
    coo: blink(t, 4.9, 5.1),
  });
  collect(t, 991, 519, 0, 1269, 401);
  for (let i = 0; i < 16; i++)
    reed(t, 1400 + rand(i) * 377, 940, 1 + rand(i + 15) * 0.48, 190 + rand(i + 15) * 236, i, true);
  for (let i = 0; i < 10; i++)
    reed(t, rand(i) * 205 - 84, 1024, 1.38, 260 + rand(i + 32) * 165, i, true);
  wind(t, 157, 576, 1200);
}

function linen(t: number, x: number, y: number, s: number, id: number) {
  at(x, y, s);
  const u = 107 + 86 * sin(t * 3.3 + id),
    v = 43 * cos(t * 3.3 + id);
  const shape = path(
    "M0 0H330Q313 160 " +
      (309 + u) +
      " " +
      (428 + v) +
      "Q" +
      (141 + u) +
      " " +
      (332 - v) +
      " " +
      u +
      " 418Q31 220 0 0",
    grad(0, 0, 200, 504, "#f7fff1", "#fff4d4", "#d1d8bc"),
    "#efaf73",
    3,
  );
  c.save();
  c.clip(shape);
  for (let j = 0; j < 6; j++) {
    const a = j * 53;
    path(
      "M" +
        a +
        " 0q" +
        (42 + v) +
        " 232 " +
        (u + 40) +
        " 452l-34 -1 Q" +
        (a - 17 + v) +
        " 225 " +
        a +
        " 0",
      "#6999a526",
    );
  }
  for (let j = 0; j < 3; j++) {
    at(0, -26 - j * 11);
    line(
      "M" + u + " 418Q" + (141 + u) + " " + (332 - v) + " " + (309 + u) + " " + (428 + v),
      id === 1 ? "#df5b39" : "#2495a4",
      j === 1 ? 8 : 3,
    );
    end();
  }
  c.restore();
  for (const a of [9, 304]) {
    box(a, -20, 16, 48, "#97412e");
    box(a, -20, 7, 48, gold);
    oval(a + 9, 5, 4, 4, ink);
  }
  end();
}
export function laundry(t: number) {
  sky(t, "day", 1314, 221, 95);
  cirrus(t, "day");
  hills(t, "day");
  row(5, 596, 124, t * 13, true);
  row(14, 742, 175, t * 23, true);
  bunting(t, 753, 322, 962, 160);
  at(-53 * t, 0);
  line("M0 52Q900 185 2200 63", ink, 6);
  linen(t, 101, 70, 1.3, 0);
  linen(t - 0.3, 665, 102, 1.2, 1);
  linen(t - 0.53, 1515, 103, 0.89, 2);
  end();
  pip(t, 1756 - 533 * ramp(t, 0, 3.3), 488 + 40 * sin(t * 2), 0.99, -0.09, {
    left: true,
    fly: 1,
    tilt: 0.1,
    blink: blink(t, 4.32, 6.23),
  });
  collect(t - 1.5, 866, 570, 1, 616, 359);
  wind(t, 194, 382, 1096, 0.55);
  for (let j = 0; j < 4; j++) wind(t, mod(j * 400 + t * 415, 2550) - 740, 256 + j * 131, 699, 0.7);
  dust(t, 132, cream, 3);
}

export const drips = [0.64, 1.17, 1.54, 2.64, 3.17, 3.54, 4.64, 5.17, 5.54, 6.64, 7.17, 7.54];
export function cistern(t: number) {
  sky(t, "day", 1124, 307, 142);
  cirrus(t, "day");
  cloud(1353, 447, 1.16, "#fff2c9");
  hills(t, "day");
  row(3, 590, 141, 80, true);
  path("M0 0H1038Q955 156 839 156H0Z", "#5a3028", ink, 4);
  for (let i = 0; i < 7; i++) {
    at(94 + 143 * i, 0);
    path(
      "M-64 0L-86 90Q1 174 68 86L64 0Z",
      grad(-66, 18, 52, 41, "#932e22", "#e1622e", "#96332c"),
      ink,
      4,
    );
    ring(-8, 83, 76, 38, "#ffab5e", 4);
    end();
  }
  box(0, 158, 874, 17, ink);
  rule(0, 159, 874, 159, gold, 4);
  pip(t, 325, 540 + 16 * sin(t * 2.1), 1.21, 0.14, {
    fly: 0.86,
    tilt: 0.24 * sin(2.6 * t),
    look: 0.54,
    blink: blink(t, 1.57, 3.58, 6.22),
  });
  const jar = path(
    "M514 602Q329 699 553 968H1191Q1415 699 1222 602Z",
    grad(442, 0, 1267, 0, "#0d2744", "#216484", "#429390", "#154060", "#0a2037"),
    ink,
    6,
  );
  c.save();
  c.clip(jar);
  for (let i = 0; i < 3; i++) ring(870, 663 + i * 21, 521, 84, "#e1b270", 5);
  for (let i = 0; i < 22; i++) {
    at(510 + i * 36, 727 + 65 * sin(i * 0.157));
    path("M0 0Q25 56 0 80Q-25 56 0 0", "#66b6aa");
    end();
  }
  c.restore();
  oval(868, 608, 397, 95, "#0f3955");
  ring(868, 607, 391, 90, gold, 8);
  oval(868, 617, 373, 71, grad(0, 544, 0, 693, "#96e2d0", "#47a4ac", "#1f6589"));
  for (const h of drips) {
    const k = t - h;
    if (k < -0.64 || k > 1.23) continue;
    if (k < 0) {
      const u = ramp(k, -0.55, -0.37);
      drop(865, 184 + 414 * Math.max(0, 1 + k / 0.415) ** 2, u);
    } else {
      c.save();
      alpha(1 - k / 0.96);
      for (let j = 0; j < 3; j++) {
        const a = 24 + (260 * k) / (1 + j * 0.44);
        ring(865, 609, a, a * 0.24, cream, 3 - j * 0.6);
      }
      for (let j = -2; j <= 2; j++) {
        const y = 597 - (536 + 52 * cos(j * 7)) * k + 1010 * k * k;
        if (y < 600) oval(865 + j * k * 106, y, 6, 9, cream, -j * 0.2);
      }
      c.restore();
    }
  }
  collect(t - 0.68, 1199, 376, 2, 868, 590);
  dust(t, 76);
}
