#version 100
precision mediump float;

uniform sampler2D image;
uniform vec2 uPad;
varying vec2 v_uv;

float roundedBox(vec2 p, vec2 halfSize, float radius) {
    vec2 q = abs(p) - halfSize + vec2(radius);
    return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - radius;
}

void main() {
    vec2 p = v_uv * 2.0 - 1.0;
    vec2 imageHalfSize = vec2(1.0) - 2.0 * uPad;
    float radius = 0.42;

    float shadowDistance = roundedBox(
        p - vec2(-0.04, 0.06),
        imageHalfSize,
        radius
    );
    float shadowAlpha =
        (1.0 - smoothstep(-0.03, 0.22, shadowDistance)) * 0.18;

    float imageDistance = roundedBox(p, imageHalfSize, radius);
    float imageAlpha = 1.0 - smoothstep(-0.005, 0.005, imageDistance);

    vec2 imageUV = (v_uv - uPad) / (1.0 - 2.0 * uPad);
    vec4 imageColor = texture2D(image, imageUV);
    imageColor.a *= imageAlpha;

    float alpha = imageColor.a + shadowAlpha * (1.0 - imageColor.a);
    vec3 rgb = vec3(0.0);

    if (alpha > 0.0) {
        rgb = imageColor.rgb * imageColor.a / alpha;
    }

    gl_FragColor = vec4(rgb, alpha);
}