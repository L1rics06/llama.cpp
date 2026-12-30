<mixed1>:
      a0:      	push	rsi
      a1:      	push	rdi
      a2:      	sub	rsp, 0x28
      a6:      	mov	eax, dword ptr [rsp + 0x60]
      aa:      	test	eax, eax
      ac:      	jle	0x1b7 <mixed1+0x117>
      b2:      	mov	r10d, eax
      b5:      	mov	r11, r10
      b8:      	shl	r11, 0x5
      bc:      	lea	r11, [r11 + 2*r10]
      c0:      	xor	esi, esi
      c2:      	vpbroadcastb	ymm0, byte ptr [rip + 0x2] # 0xcd <mixed1+0x2d>
      cb:      	nop	dword ptr [rax + rax]
      d0:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
      d6:      	vpmovmskb	edi, ymm1
      da:      	test	edi, edi
      dc:      	jne	0x1d6 <mixed1+0x136>
      e2:      	add	rsi, 0x22
      e6:      	cmp	r11, rsi
      e9:      	jne	0xd0 <mixed1+0x30>
      eb:      	test	r9d, r9d
      ee:      	jle	0x1ad <mixed1+0x10d>
      f4:      	mov	eax, r9d
      f7:      	add	rcx, 0x2
      fb:      	mov	r9, r10
      fe:      	shl	r9, 0x5
     102:      	lea	r9, [r9 + 2*r10]
     106:      	xor	r10d, r10d
     109:      	vpbroadcastw	ymm0, word ptr [rip + 0x4] # 0x116 <mixed1+0x76>
     112:      	nop	word ptr cs:[rax + rax]
     120:      	vpxor	xmm1, xmm1, xmm1
     124:      	xor	r11d, r11d
     127:      	nop	word ptr [rax + rax]
     130:      	vmovdqu	ymm2, ymmword ptr [rdx + r11 + 0x2]
     137:      	vpbroadcastw	xmm3, word ptr [rdx + r11]
     13d:      	vcvtph2ps	ymm3, xmm3
     142:      	vmovdqu	ymm4, ymmword ptr [rcx + r11]
     148:      	vpabsb	ymm5, ymm4
     14d:      	vpsignb	ymm2, ymm2, ymm4
     152:      	vpmaddubsw	ymm2, ymm5, ymm2
     157:      	vpbroadcastw	xmm4, word ptr [rcx + r11 - 0x2]
     15e:      	vpmaddwd	ymm2, ymm2, ymm0
     162:      	vcvtph2ps	ymm4, xmm4
     167:      	vmulps	ymm3, ymm3, ymm4
     16b:      	vcvtdq2ps	ymm2, ymm2
     16f:      	vfmadd231ps	ymm1, ymm3, ymm2 # ymm1 = (ymm3 * ymm2) + ymm1
     174:      	add	r11, 0x22
     178:      	cmp	r9, r11
     17b:      	jne	0x130 <mixed1+0x90>
     17d:      	vextractf128	xmm2, ymm1, 0x1
     183:      	vaddps	xmm1, xmm1, xmm2
     187:      	vshufpd	xmm2, xmm1, xmm1, 0x1   # xmm2 = xmm1[1,0]
     18c:      	vaddps	xmm1, xmm1, xmm2
     190:      	vmovshdup	xmm2, xmm1      # xmm2 = xmm1[1,1,3,3]
     194:      	vaddss	xmm1, xmm1, xmm2
     198:      	vmovss	dword ptr [r8 + 4*r10], xmm1
     19e:      	inc	r10
     1a1:      	add	rcx, r9
     1a4:      	cmp	r10, rax
     1a7:      	jne	0x120 <mixed1+0x80>
     1ad:      	add	rsp, 0x28
     1b1:      	pop	rdi
     1b2:      	pop	rsi
     1b3:      	vzeroupper
     1b6:      	ret
     1b7:      	test	r9d, r9d
     1ba:      	jle	0x1ad <mixed1+0x10d>
     1bc:      	mov	eax, r9d
     1bf:      	shl	rax, 0x2
     1c3:      	mov	rcx, r8
     1c6:      	xor	edx, edx
     1c8:      	mov	r8, rax
     1cb:      	add	rsp, 0x28
     1cf:      	pop	rdi
     1d0:      	pop	rsi
     1d1:      	jmp	0x1d6 <mixed1+0x136>
     1d6:      	mov	dword ptr [rsp + 0x20], eax
     1da:      	vzeroupper
     1dd:      	call	0x1e2 <mixed1+0x142>
     1e2:      	nop
     1e3:      	add	rsp, 0x28
     1e7:      	pop	rdi
     1e8:      	pop	rsi
     1e9:      	ret
     1ea:      	nop	word ptr [rax + rax]
