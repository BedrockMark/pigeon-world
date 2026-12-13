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
  star,
  sin,
  cos,
  cream,
  ink,
  gold,
  radial,
  rand,
  exp,
  tau,
} from "./ink";

export const papers = ["#f8b84c", "#f67146", "#54cfc2", "#93a8ed"];
export function boat(x: number, y: number, s: number, r: number, id = 0, lit = 0.8, open = 0) {
  at(x, y, s, r);
  const col = papers[id];
  halo(0, -9, 173, col + "6c", 0.72);
  path("M-97 -27L-26 -12L0 -58L28 -12L97 -27L63 21H-62Z", col, cream, 1.8);
  path("M-90 -24L0 8L89 -24L0 -11Z", ink + "9b");
  path("M-47 0L0 -63L43 0Z", grad(0, -55, 0, 0, cream, col), cream, 1.2);
  path("M0 -63L0 2L44 0Z", ink + "31");
  path("M-96 -27L65 21H-63Z", grad(-110, 0, 65, 20, "#fff7cb", col), cream, 1.3);
  path("M96 -27L-61 21H63Z", grad(55, -20, 65, 30, cream, col), cream, 1.3);
  rule(-58, 17, 64, 17, "#6c251958", 1.2);
  for (let i = 0; i < 3; i++) rule(46 + i * 6, 3 - i, 59 + i * 5, -2 - i, ink + "77", 1);
  star(6, 10, 6, "#bf462c");
  halo(
    0,
    -12,
    90,
    cream +
      Math.round(lit * 190)
        .toString(16)
        .padStart(2, "0"),
  );
  if (open > 0) {
    for (let i = 1; i <= 4; i++) {
      at(0, -40 - i * 25 * open);
      alpha(open * (1 - i / 5));
      line("M-52 -13Q0 15 52 -13", cream, 3);
      end();
    }
  }
  end();
}
function wing(lift: number, near: boolean, t: number) {
  at(-6, 8, near ? 1 : 0.91, lift * (near ? 1.45 : 1.65) - 0.16);
  const dark = near ? "#1c3152" : "#13213e",
    pale = near ? "#799cb7" : "#395775";
  for (let i = 0; i < 6; i++) {
    at(
      -64,
      6 + i * 5,
      1 + 0.27 * lift - i * 0.074,
      0.1 - i * 0.085 + 0.13 * lift * sin(t * 12 - i * 0.4),
    );
    path(
      "M15 -25Q-44 -46 -121 -31Q-120 -9 -69 5Q-40 14 15 12Z",
      grad(-118, 0, -10, 0, dark, pale),
      dark,
      1.6,
    );
    line("M-115 -27Q-72 -10 -49 -7", "#c1ebfa66", 1.4);
    end();
  }
  path(
    "M-144 -18Q-106 -76 -12 -53C65 -27 31 65 -57 59Q-146 49 -152 14Q-151 4 -131 7Q-166 -14 -144 -18",
    grad(0, -60, 20, 60, pale, "#446484", dark),
    "#172844",
    2,
  );
  for (let i = 0; i < 3; i++)
    for (let j = 0; j < 3; j++) {
      at(-119 + i * 30 + j * 7, -15 + j * 21, 1, 0.26);
      path("M-12 -3Q-18 6 6 7Q13 7 12 -4Q-2 2 -12 -3", j === 1 ? "#adc6d2" : "#93c0ce89");
      end();
    }
  end();
}
type Posture = {
  fly?: number;
  tilt?: number;
  look?: number;
  blink?: number;
  coo?: number;
  reach?: number;
  left?: boolean;
};
export function pip(t: number, x: number, y: number, s: number, r: number, pose: Posture = {}) {
  const { fly = 0, tilt = 0, look = 0, blink = 0, coo = 0, reach = 0, left = false } = pose;
  const flap = fly * (0.36 + 0.63 * cos(t * tau * 2.25));
  at(x, y, left ? -s : s, r, s);
  if (fly > 0.01) {
    at(39, -28);
    wing(0.95 * flap + 0.18 * fly, false, t);
    end();
  }
  for (let i = 0; i < 2; i++) {
    at(-40 + 71 * i, 91, 1, fly * 1.36);
    rule(0, 0, 0, 44, "#9b3a25", 11);
    rule(1, 7, 1, 42, "#fc9e38", 6);
    for (let j = 0; j < 3; j++)
      oval(-5 + j * 12, 46 + j * 1.5, 18 - j * 1.8, 5, j ? "#f9a44a" : "#993b2c", 0.1 * j);
    end();
  }
  at(-89, 44, 0.96, 0.13 + fly * 0.09 + 0.045 * sin(t * 4));
  for (let i = 0; i < 4; i++) {
    at(0, 0, 1 - i * 0.04, -0.05 + i * 0.15);
    path("M10 -23L-147 -5Q-158 11 -142 20L8 27Z", i % 2 ? "#294262" : "#385477", ink, 2);
    rule(-119, -6, -119, 20, "#90acb8", 6);
    end();
  }
  end();
  path(
    "M-48 -80C-105 -34 -182 63 -71 117C56 168 139 78 90 -23Q46 -87 -48 -80",
    radial(59, 31, 191, "#fffadd", "#d6e4d9", "#82a1b2", "#344365"),
    ink,
    2,
  );
  for (let j = 0; j < 4; j++)
    for (let i = 0; i < 3; i++) {
      oval(35 + i * 16 - j * 6, 40 + j * 17, 3, 5, "#678da652", 0.3);
    }
  // Two independently lagging scarf tails.
  for (let j = 1; j >= 0; j--) {
    at(-32, -52, j ? 0.81 : 1, j ? -0.21 : 0.06);
    const a = 14 + 19 * sin(t * 5 - j),
      b = 18 * sin(t * 5 - 2 * j) - 35 - 24 * fly;
    const scarf =
      "M0 0 C-95 " +
      a +
      " -126 " +
      (b - 59) +
      " -237 " +
      b +
      "l21 15 -12 27 C-116 " +
      (b - 21) +
      " -114 " +
      (a + 54) +
      " 4 37Z";
    path(
      scarf,
      j ? "#9b2929" : grad(-48, 0, -196, 0, "#c83028", "#fb522e", "#df2b20"),
      "#92262b",
      2,
    );
    rule(-196, b - 12, -191, b + 24, cream, 6);
    rule(-184, b - 13, -179, b + 21, gold, 3);
    c.setLineDash([6, 5]);
    line("M-211 " + (b + 33) + "C-106 " + (b - 23) + " -110 " + (a + 48) + " 0 29", gold, 1.4);
    end();
  }
  at(-13, 3);
  wing(flap + reach, true, t);
  end();
  at(18, -60 + 4 * sin(t * 3), 1, tilt);
  path(
    "M-66 -57Q-107 -112 -72 -106Q-54 -105 -36 -80Q-54 -117 -25 -111Q-6 -106 -1 -78",
    "#58799a",
    ink,
    2,
  );
  path(
    "M-99 18C-102 -39 -73 -90 -11 -91C63 -94 110 -25 88 38Q69 87 5 85Q-77 79 -99 18",
    radial(46, -60, 170, "#a5cace", "#567c9e", "#30476c", "#192e51"),
    ink,
    2,
  );
  path(
    "M-85 22Q-30 66 83 20L72 58Q-24 91 -85 22",
    grad(-77, 0, 40, 0, "#60b7b6", "#13667b", "#2a3d66"),
  );
  const wide = 1 - blink;
  if (wide > 0.1) {
    oval(44, -24, 33, 34 * wide, "#1d314d");
    oval(45, -25, 29, 30 * wide, "#ffe59c");
    oval(48, -25, 24, 26 * wide, "#cf742b");
    oval(52, -25 + look * 7, 20, 22 * wide, "#111a31");
    oval(58, -35 + look * 7, 6, 6 * wide, "white");
    oval(44, -17 + look * 7, 3, 3 * wide, "#89cdda");
  } else line("M21 -21Q42 -1 68 -23", ink, 6);
  line("M13 -60Q28 -71 43 -64", ink, 4);
  oval(10, 12, 19, 9, "#f88166b8", -0.12);
  for (let i = 0; i < 3; i++) rule(2 + 8 * i, 8, -2 + 8 * i, 16, "#ffbc8c", 2);
  at(86, 3, 1, coo * 0.48);
  path("M-7 -1Q9 31 55 -3Z", "#de652a", "#70342a", 2);
  end();
  path("M78 3Q96 -34 145 1L136 3Z", grad(0, -18, 0, 0, cream, gold, "#f98930"), "#80352c", 2);
  oval(102, -9, 5, 2, ink);
  path(
    "M-105 13Q-56 58 82 36Q101 54 79 71Q-36 94 -102 49Q-117 22 -105 13",
    grad(0, 20, 0, 80, "#ffb556", "#fc4927", "#ae2021"),
    "#9b2422",
    2,
  );
  c.setLineDash([5, 5]);
  line("M-99 40Q-27 80 75 62", cream, 1.6);
  c.setLineDash([]);
  oval(39, 58, 16, 16, "#123f54");
  ring(39, 58, 16, 16, gold, 3);
  star(39, 58, 12, cream);
  end();
  end();
}

export function whale(t: number, x: number, y: number, s: number, r: number, close = 0, light = 1) {
  // Left-facing humpback. Tail, flukes and flipper follow the spine in sequence.
  at(x, y, s, r);
  const dy = 82 * sin(1.52 * t),
    bend = dy * 0.48 - 29 * cos(t * 1.52);
  at(453, dy, 1, 0.36 * sin(t * 1.52 - 1.1));
  path(
    "M-27 9Q61 -36 180 -130C177 -47 140 -20 94 4Q197 3 213 88Q87 42 -27 21Z",
    grad(20, -100, 90, 86, "#55a5b9", "#153358", "#173357", "#489695"),
    "#baebe4",
    2,
  );
  for (let i = 0; i < 6; i++)
    line(
      "M0 9Q128 " + (-8 - i * 4) + " " + (170 - i * 10) + " " + (-110 + i * 16),
      "#94dedb8e",
      1.4,
    );
  for (let i = 0; i < 5; i++)
    line("M0 15Q163 " + i * 10 + " " + (201 - i * 13) + " " + (80 - i * 9), "#96dae196", 1.8);
  end();
  const body =
    "M-504 -58C-465 -183 -149 -200 57 -119Q146 -91 211 -130Q203 -91 180 -81" +
    "C317 " +
    (bend - 24) +
    " 403 " +
    (dy - 44) +
    " 495 " +
    (dy - 21) +
    "L485 " +
    (dy + 30) +
    "C286 " +
    (bend + 32) +
    " 116 156 -133 170C-368 188 -555 101 -504 -58Z";
  const shape = path(
    body,
    grad(0, -185, -50, 165, "#78c3c0", "#256589", "#143659", "#122143", "#398494"),
    "#9bddd8",
    2,
  );
  c.save();
  c.clip(shape);
  for (let i = 1; i < 29; i++) {
    line(
      "M-535 " +
        -i * 6 +
        " Q-245 " +
        (-82 - i * 5) +
        " 108 " +
        (-45 - i * 3) +
        " T500 " +
        (dy - 16 - i * 2),
      "#c5fff12d",
      1,
    );
  }
  for (let i = 0; i < 650; i++) {
    const a = rand(i) * 950 - 504,
      b = rand(i + 800) * 330 - 170;
    const size = 0.3 + rand(i + 458) ** 5 * 2.4;
    oval(a, b, size * 1.4, size, "#d5f8d989", 0.18);
  }
  const jaw = path(
    "M-527 -2Q-384 83 -280 39C-196 110 100 90 397 37L186 211H-550Z",
    grad(0, 23, 0, 176, "#63b1bb", "#b8e0cd", "#ffe4ae"),
    "#112942",
    3,
  );
  c.save();
  c.clip(jaw);
  for (let i = 0; i < 17; i++) {
    const k = i * 27;
    line(
      "M" + (-519 + k) + " 24 Q" + (-480 + k) + " 154 " + (-250 + 1.2 * k) + " 207",
      "#488897",
      2.5,
    );
  }
  c.restore();
  const chart = [
    [-190, -49],
    [-123, -91],
    [-53, -35],
    [30, -44],
    [82, 7],
    [139, -20],
    [221, -5],
    [305, bend - 8],
    [370, dy * 0.67],
  ];
  c.save();
  alpha(0.5 + 0.5 * light);
  chart.forEach(([a, b], i) => {
    if (i) rule(chart[i - 1][0], chart[i - 1][1], a, b, "#ffe297b3", 1.5);
    const k = 7 + 4 * cos(2 * t - i);
    halo(a, b, 25 + k * 3, "#f9cb4b8d");
    star(a, b, k, cream);
    oval(a, b, 2, 2, cream);
    if (i % 3 === 1) ring(a, b, 14, 14, "#ffea98", 1.1);
  });
  c.restore();
  c.restore();
  at(-117, 66, 1, 0.26 * sin(t * 1.52 - 0.85) - 0.07);
  const fin = path(
    "M-33 -10C34 -29 82 54 214 131C89 160 -77 85 -33 -10",
    grad(-55, 66, 173, 15, "#78bdb8", "#214f72", "#0d2a50", "#6dbab8"),
    "#75bcbb",
    2,
  );
  c.clip(fin);
  for (let j = 0; j < 8; j++)
    line("M-26 " + (1 + 7 * j) + "Q34 " + (85 + 8 * j) + " 219 " + (139 + 3 * j), "#a6ebdb8d", 1);
  for (let j = 0; j < 36; j++) oval(rand(j + 81) * 210 - 41, rand(j + 160) * 134, 2, 2, cream);
  end();
  line("M-499 10Q-374 78 -277 40Q-286 27 -290 34", ink, 4);
  at(-250, 8, 1, 0, 1 - close * 0.98);
  oval(0, 0, 26, 25, "#0c263d");
  oval(-1, 0, 21, 21, "#ecb357");
  oval(-3, -2, 18, 18, "#0a182d");
  oval(-10, -11, 5, 5, "white");
  oval(4, 5, 2, 2, "#aff8ec");
  end();
  if (close > 0.2) {
    c.save();
    alpha(close);
    line("M-277 3Q-249 25 -227 2", ink, 6);
    c.restore();
  }
  line("M-279 -23Q-254 -42 -223 -30", "#74bac0", 3);
  for (let j = 0; j < 10; j++)
    oval(-471 + rand(j) * 125, -51 + rand(27 + j) * 44, 4, 2, "#87d4ca", 0.1);
  end();
}

export function blink(t: number, ...beats: number[]) {
  return Math.max(0, ...beats.map((a) => exp(-((t - a) ** 2) / 0.0045)));
}

export function drop(x: number, y: number, s: number, a = 1) {
  at(x, y, s);
  alpha(a);
  path(
    "M0 -32C-3 -20 -15 -7 -15 1A15 15 0 0 0 15 1Q15 -6 0 -32",
    grad(-13, -10, 10, 13, "#c0fffb", "#64bbc8", "#e7ffe5"),
    "#e8fbf4",
    1.5,
  );
  oval(-6, -3, 3, 6, "white", 0.45);
  end();
}

// A spiral shell, seen again in the red postage stamp.
export function shell(x: number, y: number, s: number, r = 0) {
  at(x, y, s, r);
  path(
    "M-89 22C-112 -108 84 -128 96 -4Q99 44 149 53Q107 85 49 78Q-78 111 -89 22",
    grad(0, -80, 0, 90, cream, "#ffba82", "#bb513c"),
    "#803835",
    2,
  );
  for (let i = 0; i < 24; i++) {
    const a = i * 0.23 - 4.5;
    rule(cos(a) * 49, sin(a) * 45, cos(a) * 84, sin(a) * 77, "#ffe7ad99", 3 + sin(i) * 2);
  }
  c.beginPath();
  for (let i = 0; i < 100; i++) {
    const d = i * 0.117;
    c.lineTo(-9 + cos(d) * i * 0.65, -3 + sin(d) * i * 0.6);
  }
  c.strokeStyle = "#9c4938";
  c.lineWidth = 6;
  c.stroke();
  oval(85, 41, 56, 23, "#793132", 0.39);
  ring(85, 41, 56, 23, "#fff0bf", 8, 0.39);
  end();
}
