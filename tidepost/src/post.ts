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
  wash,
  coral,
  label,
  brush,
  dust,
  ramp,
  wind,
  radial,
} from "./ink";
import { ocean, sky, cirrus, hills, row, tower, beam, bunting, cloud } from "./harbor";
import { boat, pip, whale, blink, shell } from "./cast";

export function opening(t: number) {
  sky(t, "dawn", 535, 503, 108);
  cirrus(t, "dawn", t * 12);
  hills(t, "dawn", t * 6, 135);
  const y = 410 - 155 * ramp(t, 0, 8);
  ocean(t, y, t * 12);
  at(410 + t * 15, y - 109, 0.4, -0.025);
  alpha(0.78);
  whale(t, -t * 123, 0, 0.56, 0.03);
  end();
  for (let j = 0; j < 3; j++)
    cloud(1600 - j * 646 + t * (19 + j * 8), 505 + j * 112, 0.72 + j * 0.46, "#ffe5bbdc");
  row(8, 830, 94, t * 24, true);
  tower(t, 1378 - t * 10, 750 - 138 * ramp(t, 0, 8), 0.62, true);
  for (let i = 0; i < 9; i++)
    boat(
      -160 + t * 128 - i * 123,
      700 - 35 * t + 60 * sin(i * 0.8 + t),
      0.17 + rand(i) * 0.13,
      -0.13 + 0.16 * cos(t + i),
    );
  dust(t, 105);
}

export function town(t: number) {
  const k = ramp(t, 0, 9);
  sky(t, "sunset", 1155, 284, 119);
  cirrus(t, "sunset", t * 14);
  hills(t, "sunset", 130 * k, 48);
  row(4, 616, 66, k * 55);
  beam(t, 1170 - 90 * k, 319 - k * 45, -0.12 - 0.19 * cos(t * 0.6), 0.8);
  tower(t, 1170 - 90 * k, 319 - k * 45, 1.18 + 0.16 * k);
  row(3, 722, 114, 143 * k);
  row(7, 809, 160, 246 * k);
  for (let j = 0; j < 25; j++) {
    const x = mod(rand(j + 885) * 2140 + t * (42 + rand(j) * 30), 2140) - 290;
    boat(
      x,
      755 - 0.19 * x + 66 * sin(x * 0.006 + 2 * j + t * 0.7),
      0.12 + rand(j) * 0.35,
      -0.16 + 0.16 * cos(t + j),
      j % 3,
    );
  }
  bunting(t, -75, 640, 790, 161, true);
  bunting(t, 1310, 606, 690, 120, true);
  dust(8 + t, 125);
  if (t > 6.7) cloud(-845 + (t - 6.7) * 894, 682, 2.26, "#ffe6bcf0");
}

export function sill(t: number, day = false) {
  sky(t, day ? "dawn" : "night", 1206, 248, 117);
  cirrus(t, day ? "dawn" : "night");
  hills(t, day ? "dawn" : "night");
  row(3, 632, 123, 0, day);
  row(5, 694, 168, 56, day);
  if (!day) beam(t, 1215, 360, -2.86 + 0.35 * sin(t), 0.78);
  tower(t, 1215, 360, 0.65, day);
  // Brass arched windows, moulded wooden sill, rows of pigeonholes.
  for (let j = 0; j < 2; j++) {
    at(j ? 1600 : 0, 0, j ? -1 : 1, 0, 1);
    box(0, 0, 132, 765, grad(0, 0, 143, 0, "#251a31", "#552a32", "#d88843"));
    path("M119 0H582Q134 27 132 329Z", "#401f2a", ink, 5);
    line("M148 750V336Q155 50 543 0", "#a24b32", 17);
    line("M160 750V336Q167 50 556 0", gold, 4);
    for (let i = 0; i < 9; i++) {
      box(0, 49 + i * 77, 113, 67, "#2e1926");
      box(1, 58 + i * 77, 106, 55, grad(0, 58 + i * 77, 0, 113 + i * 77, "#874334", "#582439"));
      box(28, 68 + i * 77, 50, 21, gold);
      box(31, 71 + i * 77, 44, 15, "#eddca3");
      oval(52, 99 + i * 77, 6, 5, ink);
      oval(52, 98 + i * 77, 5, 5, gold);
    }
    end();
  }
  box(-100, 725, 1820, 251, grad(0, 722, 0, 881, "#ffe29a", "#a75834", "#582731", "#261727"));
  for (let i = 0; i < 100; i++) {
    const x = rand(730 + i) * 1800 - 200;
    rule(
      x,
      730 + rand(i + 855) * 125,
      x + rand(i) * 307,
      730 + rand(i + 855) * 125,
      "#ffe5ae58",
      rand(i + 671) * 3,
    );
  }
  box(0, 832, 1600, 14, "#632832");
  box(0, 834, 1600, 4, "#e09854");
}

export function chime(t: number, x: number, y: number, s: number) {
  at(x, y, s, 0.075 * sin(t * 3));
  rule(0, -480, 0, -43, ink, 4);
  oval(0, -38, 11, 12, gold);
  path(
    "M-60 41Q-49 22 -45 -4C-43 -65 43 -65 45 -4Q49 22 60 41Z",
    grad(-53, 0, 53, 0, "#aa5131", "#ffe697", gold, "#93462c"),
    ink,
    3,
  );
  oval(0, 41, 60, 13, ink);
  ring(0, 41, 60, 13, cream, 3);
  star(0, -3, 21, "#893b32");
  at(0, 34, 1, 0.47 * sin(t * 3));
  rule(0, 0, 0, 125, ink, 2);
  oval(0, 32, 12, 12, gold);
  box(-17, 104, 34, 105, coral);
  star(0, 136, 12);
  rule(0, 157, 0, 192, gold, 3);
  end();
  end();
}

export function counter(t: number) {
  at(800, 388, 1.04 + (0.07 * t) / 8);
  at(-800, -450);
  sill(t, true);
  chime(t, 839, 155, 1.02);
  const fold = ramp(t, 2.2, 4.7),
    rise = ramp(t, 5.1, 8);
  pip(t, 482, 564, 1.35, -0.04 + 0.17 * fold - 0.29 * rise, {
    look: 1 - 2 * rise,
    tilt: -0.23 + 0.48 * fold - 0.62 * rise,
    blink: blink(t, 1.3, 4.15, 6.86),
    coo: blink(t, 5.1, 5.27),
    reach: 0.6 * fold * (1 - rise),
  });
  oval(854, 772, 166, 14, "#4f222879");
  if (fold < 1) {
    at(861, 733, 1.04, 0.03, 1 - 0.88 * fold);
    path("M-155 -35H117L166 33H-126Z", cream, "#ac6142", 3);
    line("M-129 31L10 -11L160 30", gold, 3);
    end();
  }
  if (fold > 0)
    boat(
      862 + 438 * rise,
      738 - 461 * rise - 20 * sin(t * 3) * rise,
      fold * 1.28,
      0.09 * sin(3 * t) - rise * 0.23,
      0,
      1,
    );
  for (let i = 0; i < 17; i++) {
    const a = ramp(t - i * 0.066, 1.8, 4.36);
    if (a > 0 && a < 1) {
      const x = 837 + 71 * sin(i * 0.3 + a * 8),
        y = 215 + a * 480;
      halo(x, y, 49, "#fff261bf");
      star(x, y, 11 + 4 * cos(t * 5 + i));
    }
  }
  shell(1324, 737, 0.51, -0.3);
  dust(t, 91);
  end();
  end();
}

export function climb(t: number) {
  const v = ramp(t, 0, 8);
  sky(t, "sunset", 383, 250 + v * 457, 119);
  cirrus(t, "sunset", 350 * t);
  hills(t, "sunset", t * 90, 260 * v);
  row(5, 609 + v * 420, 121, 217 * t);
  tower(t, 1303 - t * 316, 223 + 396 * v, 1.4);
  for (let i = 0; i < 18; i++) {
    const x = mod(rand(i) * 2480 + 95 * t, 2480) - 470;
    boat(
      x,
      519 + 123 * cos(i * 6.7 + t * 1.3) - 0.16 * (x - 600),
      0.26 + 0.38 * rand(i + 71),
      -0.22 + 0.17 * sin(t * 2 + i),
      i % 3,
    );
  }
  const x = 50 + 1010 * v + 67 * t;
  pip(
    t,
    x,
    565 - 229 * v + 23 * sin(t * 4),
    0.82 + 0.26 * sin(t * 0.68),
    -0.12 - 0.16 * cos(t * 1.3),
    { fly: 1, tilt: -0.12, blink: blink(t, 3.2, 6.45) },
  );
  for (let i = 0; i < 6; i++)
    wind(t, mod(2020 * rand(i) - 390 * t, 2280) - 640, 103 + i * 139, 730, 0.8);
  dust(t, 117, cream, -4);
  for (let i = 0; i < 3; i++) cloud(3321 - i * 699 - 260 * t, 840 - i * 55, 1.58, "#ffdfc3ed");
  box(0, 0, 1600, 900, grad(0, 0, 0, 900, "#10264d6b", "#11345200"));
  if (t > 7) {
    c.save();
    alpha(ramp(t, 7, 8));
    box(0, 0, 1600, 900, "#0c304e");
    c.restore();
  }
}

export function visitor(t: number) {
  const reveal = ramp(t, 0, 6.5);
  sky(t, "night", 374, 322, 136);
  cirrus(t, "night", -140 * t);
  ocean(t, 112, -t * 24);
  for (let i = 0; i < 7; i++)
    cloud(rand(i) * 2500 - 570 + t * 20, 675 + rand(i + 66) * 200, 1.24, "#9cddd683");
  const x = 2020 - reveal * 985;
  whale(t, x, 392 + 36 * sin(t * 1.43), 1.02, 0.08 * cos(t), blink(t, 5.56));
  pip(t, 140 + 205 * reveal, 521 + 36 * sin(t * 2), 0.56, -0.12, { fly: 1, tilt: -0.3 });
  for (let i = 0; i < 16; i++) {
    const v = mod(t * 0.26 + rand(i), 1);
    boat(
      345 + v * 1320,
      564 + sin(v * 7 + i * 0.3) * 80 - v * 290,
      0.14 + 0.14 * rand(i + 56),
      -0.05 + 0.21 * cos(i + t),
      i % 3,
    );
  }
  if (t > 4.4) {
    const p = ramp(t, 4.4, 7.6);
    boat(x - 436 - 274 * p, 403 + 58 * p - 63 * sin(p * 4), 0.18 + 0.58 * p, 0.24 * sin(t * 4), 3);
  }
  dust(t, 220);
  cloud(1390 - 27 * t, 874, 1.72, "#407d92");
  cloud(116 - 10 * t, 878, 1.6, "#2d5672");
  c.save();
  alpha(1 - ramp(t, 0, 0.9));
  box(0, 0, 1600, 900, "#0c304e");
  c.restore();
}

export function delivery(t: number) {
  sky(t, "night", 1150, 413, 228);
  cirrus(t, "night");
  cloud(1247, 781, 2.25, "#81bcb9");
  cloud(398, 762, 2.21, "#47869b");
  const p = ramp(t, 0.08, 3.6);
  const touch = ramp(t, 3.4, 4.1);
  pip(t, 384 + 128 * p, 482 + 17 * sin(t * 2), 1.51, 0.14 * touch, {
    fly: 0.89,
    look: 0.62,
    tilt: 0.14 * touch,
    blink: blink(t, 2.13, 3.95, 5.51),
    coo: blink(t, 4.35, 4.5),
  });
  boat(
    1470 - p * 579,
    139 + 390 * p + 18 * sin(t * 3),
    1.51 + 0.27 * p,
    0.24 * sin(t * 2.6),
    3,
    1,
    touch,
  );
  dust(t, 185);
  const q = ramp(t, 5, 6);
  if (q > 0) {
    at(899, 498, 6.3 * q, -0.19 * (1 - q), q * 5);
    box(-202, -135, 404, 270, "#fbe3ac");
    end();
  }
}

export function note(t: number) {
  box(0, 0, 1600, 900, wash("#123a53", "#247785", "#132642"));
  dust(t, 190);
  at(800, 450, 1.06 - 0.095 * ramp(t, 0, 8), -0.045 + 0.012 * sin(t * 0.67));
  box(-601, -314, 1230, 676, "#0d173990");
  box(-620, -337, 1240, 674, radial(-233, -116, 870, "#fffada", "#ffe7b8", "#f4c587"));
  for (let j = 0; j < 2; j++) {
    at(0, 0, j ? -1 : 1, 0, j ? -1 : 1);
    line("M-577 285V-291H576", "#af5341", 2.2);
    line("M-584 290V-299H584", "#af5341", 1);
    for (let i = 0; i < 34; i++)
      rule(-586 + 34 * i, -310, -572 + 34 * i, -325, i % 2 ? "#d75437" : "#277084", 7);
    for (let i = 0; i < 18; i++)
      rule(-597, -300 + 34 * i, -609, -285 + 34 * i, i % 2 ? "#d75437" : "#277084", 6);
    end();
  }
  for (let i = 0; i < 5; i++) rule(-495, -104 + i * 90, 499, -104 + i * 90, "#b390657a", 1.6);
  at(419, -178, 0.94, 0.12);
  box(-74, -75, 150, 150, "#fff9dc");
  box(-64, -64, 128, 128, "#25657a");
  star(16, -33, 17);
  whale(1, -6, 12, 0.095, -0.17);
  end();
  at(341, -150, 1, -0.1);
  ring(0, 0, 64, 64, "#c3402f", 3);
  ring(0, 0, 53, 53, "#c3402f", 1.2);
  label("天 海", 0, -15, 22, "#b83f32", brush);
  label("〇〇一", 0, 16, 20, "#b83f32", brush);
  for (let i = 0; i < 3; i++) line("M-205 " + (-22 + i * 16) + "q35 -18 79 0t77 0", "#c3402f", 2);
  end();
  const rows: [number, string, number, number, number][] = [
    [0, "小皮，", -376, -159, 59],
    [0.65, "我快忘了浪拍在岸上的声音。", -29, -61, 55],
    [1.57, "能寄一点给我吗？", -171, 36, 55],
    [2.43, "玛琳", 371, 192, 60],
  ];
  for (const [start, text, x, y, size] of rows) {
    c.save();
    alpha(ramp(t, start, start + 0.68));
    label(text, x, y, size, "#233856", brush, 7);
    c.restore();
  }
  shell(-424, 192, 0.48, -0.35);
  end();
  if (t > 7.42) {
    c.save();
    alpha(ramp(t, 7.42, 8));
    box(0, 0, 1600, 900, "#ffe2ac");
    c.restore();
  }
}
