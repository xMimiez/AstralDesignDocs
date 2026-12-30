# Shaders

A shader is a small program that draws moving art behind your chats, over any theme. It's the only kind here that needs code, but you can start from the examples and change numbers.

> [!WARNING]
> In astral 0.82.5 and 0.82.6, **a shader installed by itself does nothing**: you tap **Install** and nothing arrives, without an error. Shaders inside a [bundle](09-bundles.md) install fine, so put yours in a bundle for now. A bundle can hold just a shader.

```
light-bands/
├── manifest.toml
└── shader.wgsl
```

```toml
id = "light-bands"
name = "Light Bands"
description = "Soft bands of light that slide behind your chats."
version = "0.0.1"
colors = ["#E0559B", "#7C4DFF", "#FF8FC4"]
speed = 1.0
opacity = 0.45

[[authors]]
name = "Your name"
id = "Your Discord user ID"
```

| Key | What it does |
| --- | --- |
| `colors` | Up to four colours. Leave it out to use the theme's: its `[living]` colours, else its background gradient, else green, cyan and violet |
| `speed` | 0.25 to 3, normally 1 |
| `opacity` | How strong the whole thing is, 0 to 1, normally 0.6 |

## The code

`shader.wgsl` is written in WGSL, the language of WebGPU. It needs one function called `paint`. astral runs it for every pixel, and it answers with that pixel's colour:

```wgsl
fn paint(at: vec2f, size: vec2f, time: f32) -> vec4f {
    let wave = 0.5 + 0.5 * sin(at.y * 10.0 + time);
    return vec4f(mix(theme_color(0), theme_color(1), wave), 0.8);
}
```

| Name | What it is |
| --- | --- |
| `at` | Where the pixel is: `at.x` from 0 (left) to 1 (right), `at.y` from 0 (top) to 1 (bottom) |
| `size` | The chat's width and height in pixels |
| `time` | Seconds since it started, times `speed` |
| `theme_color(0)` | The first colour, as red, green and blue from 0 to 1. `1`, `2`, `3` are the next ones, and it starts over after the last |

The answer is `vec4f(red, green, blue, alpha)`, each from 0 to 1. Alpha is how solid the pixel is, so 0 lets the theme show through.

## Recipes

**Two colours, top to bottom**

```wgsl
fn paint(at: vec2f, size: vec2f, time: f32) -> vec4f {
    return vec4f(mix(theme_color(0), theme_color(1), at.y), 1.0);
}
```

**A round light that floats around.** Multiplying by the screen's shape keeps it a circle.

```wgsl
fn paint(at: vec2f, size: vec2f, time: f32) -> vec4f {
    let shape = vec2f(1.0, size.y / size.x);
    let center = vec2f(0.5 + 0.3 * sin(time * 0.5), 0.5 + 0.3 * cos(time * 0.4));
    let away = distance(at * shape, center * shape);
    return vec4f(theme_color(0), smoothstep(0.7, 0.0, away));
}
```

**Twinkling stars.** `hash` gives each square of a grid its own random number.

```wgsl
fn hash(cell: vec2f) -> f32 {
    return fract(sin(dot(cell, vec2f(127.1, 311.7))) * 43758.5453);
}

fn paint(at: vec2f, size: vec2f, time: f32) -> vec4f {
    let place = at * size / 60.0;
    let cell = floor(place);
    let chance = hash(cell);
    let star = smoothstep(0.12, 0.0, distance(fract(place), vec2f(0.5)));
    let twinkle = 0.5 + 0.5 * sin(time * 2.0 + chance * 40.0);
    return vec4f(theme_color(0), star * twinkle * step(0.8, chance));
}
```

The [example](../examples/shaders/light-bands/shader.wgsl) shows a loop and a helper function.

## Rules

- `shader.wgsl` holds up to 16 KB of code.
- You can add your own functions, constants and structs. These names are taken: `vs_main`, `fs_main`, `AstralInputs`, `AstralPoint`, `astral_inputs` and `theme_color`.
- There are no pictures, sounds, touches or settings, and a shader can't see your chats.
- Whole-number variables and decimals don't mix. In a loop that counts with `i`, write `f32(i)` before you multiply it with something like `at.y`. This is a common cause of errors.

## In the studio

**New addon** → **Shader**. The phone draws it while you type, and marks the line that is wrong. Your browser needs WebGPU to show it. **Strength** there is `opacity`.

## Keep it light

It draws 30 times a second over the whole chat.

- Keep loops short; four to six turns are plenty.
- Slow and soft reads better than fast and bright. Try `opacity` around 0.4 behind real messages.
- It stands still with Reduce Motion, in Low Power Mode, when the phone is warm, and 30 seconds after your last touch. Make sure one still frame looks good too.
- While it's on, it takes the place of the theme's living background. If the code has an error, the living background shows instead and astral's log says why.
