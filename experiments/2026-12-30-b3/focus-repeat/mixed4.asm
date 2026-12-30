<mixed4>:
     b00:      	push	r15
     b02:      	push	r14
     b04:      	push	r12
     b06:      	push	rsi
     b07:      	push	rdi
     b08:      	push	rbx
     b09:      	sub	rsp, 0x38
     b0d:      	vmovdqa	xmmword ptr [rsp + 0x20], xmm8
     b13:      	vmovaps	xmmword ptr [rsp + 0x10], xmm7
     b19:      	vmovaps	xmmword ptr [rsp], xmm6
     b1e:      	mov	eax, dword ptr [rsp + 0x90]
     b25:      	test	eax, eax
     b27:      	jle	0xd3d <mixed4+0x23d>
     b2d:      	mov	r10d, eax
     b30:      	mov	r11, r10
     b33:      	shl	r11, 0x5
     b37:      	lea	r11, [r11 + 2*r10]
     b3b:      	xor	esi, esi
     b3d:      	vpbroadcastb	ymm0, byte ptr [rip + 0xe] # 0xb54 <mixed4+0x54>
     b46:      	nop	word ptr cs:[rax + rax]
     b50:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
     b56:      	vpmovmskb	edi, ymm1
     b5a:      	test	edi, edi
     b5c:      	jne	0xd4b <mixed4+0x24b>
     b62:      	add	rsi, 0x22
     b66:      	cmp	r11, rsi
     b69:      	jne	0xb50 <mixed4+0x50>
     b6b:      	cmp	r9d, 0x4
     b6f:      	jl	0xd43 <mixed4+0x243>
     b75:      	lea	esi, [r9 - 0x4]
     b79:      	mov	rdi, r10
     b7c:      	shl	rdi, 0x7
     b80:      	lea	rdi, [rdi + 8*r10]
     b84:      	xor	r10d, r10d
     b87:      	vpbroadcastw	ymm0, word ptr [rip + 0x10] # 0xba0 <mixed4+0xa0>
     b90:      	mov	rbx, rcx
     b93:      	nop	word ptr cs:[rax + rax]
     ba0:      	vpxor	xmm1, xmm1, xmm1
     ba4:      	xor	r14d, r14d
     ba7:      	vxorps	xmm2, xmm2, xmm2
     bab:      	vxorps	xmm3, xmm3, xmm3
     baf:      	vxorps	xmm4, xmm4, xmm4
     bb3:      	nop	word ptr cs:[rax + rax]
     bc0:      	vpbroadcastw	xmm5, word ptr [rdx + r14]
     bc6:      	vmovdqu	ymm6, ymmword ptr [rdx + r14 + 0x2]
     bcd:      	vcvtph2ps	ymm5, xmm5
     bd2:      	lea	r15, [rbx + r14]
     bd6:      	vmovdqu	ymm7, ymmword ptr [rbx + r14 + 0x2]
     bdd:      	vpabsb	ymm8, ymm7
     be2:      	vpsignb	ymm7, ymm6, ymm7
     be7:      	vpmaddubsw	ymm7, ymm8, ymm7
     bec:      	vpbroadcastw	xmm8, word ptr [rbx + r14]
     bf2:      	vcvtph2ps	ymm8, xmm8
     bf7:      	vpmaddwd	ymm7, ymm7, ymm0
     bfb:      	vmulps	ymm8, ymm8, ymm5
     bff:      	vcvtdq2ps	ymm7, ymm7
     c03:      	vfmadd231ps	ymm4, ymm8, ymm7 # ymm4 = (ymm8 * ymm7) + ymm4
     c08:      	lea	r12, [r15 + r11]
     c0c:      	vmovdqu	ymm7, ymmword ptr [r11 + r15 + 0x2]
     c13:      	vpabsb	ymm8, ymm7
     c18:      	vpsignb	ymm7, ymm6, ymm7
     c1d:      	vpmaddubsw	ymm7, ymm8, ymm7
     c22:      	vpmaddwd	ymm7, ymm7, ymm0
     c26:      	vpbroadcastw	xmm8, word ptr [r11 + r15]
     c2c:      	vcvtph2ps	ymm8, xmm8
     c31:      	vmulps	ymm8, ymm8, ymm5
     c35:      	vcvtdq2ps	ymm7, ymm7
     c39:      	vfmadd231ps	ymm3, ymm8, ymm7 # ymm3 = (ymm8 * ymm7) + ymm3
     c3e:      	lea	r15, [r12 + r11]
     c42:      	vmovdqu	ymm7, ymmword ptr [r11 + r12 + 0x2]
     c49:      	vpabsb	ymm8, ymm7
     c4e:      	vpsignb	ymm7, ymm6, ymm7
     c53:      	vpmaddubsw	ymm7, ymm8, ymm7
     c58:      	vpbroadcastw	xmm8, word ptr [r11 + r12]
     c5e:      	vpmaddwd	ymm7, ymm7, ymm0
     c62:      	vcvtph2ps	ymm8, xmm8
     c67:      	vmulps	ymm8, ymm8, ymm5
     c6b:      	vcvtdq2ps	ymm7, ymm7
     c6f:      	vfmadd231ps	ymm2, ymm8, ymm7 # ymm2 = (ymm8 * ymm7) + ymm2
     c74:      	vmovdqu	ymm7, ymmword ptr [r11 + r15 + 0x2]
     c7b:      	vpabsb	ymm8, ymm7
     c80:      	vpsignb	ymm6, ymm6, ymm7
     c85:      	vpmaddubsw	ymm6, ymm8, ymm6
     c8a:      	vpbroadcastw	xmm7, word ptr [r11 + r15]
     c90:      	vpmaddwd	ymm6, ymm6, ymm0
     c94:      	vcvtph2ps	ymm7, xmm7
     c99:      	vmulps	ymm5, ymm5, ymm7
     c9d:      	vcvtdq2ps	ymm6, ymm6
     ca1:      	vfmadd231ps	ymm1, ymm5, ymm6 # ymm1 = (ymm5 * ymm6) + ymm1
     ca6:      	add	r14, 0x22
     caa:      	cmp	r11, r14
     cad:      	jne	0xbc0 <mixed4+0xc0>
     cb3:      	vextractf128	xmm5, ymm4, 0x1
     cb9:      	vaddps	xmm4, xmm4, xmm5
     cbd:      	vshufpd	xmm5, xmm4, xmm4, 0x1   # xmm5 = xmm4[1,0]
     cc2:      	vaddps	xmm4, xmm4, xmm5
     cc6:      	vextractf128	xmm5, ymm3, 0x1
     ccc:      	vaddps	xmm3, xmm3, xmm5
     cd0:      	vshufpd	xmm5, xmm3, xmm3, 0x1   # xmm5 = xmm3[1,0]
     cd5:      	vaddps	xmm3, xmm3, xmm5
     cd9:      	vextractf128	xmm5, ymm2, 0x1
     cdf:      	vaddps	xmm2, xmm2, xmm5
     ce3:      	vshufpd	xmm5, xmm2, xmm2, 0x1   # xmm5 = xmm2[1,0]
     ce8:      	vaddps	xmm2, xmm2, xmm5
     cec:      	vextractf128	xmm5, ymm1, 0x1
     cf2:      	vaddps	xmm1, xmm1, xmm5
     cf6:      	vshufpd	xmm5, xmm1, xmm1, 0x1   # xmm5 = xmm1[1,0]
     cfb:      	vaddps	xmm1, xmm1, xmm5
     cff:      	vunpcklps	xmm5, xmm4, xmm3 # xmm5 = xmm4[0],xmm3[0],xmm4[1],xmm3[1]
     d03:      	vmovlhps	xmm5, xmm5, xmm2        # xmm5 = xmm5[0],xmm2[0]
     d07:      	vinsertps	xmm5, xmm5, xmm1, 0x30 # xmm5 = xmm5[0,1,2],xmm1[0]
     d0d:      	vinsertps	xmm3, xmm3, xmm4, 0x4c # xmm3 = xmm4[1],xmm3[1],zero,zero
     d13:      	vshufps	xmm2, xmm3, xmm2, 0xd4  # xmm2 = xmm3[0,1],xmm2[1,3]
     d18:      	vinsertps	xmm1, xmm2, xmm1, 0x70 # xmm1 = xmm2[0,1,2],xmm1[1]
     d1e:      	vaddps	xmm1, xmm5, xmm1
     d22:      	vmovups	xmmword ptr [r8 + 4*r10], xmm1
     d28:      	add	r10, 0x4
     d2c:      	add	rbx, rdi
     d2f:      	cmp	r10, rsi
     d32:      	jbe	0xba0 <mixed4+0xa0>
     d38:      	jmp	0xe00 <mixed4+0x300>
     d3d:      	cmp	r9d, 0x4
     d41:      	jge	0xd71 <mixed4+0x271>
     d43:      	xor	r10d, r10d
     d46:      	jmp	0xe00 <mixed4+0x300>
     d4b:      	vmovaps	xmm6, xmmword ptr [rsp]
     d50:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     d56:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     d5c:      	add	rsp, 0x38
     d60:      	pop	rbx
     d61:      	pop	rdi
     d62:      	pop	rsi
     d63:      	pop	r12
     d65:      	pop	r14
     d67:      	pop	r15
     d69:      	vzeroupper
     d6c:      	jmp	0xd71 <mixed4+0x271>
     d71:      	lea	r10d, [r9 - 0x4]
     d75:      	mov	esi, r10d
     d78:      	shr	esi, 0x2
     d7b:      	inc	esi
     d7d:      	mov	r11d, esi
     d80:      	and	r11d, 0x7
     d84:      	cmp	r10d, 0x1c
     d88:      	jae	0xd8f <mixed4+0x28f>
     d8a:      	xor	r10d, r10d
     d8d:      	jmp	0xdda <mixed4+0x2da>
     d8f:      	lea	rdi, [r8 + 0x70]
     d93:      	shl	rsi, 0x2
     d97:      	and	rsi, -0x20
     d9b:      	xor	r10d, r10d
     d9e:      	vpxor	xmm0, xmm0, xmm0
     da2:      	nop	word ptr cs:[rax + rax]
     db0:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x70], ymm0
     db7:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x50], ymm0
     dbe:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x30], ymm0
     dc5:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x10], ymm0
     dcc:      	add	r10, 0x20
     dd0:      	cmp	rsi, r10
     dd3:      	jne	0xdb0 <mixed4+0x2b0>
     dd5:      	test	r11, r11
     dd8:      	je	0xe00 <mixed4+0x300>
     dda:      	shl	r11d, 0x2
     dde:      	vpxor	xmm0, xmm0, xmm0
     de2:      	nop	word ptr cs:[rax + rax]
     df0:      	vmovdqu	xmmword ptr [r8 + 4*r10], xmm0
     df6:      	add	r10, 0x4
     dfa:      	add	r11, -0x4
     dfe:      	jne	0xdf0 <mixed4+0x2f0>
     e00:      	cmp	r10d, r9d
     e03:      	jge	0xecd <mixed4+0x3cd>
     e09:      	mov	r11d, r10d
     e0c:      	test	eax, eax
     e0e:      	jle	0xeef <mixed4+0x3ef>
     e14:      	mov	r9d, r9d
     e17:      	mov	eax, eax
     e19:      	mov	r10, rax
     e1c:      	shl	r10, 0x5
     e20:      	lea	rax, [r10 + 2*rax]
     e24:      	mov	r10, rax
     e27:      	imul	r10, r11
     e2b:      	add	rcx, r10
     e2e:      	add	rcx, 0x2
     e32:      	vpbroadcastw	ymm0, word ptr [rip + 0x10] # 0xe4b <mixed4+0x34b>
     e3b:      	nop	dword ptr [rax + rax]
     e40:      	vpxor	xmm1, xmm1, xmm1
     e44:      	xor	r10d, r10d
     e47:      	nop	word ptr [rax + rax]
     e50:      	vpbroadcastw	xmm2, word ptr [rdx + r10]
     e56:      	vcvtph2ps	ymm2, xmm2
     e5b:      	vmovdqu	ymm3, ymmword ptr [rdx + r10 + 0x2]
     e62:      	vmovdqu	ymm4, ymmword ptr [rcx + r10]
     e68:      	vpabsb	ymm5, ymm4
     e6d:      	vpsignb	ymm3, ymm3, ymm4
     e72:      	vpmaddubsw	ymm3, ymm5, ymm3
     e77:      	vpbroadcastw	xmm4, word ptr [rcx + r10 - 0x2]
     e7e:      	vpmaddwd	ymm3, ymm3, ymm0
     e82:      	vcvtph2ps	ymm4, xmm4
     e87:      	vmulps	ymm2, ymm2, ymm4
     e8b:      	vcvtdq2ps	ymm3, ymm3
     e8f:      	vfmadd231ps	ymm1, ymm2, ymm3 # ymm1 = (ymm2 * ymm3) + ymm1
     e94:      	add	r10, 0x22
     e98:      	cmp	rax, r10
     e9b:      	jne	0xe50 <mixed4+0x350>
     e9d:      	vextractf128	xmm2, ymm1, 0x1
     ea3:      	vaddps	xmm1, xmm1, xmm2
     ea7:      	vshufpd	xmm2, xmm1, xmm1, 0x1   # xmm2 = xmm1[1,0]
     eac:      	vaddps	xmm1, xmm1, xmm2
     eb0:      	vmovshdup	xmm2, xmm1      # xmm2 = xmm1[1,1,3,3]
     eb4:      	vaddss	xmm1, xmm1, xmm2
     eb8:      	vmovss	dword ptr [r8 + 4*r11], xmm1
     ebe:      	inc	r11
     ec1:      	add	rcx, rax
     ec4:      	cmp	r11, r9
     ec7:      	jne	0xe40 <mixed4+0x340>
     ecd:      	vmovaps	xmm6, xmmword ptr [rsp]
     ed2:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     ed8:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     ede:      	add	rsp, 0x38
     ee2:      	pop	rbx
     ee3:      	pop	rdi
     ee4:      	pop	rsi
     ee5:      	pop	r12
     ee7:      	pop	r14
     ee9:      	pop	r15
     eeb:      	vzeroupper
     eee:      	ret
     eef:      	lea	rcx, [r8 + 4*r11]
     ef3:      	not	r10d
     ef6:      	add	r9d, r10d
     ef9:      	lea	r8, [4*r9 + 0x4]
     f01:      	xor	edx, edx
     f03:      	vmovaps	xmm6, xmmword ptr [rsp]
     f08:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     f0e:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     f14:      	add	rsp, 0x38
     f18:      	pop	rbx
     f19:      	pop	rdi
     f1a:      	pop	rsi
     f1b:      	pop	r12
     f1d:      	pop	r14
     f1f:      	pop	r15
     f21:      	vzeroupper
     f24:      	jmp	0xf29 <mixed4+0x429>
