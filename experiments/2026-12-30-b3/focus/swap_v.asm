<swap_v>:
     360:      	push	r15
     362:      	push	r14
     364:      	push	r13
     366:      	push	r12
     368:      	push	rsi
     369:      	push	rdi
     36a:      	push	rbx
     36b:      	sub	rsp, 0x60
     36f:      	vmovdqa	xmmword ptr [rsp + 0x50], xmm8
     375:      	vmovaps	xmmword ptr [rsp + 0x40], xmm7
     37b:      	vmovdqa	xmmword ptr [rsp + 0x30], xmm6
     381:      	mov	eax, dword ptr [rsp + 0xc0]
     388:      	test	eax, eax
     38a:      	jle	0x599 <swap_v+0x239>
     390:      	mov	r10d, eax
     393:      	mov	r11, r10
     396:      	shl	r11, 0x5
     39a:      	lea	r11, [r11 + 2*r10]
     39e:      	xor	esi, esi
     3a0:      	vpbroadcastb	ymm0, byte ptr [rip + 0x1] # 0x3aa <swap_v+0x4a>
     3a9:      	nop	dword ptr [rax]
     3b0:      	vpcmpeqb	ymm1, ymm0, ymmword ptr [rdx + rsi + 0x2]
     3b6:      	vpmovmskb	edi, ymm1
     3ba:      	test	edi, edi
     3bc:      	jne	0x5a7 <swap_v+0x247>
     3c2:      	add	rsi, 0x22
     3c6:      	cmp	r11, rsi
     3c9:      	jne	0x3b0 <swap_v+0x50>
     3cb:      	cmp	r9d, 0x4
     3cf:      	jl	0x59f <swap_v+0x23f>
     3d5:      	lea	r11d, [r9 - 0x4]
     3d9:      	lea	rsi, [rcx + 0x2]
     3dd:      	mov	rdi, r10
     3e0:      	shl	rdi, 0x7
     3e4:      	lea	rdi, [rdi + 8*r10]
     3e8:      	mov	rbx, r10
     3eb:      	shl	rbx, 0x5
     3ef:      	lea	rbx, [rbx + 2*r10]
     3f3:      	xor	r10d, r10d
     3f6:      	lea	r14, [rip]              # 0x3fd <swap_v+0x9d>
     3fd:      	nop	dword ptr [rax]
     400:      	xor	r15d, r15d
     403:      	vpxor	xmm0, xmm0, xmm0
     407:      	vpxor	xmm1, xmm1, xmm1
     40b:      	vxorps	xmm2, xmm2, xmm2
     40f:      	vxorps	xmm3, xmm3, xmm3
     413:      	nop	word ptr cs:[rax + rax]
     420:      	vmovdqu	ymm5, ymmword ptr [rdx + r15 + 0x2]
     427:      	movzx	r12d, word ptr [rdx + r15]
     42c:      	vmovss	xmm4, dword ptr [r14 + 4*r12]
     432:      	vpabsb	ymm6, ymm5
     437:      	lea	r12, [rsi + r15]
     43b:      	vmovdqu	ymm7, ymmword ptr [rsi + r15]
     441:      	vpsignb	ymm7, ymm7, ymm5
     446:      	vpxor	xmm8, xmm8, xmm8
     44b:      	{vex}	vpdpbusd	ymm8, ymm6, ymm7
     450:      	movzx	r13d, word ptr [rsi + r15 - 0x2]
     456:      	vmulss	xmm7, xmm4, dword ptr [r14 + 4*r13]
     45c:      	vbroadcastss	ymm7, xmm7
     461:      	vcvtdq2ps	ymm8, ymm8
     466:      	vfmadd231ps	ymm3, ymm7, ymm8 # ymm3 = (ymm7 * ymm8) + ymm3
     46b:      	lea	r13, [r12 + rbx]
     46f:      	vmovdqu	ymm7, ymmword ptr [rbx + r12]
     475:      	vpsignb	ymm7, ymm7, ymm5
     47a:      	vxorps	xmm8, xmm8, xmm8
     47f:      	{vex}	vpdpbusd	ymm8, ymm6, ymm7
     484:      	movzx	r12d, word ptr [rbx + r12 - 0x2]
     48a:      	vmulss	xmm7, xmm4, dword ptr [r14 + 4*r12]
     490:      	vbroadcastss	ymm7, xmm7
     495:      	vcvtdq2ps	ymm8, ymm8
     49a:      	vfmadd231ps	ymm2, ymm7, ymm8 # ymm2 = (ymm7 * ymm8) + ymm2
     49f:      	vmovdqu	ymm7, ymmword ptr [rbx + r13]
     4a5:      	vpsignb	ymm7, ymm7, ymm5
     4aa:      	vxorps	xmm8, xmm8, xmm8
     4af:      	{vex}	vpdpbusd	ymm8, ymm6, ymm7
     4b4:      	movzx	r12d, word ptr [rbx + r13 - 0x2]
     4ba:      	vmulss	xmm7, xmm4, dword ptr [r14 + 4*r12]
     4c0:      	lea	r12, [r13 + rbx]
     4c5:      	vbroadcastss	ymm7, xmm7
     4ca:      	vcvtdq2ps	ymm8, ymm8
     4cf:      	vfmadd231ps	ymm1, ymm7, ymm8 # ymm1 = (ymm7 * ymm8) + ymm1
     4d4:      	vmovdqu	ymm7, ymmword ptr [rbx + r12]
     4da:      	vpsignb	ymm5, ymm7, ymm5
     4df:      	vpxor	xmm7, xmm7, xmm7
     4e3:      	{vex}	vpdpbusd	ymm7, ymm6, ymm5
     4e8:      	movzx	r12d, word ptr [rbx + r12 - 0x2]
     4ee:      	vmulss	xmm4, xmm4, dword ptr [r14 + 4*r12]
     4f4:      	vbroadcastss	ymm4, xmm4
     4f9:      	vcvtdq2ps	ymm5, ymm7
     4fd:      	vfmadd231ps	ymm0, ymm4, ymm5 # ymm0 = (ymm4 * ymm5) + ymm0
     502:      	add	r15, 0x22
     506:      	cmp	rbx, r15
     509:      	jne	0x420 <swap_v+0xc0>
     50f:      	vextractf128	xmm4, ymm3, 0x1
     515:      	vaddps	xmm3, xmm3, xmm4
     519:      	vshufpd	xmm4, xmm3, xmm3, 0x1   # xmm4 = xmm3[1,0]
     51e:      	vaddps	xmm3, xmm3, xmm4
     522:      	vextractf128	xmm4, ymm2, 0x1
     528:      	vaddps	xmm2, xmm2, xmm4
     52c:      	vshufpd	xmm4, xmm2, xmm2, 0x1   # xmm4 = xmm2[1,0]
     531:      	vaddps	xmm2, xmm2, xmm4
     535:      	vextractf128	xmm4, ymm1, 0x1
     53b:      	vaddps	xmm1, xmm1, xmm4
     53f:      	vshufpd	xmm4, xmm1, xmm1, 0x1   # xmm4 = xmm1[1,0]
     544:      	vaddps	xmm1, xmm1, xmm4
     548:      	vextractf128	xmm4, ymm0, 0x1
     54e:      	vaddps	xmm0, xmm0, xmm4
     552:      	vshufpd	xmm4, xmm0, xmm0, 0x1   # xmm4 = xmm0[1,0]
     557:      	vaddps	xmm0, xmm0, xmm4
     55b:      	vunpcklps	xmm4, xmm3, xmm2 # xmm4 = xmm3[0],xmm2[0],xmm3[1],xmm2[1]
     55f:      	vmovlhps	xmm4, xmm4, xmm1        # xmm4 = xmm4[0],xmm1[0]
     563:      	vinsertps	xmm4, xmm4, xmm0, 0x30 # xmm4 = xmm4[0,1,2],xmm0[0]
     569:      	vinsertps	xmm2, xmm2, xmm3, 0x4c # xmm2 = xmm3[1],xmm2[1],zero,zero
     56f:      	vshufps	xmm1, xmm2, xmm1, 0xd4  # xmm1 = xmm2[0,1],xmm1[1,3]
     574:      	vinsertps	xmm0, xmm1, xmm0, 0x70 # xmm0 = xmm1[0,1,2],xmm0[1]
     57a:      	vaddps	xmm0, xmm4, xmm0
     57e:      	vmovups	xmmword ptr [r8 + 4*r10], xmm0
     584:      	add	r10, 0x4
     588:      	add	rsi, rdi
     58b:      	cmp	r10, r11
     58e:      	jbe	0x400 <swap_v+0xa0>
     594:      	jmp	0x660 <swap_v+0x300>
     599:      	cmp	r9d, 0x4
     59d:      	jge	0x5d0 <swap_v+0x270>
     59f:      	xor	r10d, r10d
     5a2:      	jmp	0x660 <swap_v+0x300>
     5a7:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     5ad:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     5b3:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     5b9:      	add	rsp, 0x60
     5bd:      	pop	rbx
     5be:      	pop	rdi
     5bf:      	pop	rsi
     5c0:      	pop	r12
     5c2:      	pop	r13
     5c4:      	pop	r14
     5c6:      	pop	r15
     5c8:      	vzeroupper
     5cb:      	jmp	0x5d0 <swap_v+0x270>
     5d0:      	lea	r10d, [r9 - 0x4]
     5d4:      	mov	esi, r10d
     5d7:      	shr	esi, 0x2
     5da:      	inc	esi
     5dc:      	mov	r11d, esi
     5df:      	and	r11d, 0x7
     5e3:      	cmp	r10d, 0x1c
     5e7:      	jae	0x5ee <swap_v+0x28e>
     5e9:      	xor	r10d, r10d
     5ec:      	jmp	0x63a <swap_v+0x2da>
     5ee:      	lea	rdi, [r8 + 0x70]
     5f2:      	shl	rsi, 0x2
     5f6:      	and	rsi, -0x20
     5fa:      	xor	r10d, r10d
     5fd:      	vpxor	xmm0, xmm0, xmm0
     601:      	nop	word ptr cs:[rax + rax]
     610:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x70], ymm0
     617:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x50], ymm0
     61e:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x30], ymm0
     625:      	vmovdqu	ymmword ptr [rdi + 4*r10 - 0x10], ymm0
     62c:      	add	r10, 0x20
     630:      	cmp	rsi, r10
     633:      	jne	0x610 <swap_v+0x2b0>
     635:      	test	r11, r11
     638:      	je	0x660 <swap_v+0x300>
     63a:      	shl	r11d, 0x2
     63e:      	vpxor	xmm0, xmm0, xmm0
     642:      	nop	word ptr cs:[rax + rax]
     650:      	vmovdqu	xmmword ptr [r8 + 4*r10], xmm0
     656:      	add	r10, 0x4
     65a:      	add	r11, -0x4
     65e:      	jne	0x650 <swap_v+0x2f0>
     660:      	sub	r9d, r10d
     663:      	jle	0x68d <swap_v+0x32d>
     665:      	mov	r11d, r10d
     668:      	lea	r8, [r8 + 4*r11]
     66c:      	imul	r10d, eax
     670:      	movsxd	r10, r10d
     673:      	mov	r11, r10
     676:      	shl	r11, 0x5
     67a:      	lea	r10, [r11 + 2*r10]
     67e:      	add	rcx, r10
     681:      	mov	dword ptr [rsp + 0x20], eax
     685:      	vzeroupper
     688:      	call	0x68d <swap_v+0x32d>
     68d:      	vmovaps	xmm6, xmmword ptr [rsp + 0x30]
     693:      	vmovaps	xmm7, xmmword ptr [rsp + 0x40]
     699:      	vmovaps	xmm8, xmmword ptr [rsp + 0x50]
     69f:      	add	rsp, 0x60
     6a3:      	pop	rbx
     6a4:      	pop	rdi
     6a5:      	pop	rsi
     6a6:      	pop	r12
     6a8:      	pop	r13
     6aa:      	pop	r14
     6ac:      	pop	r15
     6ae:      	vzeroupper
     6b1:      	ret
     6b2:      	nop	word ptr cs:[rax + rax]
