1e0:      	test	r9d, r9d
     1e3:      	jle	0x2a7 <broadcast+0xc7>
     1e9:      	mov	eax, dword ptr [rsp + 0x28]
     1ed:      	test	eax, eax
     1ef:      	jle	0x2ab <broadcast+0xcb>
     1f5:      	mov	r10d, eax
     1f8:      	mov	eax, r9d
     1fb:      	mov	r9, r10
     1fe:      	shl	r9, 0x5
     202:      	lea	r9, [r9 + 2*r10]
     206:      	xor	r10d, r10d
     209:      	nop	dword ptr [rax]
     210:      	vxorps	xmm0, xmm0, xmm0
     214:      	xor	r11d, r11d
     217:      	nop	word ptr [rax + rax]
     220:      	vpbroadcastw	xmm1, word ptr [rdx + r11]
     226:      	vcvtph2ps	ymm1, xmm1
     22b:      	vpmovsxbw	ymm2, xmmword ptr [rdx + r11 + 0x2]
     232:      	vpmovsxbw	ymm3, xmmword ptr [rdx + r11 + 0x12]
     239:      	vpmovsxbw	ymm4, xmmword ptr [rcx + r11 + 0x2]
     240:      	vpmaddwd	ymm2, ymm4, ymm2
     244:      	vpmovsxbw	ymm4, xmmword ptr [rcx + r11 + 0x12]
     24b:      	vpmaddwd	ymm3, ymm4, ymm3
     24f:      	vpaddd	ymm2, ymm2, ymm3
     253:      	vpbroadcastw	xmm3, word ptr [rcx + r11]
     259:      	vcvtdq2ps	ymm2, ymm2
     25d:      	vcvtph2ps	ymm3, xmm3
     262:      	vmulps	ymm1, ymm1, ymm3
     266:      	vmulps	ymm1, ymm1, ymm2
     26a:      	vaddps	ymm0, ymm0, ymm1
     26e:      	add	r11, 0x22
     272:      	cmp	r9, r11
     275:      	jne	0x220 <broadcast+0x40>
     277:      	vextractf128	xmm1, ymm0, 0x1
     27d:      	vaddps	xmm0, xmm0, xmm1
     281:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
     286:      	vaddps	xmm0, xmm0, xmm1
     28a:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
     28e:      	vaddss	xmm0, xmm0, xmm1
     292:      	vmovss	dword ptr [r8 + 4*r10], xmm0
     298:      	inc	r10
     29b:      	add	rcx, r9
     29e:      	cmp	r10, rax
     2a1:      	jne	0x210 <broadcast+0x30>
     2a7:      	vzeroupper
     2aa:      	ret
     2ab:      	mov	eax, r9d
     2ae:      	shl	rax, 0x2
     2b2:      	mov	rcx, r8
     2b5:      	xor	edx, edx
     2b7:      	mov	r8, rax
     2ba:      	jmp	0x2bf <broadcast+0xdf>
     2bf:      	nop
