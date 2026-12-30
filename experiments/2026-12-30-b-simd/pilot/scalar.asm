0:      	push	rsi
       1:      	push	rdi
       2:      	push	rbp
       3:      	push	rbx
       4:      	test	r9d, r9d
       7:      	jle	0x2b8 <scalar+0x2b8>
       d:      	mov	eax, dword ptr [rsp + 0x48]
      11:      	test	eax, eax
      13:      	jle	0x2bd <scalar+0x2bd>
      19:      	mov	r10d, eax
      1c:      	mov	eax, r9d
      1f:      	add	rcx, 0x21
      23:      	mov	r9, r10
      26:      	shl	r9, 0x5
      2a:      	lea	r9, [r9 + 2*r10]
      2e:      	xor	r10d, r10d
      31:      	nop	word ptr cs:[rax + rax]
      40:      	vxorps	xmm0, xmm0, xmm0
      44:      	xor	r11d, r11d
      47:      	nop	word ptr [rax + rax]
      50:      	movsx	esi, byte ptr [rcx + r11 - 0x1f]
      56:      	movsx	edi, byte ptr [rdx + r11 + 0x2]
      5c:      	imul	edi, esi
      5f:      	movsx	esi, byte ptr [rcx + r11 - 0x1e]
      65:      	movsx	ebx, byte ptr [rdx + r11 + 0x3]
      6b:      	imul	ebx, esi
      6e:      	add	ebx, edi
      70:      	movsx	esi, byte ptr [rcx + r11 - 0x1d]
      76:      	movsx	edi, byte ptr [rdx + r11 + 0x4]
      7c:      	imul	edi, esi
      7f:      	movsx	esi, byte ptr [rcx + r11 - 0x1c]
      85:      	movsx	ebp, byte ptr [rdx + r11 + 0x5]
      8b:      	imul	ebp, esi
      8e:      	add	ebp, edi
      90:      	add	ebp, ebx
      92:      	movsx	esi, byte ptr [rcx + r11 - 0x1b]
      98:      	movsx	edi, byte ptr [rdx + r11 + 0x6]
      9e:      	imul	edi, esi
      a1:      	movsx	esi, byte ptr [rcx + r11 - 0x1a]
      a7:      	movsx	ebx, byte ptr [rdx + r11 + 0x7]
      ad:      	imul	ebx, esi
      b0:      	add	ebx, edi
      b2:      	movsx	esi, byte ptr [rcx + r11 - 0x19]
      b8:      	movsx	edi, byte ptr [rdx + r11 + 0x8]
      be:      	imul	edi, esi
      c1:      	add	edi, ebx
      c3:      	add	edi, ebp
      c5:      	movsx	esi, byte ptr [rcx + r11 - 0x18]
      cb:      	movsx	ebx, byte ptr [rdx + r11 + 0x9]
      d1:      	imul	ebx, esi
      d4:      	movsx	esi, byte ptr [rcx + r11 - 0x17]
      da:      	movsx	ebp, byte ptr [rdx + r11 + 0xa]
      e0:      	imul	ebp, esi
      e3:      	add	ebp, ebx
      e5:      	movsx	esi, byte ptr [rcx + r11 - 0x16]
      eb:      	movsx	ebx, byte ptr [rdx + r11 + 0xb]
      f1:      	imul	ebx, esi
      f4:      	add	ebx, ebp
      f6:      	movsx	ebp, byte ptr [rcx + r11 - 0x15]
      fc:      	movsx	esi, byte ptr [rdx + r11 + 0xc]
     102:      	imul	esi, ebp
     105:      	add	esi, ebx
     107:      	add	esi, edi
     109:      	movsx	edi, byte ptr [rcx + r11 - 0x14]
     10f:      	movsx	ebx, byte ptr [rdx + r11 + 0xd]
     115:      	imul	ebx, edi
     118:      	movsx	edi, byte ptr [rcx + r11 - 0x13]
     11e:      	movsx	ebp, byte ptr [rdx + r11 + 0xe]
     124:      	imul	ebp, edi
     127:      	add	ebp, ebx
     129:      	movsx	edi, byte ptr [rcx + r11 - 0x12]
     12f:      	movsx	ebx, byte ptr [rdx + r11 + 0xf]
     135:      	imul	ebx, edi
     138:      	add	ebx, ebp
     13a:      	movsx	edi, byte ptr [rcx + r11 - 0x11]
     140:      	movsx	ebp, byte ptr [rdx + r11 + 0x10]
     146:      	imul	ebp, edi
     149:      	add	ebp, ebx
     14b:      	movsx	ebx, byte ptr [rcx + r11 - 0x10]
     151:      	movsx	edi, byte ptr [rdx + r11 + 0x11]
     157:      	imul	edi, ebx
     15a:      	add	edi, ebp
     15c:      	add	edi, esi
     15e:      	movsx	esi, byte ptr [rcx + r11 - 0xf]
     164:      	movsx	ebx, byte ptr [rdx + r11 + 0x12]
     16a:      	imul	ebx, esi
     16d:      	movsx	esi, byte ptr [rcx + r11 - 0xe]
     173:      	movsx	ebp, byte ptr [rdx + r11 + 0x13]
     179:      	imul	ebp, esi
     17c:      	add	ebp, ebx
     17e:      	movsx	esi, byte ptr [rcx + r11 - 0xd]
     184:      	movsx	ebx, byte ptr [rdx + r11 + 0x14]
     18a:      	imul	ebx, esi
     18d:      	add	ebx, ebp
     18f:      	movsx	esi, byte ptr [rcx + r11 - 0xc]
     195:      	movsx	ebp, byte ptr [rdx + r11 + 0x15]
     19b:      	imul	ebp, esi
     19e:      	add	ebp, ebx
     1a0:      	movsx	esi, byte ptr [rcx + r11 - 0xb]
     1a6:      	movsx	ebx, byte ptr [rdx + r11 + 0x16]
     1ac:      	imul	ebx, esi
     1af:      	add	ebx, ebp
     1b1:      	movsx	ebp, byte ptr [rcx + r11 - 0xa]
     1b7:      	movsx	esi, byte ptr [rdx + r11 + 0x17]
     1bd:      	imul	esi, ebp
     1c0:      	add	esi, ebx
     1c2:      	add	esi, edi
     1c4:      	movsx	edi, byte ptr [rcx + r11 - 0x9]
     1ca:      	movsx	ebx, byte ptr [rdx + r11 + 0x18]
     1d0:      	imul	ebx, edi
     1d3:      	movsx	edi, byte ptr [rcx + r11 - 0x8]
     1d9:      	movsx	ebp, byte ptr [rdx + r11 + 0x19]
     1df:      	imul	ebp, edi
     1e2:      	add	ebp, ebx
     1e4:      	movsx	edi, byte ptr [rcx + r11 - 0x7]
     1ea:      	movsx	ebx, byte ptr [rdx + r11 + 0x1a]
     1f0:      	imul	ebx, edi
     1f3:      	add	ebx, ebp
     1f5:      	movsx	edi, byte ptr [rcx + r11 - 0x6]
     1fb:      	movsx	ebp, byte ptr [rdx + r11 + 0x1b]
     201:      	imul	ebp, edi
     204:      	add	ebp, ebx
     206:      	movsx	edi, byte ptr [rcx + r11 - 0x5]
     20c:      	movsx	ebx, byte ptr [rdx + r11 + 0x1c]
     212:      	imul	ebx, edi
     215:      	add	ebx, ebp
     217:      	movsx	edi, byte ptr [rcx + r11 - 0x4]
     21d:      	movsx	ebp, byte ptr [rdx + r11 + 0x1d]
     223:      	imul	ebp, edi
     226:      	add	ebp, ebx
     228:      	movsx	edi, byte ptr [rcx + r11 - 0x3]
     22e:      	movsx	ebx, byte ptr [rdx + r11 + 0x1e]
     234:      	imul	ebx, edi
     237:      	add	ebx, ebp
     239:      	add	ebx, esi
     23b:      	movsx	esi, byte ptr [rcx + r11 - 0x2]
     241:      	movsx	edi, byte ptr [rdx + r11 + 0x1f]
     247:      	imul	edi, esi
     24a:      	movsx	esi, byte ptr [rcx + r11 - 0x1]
     250:      	movsx	ebp, byte ptr [rdx + r11 + 0x20]
     256:      	imul	ebp, esi
     259:      	add	ebp, edi
     25b:      	movsx	esi, byte ptr [rcx + r11]
     260:      	movsx	edi, byte ptr [rdx + r11 + 0x21]
     266:      	imul	edi, esi
     269:      	add	edi, ebp
     26b:      	add	edi, ebx
     26d:      	vcvtsi2ss	xmm1, xmm5, edi
     271:      	vpinsrw	xmm2, xmm0, word ptr [rcx + r11 - 0x21], 0x0
     279:      	vpinsrw	xmm3, xmm0, word ptr [rdx + r11], 0x0
     280:      	vcvtph2ps	xmm2, xmm2
     285:      	vcvtph2ps	xmm3, xmm3
     28a:      	vmulss	xmm2, xmm2, xmm3
     28e:      	vmulss	xmm1, xmm2, xmm1
     292:      	vaddss	xmm0, xmm0, xmm1
     296:      	add	r11, 0x22
     29a:      	cmp	r9, r11
     29d:      	jne	0x50 <scalar+0x50>
     2a3:      	vmovss	dword ptr [r8 + 4*r10], xmm0
     2a9:      	inc	r10
     2ac:      	add	rcx, r9
     2af:      	cmp	r10, rax
     2b2:      	jne	0x40 <scalar+0x40>
     2b8:      	pop	rbx
     2b9:      	pop	rbp
     2ba:      	pop	rdi
     2bb:      	pop	rsi
     2bc:      	ret
     2bd:      	mov	eax, r9d
     2c0:      	shl	rax, 0x2
     2c4:      	mov	rcx, r8
     2c7:      	xor	edx, edx
     2c9:      	mov	r8, rax
     2cc:      	pop	rbx
     2cd:      	pop	rbp
     2ce:      	pop	rdi
     2cf:      	pop	rsi
     2d0:      	jmp	0x2d5 <scalar+0x2d5>
