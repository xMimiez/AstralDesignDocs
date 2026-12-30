// A few soft bands of light that slide past each other.
fn band(at: vec2f, height: f32, time: f32) -> f32 {
    let wave = sin(at.x * 5.0 + time) * 0.05 + sin(at.x * 11.0 - time * 0.7) * 0.02;
    return exp(-pow((at.y - height - wave) * 9.0, 2.0));
}

fn paint(at: vec2f, size: vec2f, time: f32) -> vec4f {
    var color = vec3f(0.0);
    var strength = 0.0;

    for (var index = 0; index < 3; index += 1) {
        let turn = f32(index);
        let light = band(at, 0.25 + turn * 0.25, time * 0.3 + turn * 2.0);
        color += theme_color(index) * light;
        strength += light;
    }

    return vec4f(color / max(strength, 0.001), clamp(strength, 0.0, 1.0));
}
