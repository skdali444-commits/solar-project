default rel

section .text
global calculate_energy_asm
global DllMain

; double calculate_energy_asm(
;     double dni,
;     double dhi,
;     double ghi,
;     double cos_aoi,
;     double cos_zenith,
;     double panel_area,
;     double efficiency,
;     double cos_tilt,
;     double losses
; )

; Windows x64 calling convention:
; XMM0 = DNI
; XMM1 = DHI
; XMM2 = GHI
; XMM3 = cos(AOI)
;
; [rsp+40] = cos(zenith)
; [rsp+48] = panel_area
; [rsp+56] = efficiency
; [rsp+64] = cos(tilt)
; [rsp+72] = losses

calculate_energy_asm:

    ; Night check
    pxor xmm5, xmm5
    movsd xmm4, [rsp+40]
    ucomisd xmm4, xmm5
    jbe .zero

    ; Direct irradiance = DNI * max(0, cos(AOI))
    maxsd xmm3, xmm5
    mulsd xmm0, xmm3

    ; Diffuse irradiance = DHI * (1 + cos(tilt)) / 2
    movsd xmm3, [rsp+64]
    addsd xmm3, [one]
    mulsd xmm1, xmm3
    mulsd xmm1, [half]

    ; Ground reflected irradiance
    ; = GHI * albedo * (1 - cos(tilt)) / 2
    movsd xmm3, [rsp+64]
    movsd xmm5, [one]
    subsd xmm5, xmm3
    mulsd xmm2, [albedo]
    mulsd xmm2, xmm5
    mulsd xmm2, [half]

    ; Total plane-of-array irradiance
    addsd xmm0, xmm1
    addsd xmm0, xmm2

    ; Multiply by panel area
    movsd xmm3, [rsp+48]
    mulsd xmm0, xmm3

    ; Multiply by panel efficiency
    movsd xmm3, [rsp+56]
    mulsd xmm0, xmm3

    ; Apply system losses
    movsd xmm3, [rsp+72]
    movsd xmm5, [one]
    subsd xmm5, xmm3
    mulsd xmm0, xmm5

    ret

.zero:
    pxor xmm0, xmm0
    ret


; Windows DLL entry point (TRUE return karna zaroori hai)
DllMain:
    mov eax, 1
    ret


section .rdata

half:   dq 0.5
one:    dq 1.0
albedo: dq 0.2