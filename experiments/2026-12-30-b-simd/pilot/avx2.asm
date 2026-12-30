0:      	test	r9d, r9d
       3:      	jle	0xca <avx2+0xca>
       9:      	mov	eax, dword ptr [rsp + 0x28]
       d:      	test	eax, eax
       f:      	jle	0xce <avx2+0xce>
      15:      	mov	r10d, eax
      18:      	mov	eax, r9d
      1b:      	mov	r9, r10
      1e:      	shl	r9, 0x5
      22:      	lea	r9, [r9 + 2*r10]
      26:      	xor	r10d, r10d
      29:      	nop	dword ptr [rax]
      30:      	vpxor	xmm0, xmm0, xmm0
      34:      	xor	r11d, r11d
      37:      	nop	word ptr [rax + rax]
      40:      	vpmovsxbw	ymm1, xmmword ptr [rcx + r11 + 0x2]
      47:      	vpmovsxbw	ymm2, xmmword ptr [rcx + r11 + 0x12]
      4e:      	vpmovsxbw	ymm3, xmmword ptr [rdx + r11 + 0x2]
      55:      	vpmaddwd	ymm1, ymm1, ymm3
      59:      	vpmovsxbw	ymm3, xmmword ptr [rdx + r11 + 0x12]
      60:      	vpmaddwd	ymm2, ymm2, ymm3
      64:      	vpaddd	ymm1, ymm1, ymm2
      68:      	vextracti128	xmm2, ymm1, 0x1
      6e:      	vpaddd	xmm1, xmm1, xmm2
      72:      	vpsrldq	xmm2, xmm1, 0x8         # xmm2 = xmm1[8,9,10,11,12,13,14,15],zero,zero,zero,zero,zero,zero,zero,zero
      77:      	vpaddd	xmm1, xmm1, xmm2
      7b:      	vpshufd	xmm2, xmm1, 0x55        # xmm2 = xmm1[1,1,1,1]
      80:      	vpaddd	xmm1, xmm1, xmm2
      84:      	vpinsrw	xmm2, xmm0, word ptr [rcx + r11], 0x0
      8b:      	vpinsrw	xmm3, xmm0, word ptr [rdx + r11], 0x0
      92:      	vcvtph2ps	xmm2, xmm2
      97:      	vcvtdq2ps	xmm1, xmm1
      9b:      	vcvtph2ps	xmm3, xmm3
      a0:      	vmulss	xmm2, xmm2, xmm3
      a4:      	vmulss	xmm1, xmm2, xmm1
      a8:      	vaddss	xmm0, xmm0, xmm1
      ac:      	add	r11, 0x22
      b0:      	cmp	r9, r11
      b3:      	jne	0x40 <avx2+0x40>
      b5:      	vmovss	dword ptr [r8 + 4*r10], xmm0
      bb:      	inc	r10
      be:      	add	rcx, r9
      c1:      	cmp	r10, rax
      c4:      	jne	0x30 <avx2+0x30>
      ca:      	vzeroupper
      cd:      	ret
      ce:      	mov	eax, r9d
      d1:      	shl	rax, 0x2
      d5:      	mov	rcx, r8
      d8:      	xor	edx, edx
      da:      	mov	r8, rax
      dd:      	jmp	0xe2 <avx2+0xe2>
      e2:      	nop	word ptr cs:[rax + rax]
