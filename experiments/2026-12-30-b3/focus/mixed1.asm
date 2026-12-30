<mixed1>:
     9b0:      	push	rsi
     9b1:      	push	rdi
     9b2:      	sub	rsp, 0x28
     9b6:      	mov	eax, dword ptr [rsp + 0x60]
     9ba:      	test	eax, eax
     9bc:      	jle	0xac7 <mixed1+0x117>
     9c2:      	mov	r10d, eax
     9c5:      	mov	r11, r10
     9c8:      	shl	r11, 0x5
     9cc:      	lea	r11, [r11 + 2*r10]
     9d0:      	xor	esi, esi
     9d2:      	vpbroadcastb	ymm0, byte ptr [rip + 0xa] # 0x9e5 <mixed1+0x35>
     9db:      	nop	dword ptr [rax + rax]
     9e0:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
     9e6:      	vpmovmskb	edi, ymm1
     9ea:      	test	edi, edi
     9ec:      	jne	0xae6 <mixed1+0x136>
     9f2:      	add	rsi, 0x22
     9f6:      	cmp	r11, rsi
     9f9:      	jne	0x9e0 <mixed1+0x30>
     9fb:      	test	r9d, r9d
     9fe:      	jle	0xabd <mixed1+0x10d>
     a04:      	mov	eax, r9d
     a07:      	add	rcx, 0x2
     a0b:      	mov	r9, r10
     a0e:      	shl	r9, 0x5
     a12:      	lea	r9, [r9 + 2*r10]
     a16:      	xor	r10d, r10d
     a19:      	vpbroadcastw	ymm0, word ptr [rip + 0xc] # 0xa2e <mixed1+0x7e>
     a22:      	nop	word ptr cs:[rax + rax]
     a30:      	vpxor	xmm1, xmm1, xmm1
     a34:      	xor	r11d, r11d
     a37:      	nop	word ptr [rax + rax]
     a40:      	vmovdqu	ymm2, ymmword ptr [rdx + r11 + 0x2]
     a47:      	vpbroadcastw	xmm3, word ptr [rdx + r11]
     a4d:      	vcvtph2ps	ymm3, xmm3
     a52:      	vmovdqu	ymm4, ymmword ptr [rcx + r11]
     a58:      	vpabsb	ymm5, ymm4
     a5d:      	vpsignb	ymm2, ymm2, ymm4
     a62:      	vpmaddubsw	ymm2, ymm5, ymm2
     a67:      	vpbroadcastw	xmm4, word ptr [rcx + r11 - 0x2]
     a6e:      	vpmaddwd	ymm2, ymm2, ymm0
     a72:      	vcvtph2ps	ymm4, xmm4
     a77:      	vmulps	ymm3, ymm3, ymm4
     a7b:      	vcvtdq2ps	ymm2, ymm2
     a7f:      	vfmadd231ps	ymm1, ymm3, ymm2 # ymm1 = (ymm3 * ymm2) + ymm1
     a84:      	add	r11, 0x22
     a88:      	cmp	r9, r11
     a8b:      	jne	0xa40 <mixed1+0x90>
     a8d:      	vextractf128	xmm2, ymm1, 0x1
     a93:      	vaddps	xmm1, xmm1, xmm2
     a97:      	vshufpd	xmm2, xmm1, xmm1, 0x1   # xmm2 = xmm1[1,0]
     a9c:      	vaddps	xmm1, xmm1, xmm2
     aa0:      	vmovshdup	xmm2, xmm1      # xmm2 = xmm1[1,1,3,3]
     aa4:      	vaddss	xmm1, xmm1, xmm2
     aa8:      	vmovss	dword ptr [r8 + 4*r10], xmm1
     aae:      	inc	r10
     ab1:      	add	rcx, r9
     ab4:      	cmp	r10, rax
     ab7:      	jne	0xa30 <mixed1+0x80>
     abd:      	add	rsp, 0x28
     ac1:      	pop	rdi
     ac2:      	pop	rsi
     ac3:      	vzeroupper
     ac6:      	ret
     ac7:      	test	r9d, r9d
     aca:      	jle	0xabd <mixed1+0x10d>
     acc:      	mov	eax, r9d
     acf:      	shl	rax, 0x2
     ad3:      	mov	rcx, r8
     ad6:      	xor	edx, edx
     ad8:      	mov	r8, rax
     adb:      	add	rsp, 0x28
     adf:      	pop	rdi
     ae0:      	pop	rsi
     ae1:      	jmp	0xae6 <mixed1+0x136>
     ae6:      	mov	dword ptr [rsp + 0x20], eax
     aea:      	vzeroupper
     aed:      	call	0xaf2 <mixed1+0x142>
     af2:      	nop
     af3:      	add	rsp, 0x28
     af7:      	pop	rdi
     af8:      	pop	rsi
     af9:      	ret
     afa:      	nop	word ptr [rax + rax]
