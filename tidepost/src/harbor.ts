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
  tau,
  mod,
  wash,
  coral,
  label,
  brush,
} from "./ink";

export type Light = "night" | "sunset" | "day" | "dawn";
const colors = {
  night: ["#081934", "#0c3655", "#177789", "#66b5ac", "#f5c69d"],
  sunset: ["#254270", "#85759a", "#ee8d71", "#ffcc85", "#ffa45d"],
  dawn: ["#387997", "#74b9bb", "#ffe0a6", "#ffa66c", "#e2775d"],
  day: ["#196b8c", "#57adbb", "#95d2c6", "#ffe9ae", "#e1b476"],
};
export function sky(t: number, light: Light, sunX = 1200, sunY = 270, sz = 99) {
  const night = light === "night";
  box(-200, -300, 2000, 1500, wash(...colors[light]));
  if (night || light === "sunset") {
    for (let i = 0; i < 175; i++) {
      at(1660 * rand(i) - 30, 670 * rand(i + 359));
      alpha((0.5 + 0.38 * sin(2 * t + i)) * (night ? 1 : 0.5));
      if (i % 13 === 3) star(0, 0, 3 + rand(i + 900) * 6);
      else oval(0, 0, 1.3, 1.3, cream);
      end();
    }
  }
  if (!sz) return;
  at(sunX, sunY, sz / 100);
  halo(0, 0, 430, night ? "#9ce5ea4f" : "#ffbb549c");
  for (const r of [111, 115, 149, 185, 258]) ring(0, 0, r, r, "#ffebae66", r === 115 ? 2 : 1);
  for (let i = 0; i < 84; i++) {
    at(0, 0, 1, (i * tau) / 84 + t * 0.009);
    rule(0, 152, 0, i % 7 ? 157 : 172, "#fff2bc9c", 1.5);
    if (i % 7 === 0) star(0, 185, 4);
    end();
  }
  oval(0, 0, 100, 100, grad(0, -105, 0, 110, "#fffce1", night ? "#ffe293" : "#ffc156"));
  for (let j = 0; j < 15; j++)
    oval(
      -52 + rand(j + 47) * 102,
      rand(j) * 112 - 51,
      rand(j + 775) * 14,
      rand(j + 775) * 14,
      "#eca85e32",
    );
  halo(0, 0, 167, "#ffe76764");
  end();
}

export function cloud(x: number, y: number, s: number, col: string, r = 0) {
  at(x, y, s, r);
  path(
    "M-320 26Q-308 6 -234 11Q-225 -13 -179 -5C-170 -51 -110 -70 -76 -39C-42 -118 65 -117 90 -47Q135 -72 167 -20Q214 -33 234 1Q270 -4 296 14L390 34Q26 60 -320 26",
    col,
  );
  line(
    "M-254 10Q-159 26 -109 -11C-61 -53 -14 -36 -20 -6C-24 23 -81 13 -61 -7Q-49 -18 -44 -7M-84 35Q-20 39 16 3C48 -28 84 -27 97 -12Q113 10 144 6L247 6",
    "#fff7cd70",
    1.8,
  );
  line("M-195 49H104M130 47H210M-143 59H-85M55 -4H78M-272 38H-155", "#fff1bd99", 1.8);
  end();
}
export function cirrus(t: number, light: Light, offset = 0) {
  for (let i = 0; i < 16; i++) {
    const s = 0.28 + 0.8 * rand(i + 29);
    at(
      mod(rand(i + 260) * 2750 + t * s * 12 - offset * s, 2750) - 530,
      90 + rand(i + 48) * 575,
      s,
      0,
      s * 0.67,
    );
    alpha(0.14 + rand(i + 128) * 0.35);
    cloud(0, 0, 1, light === "night" ? "#6eb6be" : "#fff2d1");
    end();
  }
}
export function hills(t: number, light: Light, offset = 0, sea = 0) {
  const night = light === "night";
  const hues = night
    ? ["#437e8e", "#23536c", "#163858"]
    : light === "sunset"
      ? ["#b27378", "#805373", "#43385b"]
      : ["#79a7a4", "#477c8a", "#2a546b"];
  for (let k = 0; k < 3; k++) {
    const y = 580 + sea + k * 98;
    const horizon = (x: number) =>
      y +
      64 * sin(x * 0.008 + k * 19) +
      46 * cos(x * 0.013 + k * 3) +
      8 * sin(x * 0.055) +
      5 * cos(x * 0.13);
    at(-offset * (0.25 + k * 0.3), 0);
    let p = "M-1200 1400";
    for (let x = -1200; x <= 3200; x += 9) p += "L" + x + " " + horizon(x);
    p += "L3200 1400Z";
    path(p, grad(0, y - 100, 0, y + 173, hues[k], night ? "#6fa4a5" : "#efb898"), "#ffebc09f", 1.5);
    for (let i = 0; i < 62; i++) {
      const x = rand(i + 72 * k) * 3400 - 900;
      const size = rand(i + 850) * 24;
      box(x, horizon(x) - size * 0.86, 6 + size, size * 1.2, hues[k]);
      if (i % 2 === 1) box(x + 3, horizon(x) - size * 0.6, 3, 4, gold);
    }
    end();
    cloud(mod(60 + 876 * k + 6 * t - offset, 2300) - 310, y + 53, 0.9, "#f8cfb376");
    cloud(mod(740 + 622 * k + 9 * t - offset, 2200) - 300, y + 79, 1.25, "#ffe1ad59");
  }
}

// The sky-sea is lit from below. Its ripples are seen from the air side.
export function ocean(t: number, height: number, travel = 0) {
  at(0, height);
  const swell = (x: number) =>
    25 * sin(0.009 * x + 1.15 * t) + 12 * cos(x * 0.022 - t * 0.85) + 4 * cos(0.06 * x + t * 2);
  let p = "M-200 -1400";
  for (let x = -200; x <= 1800; x += 6) p += "L" + x + " " + swell(x);
  const lip = path(
    p + "L1800 -1400Z",
    grad(0, -560, 0, 20, "#07132c", "#0a3454", "#19647b", "#52bfbe", "#d6f4c9"),
    cream,
    3,
  );
  c.save();
  c.clip(lip);
  for (let i = 0; i < 37; i++) {
    const x = mod(rand(731 + i) * 2400 + 32 * sin(i + t * 0.4) - travel, 2400) - 320;
    path(
      "M" + x + " 40 l-270 -700h" + (40 + rand(i) * 150) + "L" + (x + 15) + " 40",
      grad(0, 0, 0, -690, "#d4fff51e", "#29819c05"),
    );
  }
  for (let j = 0; j < 380; j++) {
    const x = mod(rand(j + 450) * 2150 + (8 + rand(j) * 32) * t - travel, 2150) - 290;
    const d = rand(j + 273) ** 2 * 440;
    const y = swell(x) - d;
    at(x, y, rand(j) * 2.4 + 0.25, 0.12 * sin(x * 0.021 + t));
    alpha(0.7 - d * 0.0016);
    path("M0 0Q26 -4 66 0Q25 2 0 0", j % 4 ? "#c1f7dd7e" : "#157594");
    end();
  }
  for (let i = 0; i < 118; i++) {
    const k = rand(i + 507);
    const x = mod(2100 * rand(i + 35) + t * (25 + 50 * k) - travel, 2100) - 280;
    const y = -180 + 78 * sin(x * 0.006) + rand(i) * 106 - 44 * k;
    at(x, y, 0.09 + 0.46 * k, 0.13 * sin(t * 2 + i));
    path("M-38 -15L-15 -3Q12 -22 43 0Q15 16 -15 4L-38 15Z", "#082741bc");
    oval(29, -2, 2, 2, gold);
    end();
  }
  c.restore();
  for (let i = 0; i < 97; i++) {
    const x = rand(i + 197) * 1800 - 80;
    const y = swell(x);
    if (i % 9 === 1) star(x, y, 6 + 5 * sin(2 * t + i));
    else oval(x, y + 4 + sin(i + t) * 6, 2, 2, "#fffcd9");
  }
  end();
}

export function house(x: number, y: number, w: number, id: number, day = false, lit = 1) {
  at(x, y, w / 120);
  const hues = day
    ? ["#e7a76c", "#eed395", "#ae795e", "#eaa975", "#ffe3a2"]
    : ["#39516b", "#22506a", "#34415c", "#245266", "#434361"];
  const col = hues[id % 5];
  const roof = day ? "#b6432a" : id % 3 ? "#762c36" : "#214060";
  const side = day ? "#874e3d" : "#142844";
  const tile = day ? "#fa7542" : "#c36545";
  box(-53, 0, 110, 448, grad(-54, 10, 74, 10, col, col, side));
  box(34, 0, 22, 443, side);
  box(-33, -62, 13, 53, side);
  box(-36, -64, 19, 6, roof);
  if (id % 3 === 1) {
    rule(23, -35, 23, -84, ink, 2);
    rule(7, -77, 39, -77, ink, 2);
    oval(23, -86, 3, 3, gold);
  }
  path("M-64 5L-12 -56L42 4Z", col);
  path("M-14 -55H21L70 4H34Z", roof);
  for (let i = 0; i < 6; i++) rule(-8 + i * 8, -50 + i * 9, 23 + i * 8, -50 + i * 9, tile, 1.5);
  line("M-64 6L-12 -56L39 5H69", ink, 9);
  line("M-64 3L-12 -57L40 2H69", tile, 5);
  line("M-66 1L-12 -58H21", "#ffdd92", 1.8);
  oval(-10, -18, 9, 9, rand(id + 172) < lit ? gold : ink);
  ring(-10, -18, 9, 9, side, 2);
  for (let j = 0; j < 7; j++)
    for (let i = 0; i < 2; i++) {
      const u = -41 + 39 * i,
        v = 24 + j * 58;
      const glow = rand(id * 100 + j * 2 + i) < lit * 0.68;
      box(u - 3, v - 4, 23, 31, side);
      box(u, v, 17, 25, glow ? grad(0, v, 0, v + 31, "#ffed9f", "#f78232") : ink);
      rule(u, v + 10, u + 17, v + 10, side, 2);
      rule(u + 8, v, u + 8, v + 25, side, 2);
      box(u - 4, v + 26, 26, 4, day ? "#af6249" : "#10243b");
      if (glow && !day) halo(u + 8, v + 10, 29, "#ffab3e39");
    }
  end();
}

export function row(id: number, y: number, w: number, offset: number, day = false, light = 1) {
  const start = Math.floor(offset / w) - 2;
  for (let i = start; i < start + Math.ceil(1600 / w) + 5; i++) {
    const x = i * w - offset;
    const key = id * 102 + 300 + i;
    house(
      x,
      y + sin(0.004 * x + id + offset * 0.004) * 69 + rand(key + 259) * w * 0.75,
      w * (1.1 + rand(key + 18) * 0.37),
      key,
      day,
      light,
    );
  }
}

export function beam(t: number, x: number, y: number, angle: number, strength = 1) {
  at(x, y, 1, angle);
  alpha(strength);
  c.globalCompositeOperation = "screen";
  path("M0 -22L1910 -343V330L0 22Z", grad(0, 0, 1840, 0, "#ffdc76bf", "#ffd6775d", "#ffb54c00"));
  for (let i = 0; i < 80; i++) {
    const u = mod(1800 * rand(i) + t * 15, 1800);
    oval(u, (rand(i + 95) - 0.5) * (0.33 * u + 26), rand(i + 163) * 2, rand(i + 163) * 2, cream);
  }
  end();
  halo(x, y, 180, "#ffc95996");
}

export function tower(t: number, x: number, y: number, s: number, day = false) {
  at(x, y, s);
  const side = day ? "#964933" : "#392b46";
  const wall = grad(-102, 0, 97, 0, day ? "#fff2bb" : "#c88766", day ? "#e6995c" : "#93535b", side);
  const red = grad(-94, 0, 65, 0, "#ff813e", "#b33626", "#662039");
  path("M-64 41H64L125 722H-125Z", wall, ink, 4);
  for (let j = 0; j < 4; j++) {
    const v = 126 + 160 * j,
      w = 68 + j * 14;
    path(
      "M-" +
        w +
        " " +
        v +
        "q" +
        w +
        " 26 " +
        w * 2 +
        " 0l7 67q-" +
        w +
        " 29 -" +
        (2 * w + 14) +
        " 0Z",
      red,
    );
    if (j > 0) {
      box(-18, v - 60, 36, 52, ink);
      oval(0, v - 59, 18, 18, ink);
      box(-12, v - 64, 24, 48, gold);
      rule(0, v - 67, 0, v - 13, side, 4);
      rule(-15, v - 42, 15, v - 42, side, 4);
    }
  }
  for (let i = 0; i < 100; i++)
    box(-61 + rand(i + 4) * 104, rand(200 + i) * 568 + 63, rand(i) * 18, 3, "#ffda9336");
  rule(0, -96, 0, -207, ink, 5);
  oval(0, -205, 6, 6, gold);
  at(1, -196, 1, 0.08 * sin(t * 4));
  path("M0 0Q45 -22 106 7L74 14L97 31Q66 13 0 32", coral);
  star(24, 11, 10);
  end();
  path("M-103 -57Q-32 -92 0 -155Q31 -94 103 -57Z", red, ink, 4);
  for (let j = 0; j < 5; j++)
    line("M0 -136Q" + (j - 2) * 18 + " -78 " + (j - 2) * 41 + " -61", "#ffcd77bd", 2);
  box(-109, -62, 218, 12, ink);
  box(-74, -50, 148, 100, grad(0, -50, 0, 56, "#db511e", "#ffd24e", "#ffd581", "#dc5920"));
  for (let j = -2; j <= 2; j++) box(j * 35 - 3, -51, 6, 98, ink);
  for (let i = 0; i < 3; i++) ring(0, 0, 27 + i * 6, 37, "#fffbd4", 2);
  oval(0, 0, 20, 35, cream);
  halo(0, 0, 144, "#ffce4fd6");
  star(0, 0, 51);
  for (let i = -5; i <= 5; i++) rule(i * 22, 11, i * 22, 57, ink, 3);
  rule(-113, 11, 113, 11, ink, 4);
  rule(-114, 10, 114, 10, gold, 1.5);
  path("M-124 48H124L89 76H-89Z", side, ink, 4);
  rule(-125, 48, 125, 48, gold, 5);
  for (let i = -3; i <= 3; i++) oval(i * 26, 61, 3, 3, gold);
  oval(0, 157, 50, 50, ink);
  ring(0, 157, 46, 46, gold, 4);
  ring(0, 157, 37, 37, gold, 1);
  label("邮", 0, 157, 54, cream, brush);
  end();
}

export function bunting(t: number, x: number, y: number, w: number, h: number, bulbs = false) {
  line("M" + x + " " + y + "q" + w / 2 + " " + h * 2 + " " + w + " 0", ink, 4);
  for (let i = 0; i < 13; i++) {
    const u = (i + 0.5) / 13;
    at(
      x + u * w,
      y + 4 * h * u * (1 - u),
      w / 1050,
      bulbs ? 0.2 * sin(t * 2 + i) : 0.33 * sin(t * 3 - i) - 0.16,
    );
    if (bulbs) {
      box(-6, 0, 12, 14, ink);
      halo(0, 20, 54, "#ff994c8c");
      oval(0, 23, 10, 13, cream);
    } else path("M-24 0L12 56L25 0Z", [gold, "#d23d2e", "#278280", "#ffe6ae"][i % 4], ink, 2);
    end();
  }
}
