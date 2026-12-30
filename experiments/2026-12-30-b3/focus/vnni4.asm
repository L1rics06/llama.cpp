<vnni4>:
     6c0:      	push	r15
     6c2:      	push	r14
     6c4:      	push	r12
     6c6:      	push	rsi
     6c7:      	push	rdi
     6c8:      	push	rbx
     6c9:      	sub	rsp, 0x38
     6cd:      	vmovdqa	xmmword ptr [rsp + 0x20], xmm8
     6d3:      	vmovdqa	xmmword ptr [rsp + 0x10], xmm7
     6d9:      	vmovaps	xmmword ptr [rsp], xmm6
     6de:      	mov	eax, dword ptr [rsp + 0x90]
     6e5:      	test	eax, eax
     6e7:      	jle	0x8f3 <vnni4+0x233>
     6ed:      	mov	r10d, eax
     6f0:      	mov	r11, r10
     6f3:      	shl	r11, 0x5
     6f7:      	lea	r11, [r11 + 2*r10]
     6fb:      	xor	esi, esi
     6fd:      	vpbroadcastb	ymm0, byte ptr [rip + 0x2] # 0x708 <vnni4+0x48>
     706:      	nop	word ptr cs:[rax + rax]
     710:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
     716:      	vpmovmskb	edi, ymm1
     71a:      	test	edi, edi
     71c:      	jne	0x901 <vnni4+0x241>
     722:      	add	rsi, 0x22
     726:      	cmp	r11, rsi
     729:      	jne	0x710 <vnni4+0x50>
     72b:      	cmp	r9d, 0x4
     72f:      	jl	0x8f9 <vnni4+0x239>
     735:      	lea	esi, [r9 - 0x4]
     739:      	mov	rdi, r10
     73c:      	shl	rdi, 0x7
     740:      	lea	rdi, [rdi + 8*r10]
     744:      	xor	r10d, r10d
     747:      	mov	rbx, rcx
     74a:      	nop	word ptr [rax + rax]
     750:      	xor	r14d, r14d
     753:      	vpxor	xmm0, xmm0, xmm0
     757:      	vpxor	xmm1, xmm1, xmm1
     75b:      	vxorps	xmm2, xmm2, xmm2
     75f:      	vxorps	xmm3, xmm3, xmm3
     763:      	nop	word ptr cs:[rax + rax]
     770:      	vpbroadcastw	xmm4, word ptr [rdx + r14]
     776:      	vmovdqu	ymm5, ymmword ptr [rdx + r14 + 0x2]
     77d:      	vcvtph2ps	ymm4, xmm4
     782:      	vmovdqu	ymm6, ymmword ptr [rbx + r14 + 0x2]
     789:      	vpabsb	ymm7, ymm6
     78e:      	vpsignb	ymm6, ymm5, ymm6
     793:      	vpxor	xmm8, xmm8, xmm8
     798:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     79d:      	vpbroadcastw	xmm6, word ptr [rbx + r14]
     7a3:      	vcvtph2ps	ymm6, xmm6
     7a8:      	lea	r15, [rbx + r14]
     7ac:      	vmulps	ymm6, ymm4, ymm6
     7b0:      	vcvtdq2ps	ymm7, ymm8
     7b5:      	vfmadd231ps	ymm3, ymm6, ymm7 # ymm3 = (ymm6 * ymm7) + ymm3
     7ba:      	lea	r12, [r15 + r11]
     7be:      	vmovdqu	ymm6, ymmword ptr [r11 + r15 + 0x2]
     7c5:      	vpabsb	ymm7, ymm6
     7ca:      	vpsignb	ymm6, ymm5, ymm6
     7cf:      	vpxor	xmm8, xmm8, xmm8
     7d4:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     7d9:      	vpbroadcastw	xmm6, word ptr [r11 + r15]
     7df:      	vcvtph2ps	ymm6, xmm6
     7e4:      	vmulps	ymm6, ymm4, ymm6
     7e8:      	vcvtdq2ps	ymm7, ymm8
     7ed:      	vfmadd231ps	ymm2, ymm6, ymm7 # ymm2 = (ymm6 * ymm7) + ymm2
     7f2:      	vmovdqu	ymm6, ymmword ptr [r11 + r12 + 0x2]
     7f9:      	vpabsb	ymm7, ymm6
     7fe:      	vpsignb	ymm6, ymm5, ymm6
     803:      	vpxor	xmm8, xmm8, xmm8
     808:      	{vex}	vpdpbusd	ymm8, ymm7, ymm6
     80d:      	vpbroadcastw	xmm6, word ptr [r11 + r12]
     813:      	lea	r15, [r12 + r11]
     817:      	vcvtph2ps	ymm6, xmm6
     81c:      	vmulps	ymm6, ymm4, ymm6
     820:      	vcvtdq2ps	ymm7, ymm8
     825:      	vfmadd231ps	ymm1, ymm6, ymm7 # ymm1 = (ymm6 * ymm7) + ymm1
     82a:      	vmovdqu	ymm6, ymmword ptr [r11 + r15 + 0x2]
     831:      	vpabsb	ymm7, ymm6
     836:      	vpsignb	ymm5, ymm5, ymm6
     83b:      	vpxor	xmm6, xmm6, xmm6
     83f:      	vpbroadcastw	xmm8, word ptr [r11 + r15]
     845:      	{vex}	vpdpbusd	ymm6, ymm7, ymm5
     84a:      	vcvtph2ps	ymm5, xmm8
     84f:      	vmulps	ymm4, ymm4, ymm5
     853:      	vcvtdq2ps	ymm5, ymm6
     857:      	vfmadd231ps	ymm0, ymm4, ymm5 # ymm0 = (ymm4 * ymm5) + ymm0
     85c:      	add	r14, 0x22
     860:      	cmp	r11, r14
     863:      	jne	0x770 <vnni4+0xb0>
     869:      	vextractf128	xmm4, ymm3, 0x1
     86f:      	vaddps	xmm3, xmm3, xmm4
     873:      	vshufpd	xmm4, xmm3, xmm3, 0x1   # xmm4 = xmm3[1,0]
     878:      	vaddps	xmm3, xmm3, xmm4
     87c:      	vextractf128	xmm4, ymm2, 0x1
     882:      	vaddps	xmm2, xmm2, xmm4
     886:      	vshufpd	xmm4, xmm2, xmm2, 0x1   # xmm4 = xmm2[1,0]
     88b:      	vaddps	xmm2, xmm2, xmm4
     88f:      	vextractf128	xmm4, ymm1, 0x1
     895:      	vaddps	xmm1, xmm1, xmm4
     899:      	vshufpd	xmm4, xmm1, xmm1, 0x1   # xmm4 = xmm1[1,0]
     89e:      	vaddps	xmm1, xmm1, xmm4
     8a2:      	vextractf128	xmm4, ymm0, 0x1
     8a8:      	vaddps	xmm0, xmm0, xmm4
     8ac:      	vshufpd	xmm4, xmm0, xmm0, 0x1   # xmm4 = xmm0[1,0]
     8b1:      	vaddps	xmm0, xmm0, xmm4
     8b5:      	vunpcklps	xmm4, xmm3, xmm2 # xmm4 = xmm3[0],xmm2[0],xmm3[1],xmm2[1]
     8b9:      	vmovlhps	xmm4, xmm4, xmm1        # xmm4 = xmm4[0],xmm1[0]
     8bd:      	vinsertps	xmm4, xmm4, xmm0, 0x30 # xmm4 = xmm4[0,1,2],xmm0[0]
     8c3:      	vinsertps	xmm2, xmm2, xmm3, 0x4c # xmm2 = xmm3[1],xmm2[1],zero,zero
     8c9:      	vshufps	xmm1, xmm2, xmm1, 0xd4  # xmm1 = xmm2[0,1],xmm1[1,3]
     8ce:      	vinsertps	xmm0, xmm1, xmm0, 0x70 # xmm0 = xmm1[0,1,2],xmm0[1]
     8d4:      	vaddps	xmm0, xmm4, xmm0
     8d8:      	vmovups	xmmword ptr [r8 + 4*r10], xmm0
     8de:      	add	r10, 0x4
     8e2:      	add	rbx, rdi
     8e5:      	cmp	r10, rsi
     8e8:      	jbe	0x750 <vnni4+0x90>
     8ee:      	jmp	0x9b0 <vnni4+0x2f0>
     8f3:      	cmp	r9d, 0x4
     8f7:      	jge	0x927 <vnni4+0x267>
     8f9:      	xor	r10d, r10d
     8fc:      	jmp	0x9b0 <vnni4+0x2f0>
     901:      	vmovaps	xmm6, xmmword ptr [rsp]
     906:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     90c:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     912:      	add	rsp, 0x38
     916:      	pop	rbx
     917:      	pop	rdi
     918:      	pop	rsi
     919:      	pop	r12
     91b:      	pop	r14
     91d:      	pop	r15
     91f:      	vzeroupper
     922:      	jmp	0x927 <vnni4+0x267>
     927:      	lea	r10d, [r9 - 0x4]
     92b:      	mov	esi, r10d
     92e:      	shr	esi, 0x2
     931:      	inc	esi
     933:      	mov	r11d, esi
     936:      	and	r11d, 0x7
     93a:      	cmp	r10d, 0x1c
     93e:      	jae	0x945 <vnni4+0x285>
     940:      	xor	r10d, r10d
     943:      	jmp	0x98a <vnni4+0x2ca>
     945:      	lea	rdi, [r8 + 0x70]
     949:      	shl	rsi, 0x2
     94d:      	and	rsi, -0x20
     951:      	xor	r10d, r10d
     954:      	vpxor	xmm0, xmm0, xmm0
     958:      	nop	dword ptr [rax + rax]
     960:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x70], ymm0
     967:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x50], ymm0
     96e:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x30], ymm0
     975:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x10], ymm0
     97c:      	add	r10, 0x20
     980:      	cmp	rsi, r10
     983:      	jne	0x960 <vnni4+0x2a0>
     985:      	test	r11, r11
     988:      	je	0x9b0 <vnni4+0x2f0>
     98a:      	shl	r11d, 0x2
     98e:      	vpxor	xmm0, xmm0, xmm0
     992:      	nop	word ptr cs:[rax + rax]
     9a0:      	vmovdqu	xmmword ptr [r8 + 4*r10], xmm0
     9a6:      	add	r10, 0x4
     9aa:      	add	r11, -0x4
     9ae:      	jne	0x9a0 <vnni4+0x2e0>
     9b0:      	cmp	r10d, r9d
     9b3:      	jge	0xa7d <vnni4+0x3bd>
     9b9:      	mov	r11d, r10d
     9bc:      	test	eax, eax
     9be:      	jle	0xa9f <vnni4+0x3df>
     9c4:      	mov	r9d, r9d
     9c7:      	mov	eax, eax
     9c9:      	mov	r10, rax
     9cc:      	shl	r10, 0x5
     9d0:      	lea	rax, [r10 + 2*rax]
     9d4:      	mov	r10, rax
     9d7:      	imul	r10, r11
     9db:      	add	rcx, r10
     9de:      	add	rcx, 0x2
     9e2:      	nop	word ptr cs:[rax + rax]
     9f0:      	xor	r10d, r10d
     9f3:      	vpxor	xmm0, xmm0, xmm0
     9f7:      	nop	word ptr [rax + rax]
     a00:      	vpbroadcastw	xmm1, word ptr [rdx + r10]
     a06:      	vcvtph2ps	ymm1, xmm1
     a0b:      	vmovdqu	ymm2, ymmword ptr [rdx + r10 + 0x2]
     a12:      	vmovdqu	ymm3, ymmword ptr [rcx + r10]
     a18:      	vpabsb	ymm4, ymm3
     a1d:      	vpsignb	ymm2, ymm2, ymm3
     a22:      	vpxor	xmm3, xmm3, xmm3
     a26:      	vpbroadcastw	xmm5, word ptr [rcx + r10 - 0x2]
     a2d:      	{vex}	vpdpbusd	ymm3, ymm4, ymm2
     a32:      	vcvtph2ps	ymm2, xmm5
     a37:      	vmulps	ymm1, ymm1, ymm2
     a3b:      	vcvtdq2ps	ymm2, ymm3
     a3f:      	vfmadd231ps	ymm0, ymm1, ymm2 # ymm0 = (ymm1 * ymm2) + ymm0
     a44:      	add	r10, 0x22
     a48:      	cmp	rax, r10
     a4b:      	jne	0xa00 <vnni4+0x340>
     a4d:      	vextractf128	xmm1, ymm0, 0x1
     a53:      	vaddps	xmm0, xmm0, xmm1
     a57:      	vshufpd	xmm1, xmm0, xmm0, 0x1   # xmm1 = xmm0[1,0]
     a5c:      	vaddps	xmm0, xmm0, xmm1
     a60:      	vmovshdup	xmm1, xmm0      # xmm1 = xmm0[1,1,3,3]
     a64:      	vaddss	xmm0, xmm0, xmm1
     a68:      	vmovss	dword ptr [r8 + 4*r11], xmm0
     a6e:      	inc	r11
     a71:      	add	rcx, rax
     a74:      	cmp	r11, r9
     a77:      	jne	0x9f0 <vnni4+0x330>
     a7d:      	vmovaps	xmm6, xmmword ptr [rsp]
     a82:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     a88:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     a8e:      	add	rsp, 0x38
     a92:      	pop	rbx
     a93:      	pop	rdi
     a94:      	pop	rsi
     a95:      	pop	r12
     a97:      	pop	r14
     a99:      	pop	r15
     a9b:      	vzeroupper
     a9e:      	ret
     a9f:      	lea	rcx, [r8 + 4*r11]
     aa3:      	not	r10d
     aa6:      	add	r9d, r10d
     aa9:      	lea	r8, [4*r9 + 0x4]
     ab1:      	xor	edx, edx
     ab3:      	vmovaps	xmm6, xmmword ptr [rsp]
     ab8:      	vmovaps	xmm7, xmmword ptr [rsp + 0x10]
     abe:      	vmovaps	xmm8, xmmword ptr [rsp + 0x20]
     ac4:      	add	rsp, 0x38
     ac8:      	pop	rbx
     ac9:      	pop	rdi
     aca:      	pop	rsi
     acb:      	pop	r12
     acd:      	pop	r14
     acf:      	pop	r15
     ad1:      	vzeroupper
     ad4:      	jmp	0xad9 <vnni4+0x419>
