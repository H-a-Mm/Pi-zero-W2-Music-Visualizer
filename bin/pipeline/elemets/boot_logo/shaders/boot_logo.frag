#version 100
precision mediump float;

uniform sampler2D image;
uniform float uAlpha;

varying vec2 v_uv;

void main() {
    vec4 color = texture2D(image, v_uv);
    color.a *= uAlpha;
    gl_FragColor = color;
}