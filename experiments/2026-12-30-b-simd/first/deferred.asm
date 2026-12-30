f0:      	test	r9d, r9d
      f3:      	jle	0x1be <deferred+0xce>
      f9:      	mov	eax, dword ptr [rsp + 0x28]
      fd:      	test	eax, eax
      ff:      	jle	0x1c2 <deferred+0xd2>
     105:      	mov	r10d, eax
     108:      	mov	eax, r9d
     10b:      	mov	r9, r10
     10e:      	shl	r9, 0x5
     112:      	lea	r9, [r9 + 2*r10]
     116:      	xor	r10d, r10d
     119:      	nop	dword ptr [rax]
     120:      	vpxor	xmm0, xmm0, xmm0
     124:      	xor	r11d, r11d
     127:      	nop	word ptr [rax + rax]
     130:      	vpmovsxbw	ymm1, xmmword ptr [rcx + r11 + 0x2]
     137:      	vpmovsxbw	ymm2, xmmword ptr [rcx + r11 + 0x12]
     13e:      	vpmovsxbw	ymm3, xmmword ptr [rdx + r11 + 0x2]
     145:      	vpmaddwd	ymm1, ymm1, ymm3
     149:      	vpmovsxbw	ymm3, xmmword ptr [rdx + r11 + 0x12]
     150:      	vpmaddwd	ymm2, ymm2, ymm3
     154:      	vpaddd	ymm1, ymm1, ymm2
     158:      	vcvtdq2ps	ymm1, ymm1
     15c:      	vpinsrw	xmm2, xmm0, word ptr [rcx + r11], 0x0
     163:      	vpinsrw	xmm3, xmm0, word ptr [rdx + r11], 0x0
     16a:      	vcvtph2ps	xmm2, xmm2
     16f:      	vcvtph2ps	xmm3, xmm3
     174:      	vmulss	xmm2, xmm2, xmm3
     178:      	vbroadcastss	ymm2, xmm2
     17d:      	vmulps	ymm1, ymm2, ymm1
     181:      	vaddps	ymm0, ymm0, ymm1
     185:      	add	r11, 0x22
     189:      	cmp	r9, r11
     18c:      	jne	0x130 <deferred+0x40>
     18e:      	vextractf128	xmm1, ymm0, 0x1
     194:      	vaddps	xmm0, xmm0, xmm1
     198:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
     19d:      	vaddps	xmm0, xmm0, xmm1
     1a1:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
     1a5:      	vaddss	xmm0, xmm0, xmm1
     1a9:      	vmovss	dword ptr [r8 + 4*r10], xmm0
     1af:      	inc	r10
     1b2:      	add	rcx, r9
     1b5:      	cmp	r10, rax
     1b8:      	jne	0x120 <deferred+0x30>
     1be:      	vzeroupper
     1c1:      	ret
     1c2:      	mov	eax, r9d
     1c5:      	shl	rax, 0x2
     1c9:      	mov	rcx, r8
     1cc:      	xor	edx, edx
     1ce:      	mov	r8, rax
     1d1:      	jmp	0x1d6 <deferred+0xe6>
     1d6:      	nop	word ptr cs:[rax + rax]
